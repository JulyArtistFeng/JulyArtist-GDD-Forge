"""Offline checks. No provider calls and no records written to the experiment."""
import json
import unittest
import run_openrouter as run
from validate_results import checked


class ResearchTests(unittest.TestCase):
    def setUp(self):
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

    def test_free_only(self):
        with self.assertRaises(ValueError):
            run.request("other", [], 0.7, 100)

    def test_checkpoint(self):
        path = run.OUT / "matched-16k.jsonl"
        if path.exists():
            run.validate(run.load_rows(path))


if __name__ == "__main__":
    unittest.main()
