"""Offline checks. No provider calls and no records written to the experiment."""
import io
import json
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import unittest
import run_openrouter as run
from validate_results import checked


class ResearchTests(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.dict(run.os.environ, GITHUB_EVENT_NAME="test", GITHUB_STEP_SUMMARY=""))
        self.rows = run.load_rows(run.OUT / "samples.jsonl")
        self.cases = json.loads(run.read(run.SUITE))["cases"]

    def test_pilot_is_excluded(self):
        self.assertEqual(len(checked(run.OUT / "samples.jsonl", pilot=True)), 9)
        with self.assertRaises(ValueError):
            run.validate(self.rows)

    def test_changed_evidence(self):
        for field in ("model", "snapshot", "prompt_sha256", "output", "case_id",
                      "sample_index", "arm", "temperature", "split", "group"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                run.validate([{**self.rows[0], field: None}], pilot=True)
        with self.assertRaises(ValueError):
            run.validate(self.rows * 2, pilot=True)

    def test_resume_every_cut(self):
        tasks = run.select(self.cases, set(), 243)
        keys = [(case["id"], arm, i) for case, i, arm in tasks]
        self.assertEqual(len(set(keys)), 243)
        self.assertTrue(all(c["split"] == "development" for c, i, a in tasks[:144]))
        for n in range(244):
            batch = run.select(self.cases, set(keys[:n]), 48)
            self.assertEqual(batch, tasks[n:min(243, (n+48)//3*3)])

    def test_hold_preserves_order_and_never_counts_as_success(self):
        original = run.select(self.cases, set(), 243)
        expected = [(c, i, a) for c, i, a in original if c["id"] != "D12"]
        self.assertEqual(len(expected), 234)
        completed = set()
        for offset in range(0, len(expected), 48):
            batch = run.select(self.cases, completed, 48, run.HELD_BLOCKS)
            self.assertEqual(batch, expected[offset:offset + 48])
            completed.update((c["id"], a, i) for c, i, a in batch)
        self.assertFalse(run.select(self.cases, completed, 48, run.HELD_BLOCKS))
        self.assertEqual([(c["id"], i) for c, i, a in run.select(self.cases, completed, 48)],
                         [("D12", 1)] * 3 + [("D12", 2)] * 3 + [("D12", 3)] * 3)

    def test_queued_push_cannot_switch_to_later_control_batch(self):
        with TemporaryDirectory() as tmp:
            event = Path(tmp) / "event.json"
            with patch.dict(run.os.environ, GITHUB_EVENT_NAME="push", GITHUB_EVENT_PATH=str(event)):
                for title, expected in [("Ordinary batch", False), ("[D12-controls] First attempts", True)]:
                    event.write_text(json.dumps({"head_commit": {"message": title}}))
                    self.assertEqual(run.controls_requested(), expected)
                with patch.dict(run.os.environ, GITHUB_RUN_ATTEMPT="2"), patch.object(run, "request") as send:
                    with patch("sys.argv", ["runner"]), redirect_stderr(io.StringIO()):
                        self.assertEqual(run.main(), 2)
                    send.assert_not_called()

    def test_control_resume_never_retries_candidate(self):
        keys = {(c["id"], a, i) for c, i, a in run.select(self.cases, set(), 243)
                if c["id"] != "D12"}
        with self.assertRaises(ValueError):
            run.deferred_controls(self.cases, keys, 48)
        keys.add(("D12", "A_no_skill", 3))
        with self.assertRaises(ValueError):
            run.deferred_controls(self.cases, keys - {("H02", "A_no_skill", 1)}, 48)
        from checkpoint_status import summarize
        info = summarize(self.cases, keys, run.HELD_BLOCKS, controls=True)
        self.assertEqual((info["missing_held"], info["missing_runnable"]), (5, 3))
        self.assertEqual(info["held_out_accepted"], 99)
        tasks = run.deferred_controls(self.cases, keys, 48)
        self.assertEqual({(a, i) for c, i, a in tasks},
                         {("A_no_skill", 1), ("A_no_skill", 2), ("B_v7.1.0", 3)})
        for n, (case, i, arm) in enumerate(tasks):
            self.assertEqual(run.deferred_controls(self.cases, keys, 3), tasks[n:n+3])
            keys.add((case["id"], arm, i))
        self.assertFalse(run.deferred_controls(self.cases, keys, 48))
        self.assertEqual(len(keys), 238)

    def test_free_only(self):
        with self.assertRaises(ValueError):
            run.request("other", [], 0.7, 100)

    def test_response_diagnostics(self):
        item = {"finish_reason": "stop", "message": {"content": "answer"}}
        usage = {"completion_tokens": 10, "cost": 0}
        good = {"model": run.MODEL, "id": "new", "choices": [item], "usage": usage}
        self.assertEqual(run.parse_response(good, set()), "answer")
        for changes, reason in [
            ({"id": "existing"}, "duplicate"), ({"model": "other"}, "model"),
            ({"usage": None}, "cost"), ({"usage": dict(usage, cost=1)}, "cost"),
            ({"usage": dict(usage, completion_tokens=True)}, "token"),
            ({"usage": dict(usage, completion_tokens=run.BUDGET)}, "tokens=16384"),
            ({"choices": []}, "choices"), ({"error": "private"}, "provider error"),
            ({"choices": [dict(item, finish_reason="length")]}, "finish=length"),
            ({"choices": [dict(item, message=None)]}, "non-text"),
        ]:
            with self.subTest(reason=reason), self.assertRaisesRegex(run.Rejected, reason) as caught:
                run.parse_response({**good, **changes}, {"existing"})
            self.assertNotIn("private", str(caught.exception))

    def test_rejection_preserves_checkpoint_and_resumes_missing_arms(self):
        def response(i):
            return {"id": str(i), "model": run.MODEL, "usage": {"cost": 0, "completion_tokens": 8},
                    "choices": [{"finish_reason": "stop", "message": {"content": "offline fixture"}}]}

        log = io.StringIO()
        with (TemporaryDirectory() as tmp, patch.object(run, "OUT", Path(tmp)),
              patch("sys.argv", ["runner", "--limit", "3"]), patch.object(run.time, "sleep"),
              redirect_stderr(log), redirect_stdout(log)):
            (run.OUT / "model-lock.json").write_text(json.dumps({"model": run.MODEL}))
            path = run.OUT / "matched-16k.jsonl"
            with patch.object(run, "request", side_effect=[response(1), {"error": "private"}]):
                self.assertEqual(run.main(), 2)
            self.assertNotIn("private", log.getvalue())
            self.assertEqual(len(run.validate(run.load_rows(path))), 1)
            with self.assertRaises(ValueError):
                checked(path, partial=True)
            first = path.read_bytes()
            with patch.object(run, "request", side_effect=[response(2), response(3)]) as send:
                self.assertEqual(run.main(), 0)
                self.assertEqual(send.call_count, 2)
            self.assertTrue(path.read_bytes().startswith(first))
            self.assertEqual(len(checked(path, partial=True)), 3)
            with self.assertRaises(ValueError):
                checked(path)

    def test_length_stop_skips_only_affected_block_and_reports_failure(self):
        capped = {"model": run.MODEL, "id": "capped",
                  "usage": {"completion_tokens": run.BUDGET, "cost": 0},
                  "choices": [{"finish_reason": "length"}]}
        with (TemporaryDirectory() as tmp, patch.object(run, "OUT", Path(tmp)),
              patch("sys.argv", ["runner", "--limit", "6"]), patch.object(run.time, "sleep"),
              redirect_stderr(io.StringIO()) as log, redirect_stdout(io.StringIO()),
              patch.object(run, "request", return_value=capped) as send):
            (run.OUT / "model-lock.json").write_text(json.dumps({"model": run.MODEL}))
            self.assertEqual(run.main(), 2)
            self.assertEqual(send.call_count, 2)
            self.assertEqual(log.getvalue().count("finish=length"), 2)
            self.assertFalse((run.OUT / "matched-16k.jsonl").exists())

    def test_checkpoint_accounting(self):
        from checkpoint_status import summarize
        tasks = run.select(self.cases, set(), 243)
        keys = {(c["id"], a, i) for c, i, a in tasks
                if c["id"] != "D12" or (a == "A_no_skill" and i == 3)}
        held = {("D12", i) for i in (1, 2, 3)}
        summary = summarize(self.cases, keys, held)
        self.assertEqual(summary["complete_triplets"], 78)
        self.assertEqual(summary["unmatched_records"], 1)
        self.assertEqual(summary["missing_held"], 8)
        self.assertIsNone(summary["next_request"])
        keys.remove(("D04", "B_v7.1.0", 2))
        summary = summarize(self.cases, keys, held)
        self.assertEqual(summary["missing_runnable"], 1)
        self.assertEqual(summary["next_request"], ["D04", 2, "B_v7.1.0"])
        self.assertEqual(summary["unmatched_records"], 3)

    def test_d12_diagnostics(self):
        from diagnose_d12 import report, token_counts
        rows = run.load_rows(run.OUT / "matched-16k.jsonl")
        results = report(rows)
        states = [r["status"] for r in results["D12"]]
        self.assertEqual(len(states), 9)
        self.assertEqual(states.count("length"), 5)
        self.assertEqual(states.count("accepted") + states.count("deferred"), 4)
        self.assertNotIn("output", json.dumps(results))
        for value in (None, True, -1, 11, "10"):
            usage = {"completion_tokens": 10, "completion_tokens_details": {"reasoning_tokens": value}}
            self.assertIsNone(token_counts(usage)["reasoning_tokens"])
        with patch.object(run, "validate", return_value={("D12", "C_candidate", 1)}):
            with self.assertRaisesRegex(ValueError, "overlaps"):
                report([])

    def test_all_tutorial_layouts(self):
        from tutorial_layout import construct, replay
        layouts = set()
        for first in "UDLR":
            for turn in "LR" if first in "UD" else "UD":
                for a in range(1, 5):
                    for b in range(1, 5):
                        text = construct(first, turn, a, b)
                        self.assertEqual(replay(text), "solved")
                        rows = text.splitlines()[1:-2]
                        self.assertEqual(len(set(map(len, rows))), 1)
                        self.assertEqual(text.split("：")[-1].count(first), a + 1)
                        self.assertEqual(text.split("：")[-1].count(turn), b)
                        layouts.add(text)
        self.assertEqual(len(layouts), 128)
        for args in [("R", "L", 2, 1), ("U", "U", 1, 2), ("D", "R", 0, 1),
                     ("U", "L", True, 2), ("L", "D", 1, 5)]:
            with self.assertRaises(ValueError):
                construct(*args)

    def test_layout_probe_no_substitution(self):
        import tutorial_layout as layout
        raw = json.dumps(dict(first="D", turn="L", a=2, b=1, hints=["直推", "绕到右侧", "向左推"]))
        self.assertEqual(layout.replay(layout.render_plan(raw)), "solved")
        for answers, code in [([raw]*3, 0), ([raw, "invalid", raw], 2)]:
            replies = [{"id": str(i), "model": run.MODEL,
                        "usage": {"cost": 0, "completion_tokens": 100},
                        "choices": [{"finish_reason": "stop", "message": {"content": text}}]}
                       for i, text in enumerate(answers)]
            with patch.object(run, "request", side_effect=replies), redirect_stdout(io.StringIO()):
                self.assertEqual(layout.probe(), code)

    def test_recorded_layout_run(self):
        from tutorial_layout import render_plan
        rows = json.loads(run.read(run.EVAL / "runs/layout-52910815921.json"))
        self.assertEqual([r["repetition"] for r in rows], [1, 2, 3])
        self.assertEqual(len({r["response_id"] for r in rows}), 3)
        for row in rows:
            self.assertEqual(row["status"], "solved")
            self.assertTrue(0 < row["tokens"] < run.BUDGET)
            self.assertEqual(render_plan(row["answer"]), row["rendered"])

    def test_tutorial_replay(self):
        from tutorial_probe import replay
        def check(grid, moves):
            return replay("```text\n" + grid + "\n```\n解法：" + moves)
        grid = "#######\n#----.#\n#-----#\n#-@$--#\n#-----#\n#######"
        self.assertEqual(check(grid, "RRDRUU"), "solved")
        self.assertEqual(check(grid, "RR"), "unsolved")
        self.assertEqual(check(grid, "LL"), "blocked_step_2")
        self.assertEqual(check(grid, "RRR"), "illegal_push_3")
        self.assertEqual(check("@$$..", "R"), "illegal_push_1")
        self.assertEqual(check("@$.","L"), "blocked_step_1")
        self.assertEqual(check("@$.\n##", "R"), "ragged_grid")
        self.assertEqual(check("@@$.","R"), "invalid_start")
        self.assertEqual(replay("无标准地图"), "manual_review")

    def test_tutorial_probe_isolated(self):
        import tutorial_probe as probe
        self.assertEqual(probe.messages(False)[1], probe.messages(True)[1])
        self.assertEqual(probe.messages(True)[0]["content"],
                         probe.messages(False)[0]["content"] + "\n\n" + run.read(probe.ROUTE))
        replies = [{"id": str(i), "model": run.MODEL,
                    "usage": {"cost": 0, "completion_tokens": run.BUDGET if i == 0 else 100},
                    "choices": [{"finish_reason": "length" if i == 0 else "stop",
                                 "message": {"content": "fixture"}}]} for i in range(6)]
        with TemporaryDirectory() as tmp, patch.object(run, "request", side_effect=replies), redirect_stdout(io.StringIO()):
            path = Path(tmp) / "probe.jsonl"
            probe.experiment(path)
            rows = run.load_rows(path)
            self.assertEqual([r["routed"] for r in rows], [False, True, True, False, False, True])
            self.assertEqual(rows[0]["finish"], "length")
            self.assertNotIn("output", rows[0])
            from audit_tutorial import audit
            self.assertEqual(len(audit(rows)), 6)
            for invalid in [rows[:-1], rows[::-1], rows[:1] + rows[:5]]:
                with self.assertRaises(ValueError):
                    audit(invalid)
            for field, value in [("tokens", 0), ("prompt_sha256", "changed"),
                                 ("response_id", rows[0]["response_id"]),
                                 ("output", ""), ("replay", "solved")]:
                with self.subTest(field=field), self.assertRaises(ValueError):
                    audit(rows[:-1] + [{**rows[-1], field: value}])
            with self.assertRaises(FileExistsError):
                probe.experiment(path)

    def test_probe_retry_only_for_explicit_transient_envelope(self):
        import tutorial_probe as probe
        for response, calls in [({"error": {"code": 502}}, 2),
                                ({"error": {"code": 429}}, 1),
                                ({"error": {"code": 503}, "usage": {}}, 1)]:
            with TemporaryDirectory() as tmp, patch.object(run, "request", return_value=response) as send, \
                 patch.object(run.time, "sleep"), redirect_stdout(io.StringIO()):
                with self.assertRaises(run.Rejected):
                    probe.experiment(Path(tmp) / "probe.jsonl")
                self.assertEqual(send.call_count, calls)

    def test_combined_probe_does_not_start_early(self):
        with patch.object(run, "push_message", return_value="[D12-controls] [tutorial-probe] test"), \
             patch.object(run, "deferred_controls", return_value=[]), \
             patch.object(run, "request") as send, redirect_stderr(io.StringIO()), \
             patch("sys.argv", ["runner"]):
            self.assertEqual(run.main(), 2)
            send.assert_not_called()

    def test_supplement(self):
        rows = run.validate_supplement()
        self.assertEqual(len(rows), 243)
        with self.assertRaises(ValueError):
            run.validate(rows)

    def test_human_kits(self):
        import csv
        from zipfile import ZipFile
        from human_review import build
        with TemporaryDirectory() as tmp:
            folder = Path(tmp) / "kits"
            build(folder)
            positions = {}
            for reviewer in (1, 2):
                key = json.loads((folder / f"private-{reviewer}.json").read_text())
                self.assertEqual(len(key), 243)
                with ZipFile(folder / f"reviewer-{reviewer}.zip") as z:
                    self.assertEqual(len(z.namelist()), 249)
                    self.assertFalse(any("private" in f for f in z.namelist()))
                    for prefix, n in (("1-development", 144), ("2-held-out", 99)):
                        def table(name):
                            return list(csv.DictReader(z.read(f"{prefix}/{name}.csv")
                                                       .decode("utf-8-sig").splitlines()))
                        ids = {r["id"] for r in table("scores")}
                        self.assertEqual(len(ids), n)
                        groups = table("compare")
                        self.assertEqual(len(groups), n // 3)
                        self.assertEqual({r[k] for k in "XYZ" for r in groups}, ids)
                        for group in groups:
                            self.assertEqual(len({tuple(key[group[k]][:2]) for k in "XYZ"}), 1)
                            for k in "XYZ":
                                rid = group[k]
                                self.assertIn(f"{prefix}/answers/{rid}.txt", z.namelist())
                                item = tuple(key[rid][:3])
                                if reviewer == 2:
                                    self.assertNotEqual(positions[item], k)
                                positions[item] = k

    def test_checkpoint(self):
        path = run.OUT / "matched-16k.jsonl"
        if path.exists():
            run.validate(run.load_rows(path))


if __name__ == "__main__":
    unittest.main()
