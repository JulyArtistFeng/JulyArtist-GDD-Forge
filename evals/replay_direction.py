"""Replay reviewed design answers. No model calls or player claims."""
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
from scripts.skill_eval import digest, read_json, require, score, write_json

SUITE = HERE / "direction.json"


def verify(run, expected_skill):
    manifest = read_json(run / "manifest.json")
    require(manifest["skill"] == expected_skill, f"{run.name}: source snapshot drift")
    actual = score(SUITE, run, run / "judgments.json")
    require(actual == read_json(run / "report.json"), f"{run.name}: changed judgment or result")
    passed = sum(c["pass"] for row in read_json(run / "judgments.json")["cases"]
                 for c in row["checks"].values())
    print(run.name, actual["result"], passed, "/", len(actual["evidence"]))
    return actual["result"]


def fingerprint(files):
    if files.get("redacted_historical_digest"):
        return {"sha256": files["sha256"]}
    return dict(files=files, sha256=digest(json.dumps(files, sort_keys=True).encode()))


def main():
    controls = read_json(HERE / "direction-controls.json")
    expected = {
        "direct": fingerprint({}),
        "excerpt": fingerprint({"lean.md": digest(controls["excerpt"].encode())}),
        "v5.8.0": read_json(HERE / "runs/v5.8.0-release/manifest.json")["skill"],
    }
    require(set(controls["arms"]) == set(expected), "missing or extra control")
    cases = read_json(SUITE)["cases"]
    require(len(controls["orders"]) == len(cases)
            and all(sorted(o) == list("1234") for o in controls["orders"]), "bad panel order")
    with tempfile.TemporaryDirectory() as scratch:
        for name, snapshot in expected.items():
            arm = controls["arms"][name]
            run = Path(scratch) / name
            for key in ("manifest", "judgments", "report"):
                write_json(run / (key + ".json"), arm[key])
            (run / "outputs").mkdir()
            (run / "prompts").mkdir()
            require(set(arm["outputs"]) == {c["id"] for c in cases}, "control coverage")
            for case in cases:
                cid = case["id"]
                (run / "prompts" / (cid + ".txt")).write_bytes((case["prompt"] + "\n").encode())
                (run / "outputs" / (cid + ".md")).write_bytes(arm["outputs"][cid].encode())
            verify(run, snapshot)

    runs = HERE / "runs"
    current = read_json(runs / "v5.9.0/manifest.json")["skill"]
    require(current["sha256"] == "58c1b8d8a8619ca5c7bdb6a72d9349188f8325dae447c257cf5b6f34a97a1c9b"
            and current.get("redacted_files") is True, "historical source snapshot drift")
    initial = read_json(runs / "direction-initial/manifest.json")["skill"]
    full_skill = read_json(runs / "direction-full/manifest.json")["skill"]
    verify(runs / "direction-initial", initial)
    verify(runs / "direction-full", full_skill)
    final = runs / "v5.9.0"
    require(verify(final, current) == "PASS", "v5.9.0 evaluation blocked")
    origin = read_json(runs / "direction-full/judgments.json")["cases"]
    retained = read_json(final / "judgments.json")["cases"]
    for prev, row in zip(origin, retained, strict=True):
        require(prev["id"] == row["id"], "case order changed")
        if row["id"] == "ridge":
            require(row["output_sha256"] != prev["output_sha256"], "missing retry")
        else:
            require(row == prev, "retained output or judgment changed")
    print("Historical source digests retained as redacted identifiers; five unchanged reviews plus one targeted retry.")


if __name__ == "__main__":
    main()
