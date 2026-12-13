"""Replay the scoped readiness example and its stale-input counterexample."""
from pathlib import Path
import sys
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.skill_eval import digest, read_json, require, skill_snapshot
from scripts.handoff_check import audit


def main():
    expected = read_json(ROOT / "evals/handoff-snapshot.json")
    require(skill_snapshot(ROOT)["sha256"] == expected["skill"], "skill drift")
    for p, sha in expected["evidence"].items():
        require(digest((ROOT / p).read_bytes()) == sha, p)
    source = ROOT / "examples/handoff"
    report = audit(source / "handoff.json")
    require(report["targets"] == {"rules": "PASS", "package": "BLOCK"} and
            report["issues"] == {"listening": ["no evidence"]}, "target isolation")
    with tempfile.TemporaryDirectory() as folder:
        copy = shutil.copytree(source, Path(folder) / "case")
        (copy / "signal.json").write_bytes(b"{}")
        bad = audit(copy / "handoff.json")
        require(bad["targets"]["rules"] == "BLOCK" and
                "blocked by audition" in bad["issues"]["listening"], "stale propagation")
    print("Verified scoped handoff and stale dependency")


if __name__ == "__main__":
    main()
