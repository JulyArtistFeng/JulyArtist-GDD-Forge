"""Verify reviewed inputs and a synthetic gameplay trace, without scoring taste."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))

from scripts.skill_eval import digest, read_json, require
from scripts.trace_check import compare
from replay_feedback import previous_files


def main():
    snapshot = read_json(HERE / "judgment-snapshot.json")
    previous_files()
    for path, sha in snapshot["evidence"].items():
        require(digest((ROOT / path).read_bytes()) == sha, "artifact changed: " + path)
    require(len(read_json(HERE / "judgment-prompts.json")) == 3, "unexpected prompt count")
    answers = read_json(HERE / "judgment-answers.json")
    require(set(answers) == {"direct", "previous", "candidate"}, "missing arm")
    good = read_json(ROOT / "examples/probes/bridge.json")
    stale = read_json(ROOT / "examples/probes/bridge-stale.json")
    require(compare(good, good) == dict(result="MATCH", steps=3), "matching trace rejected")
    require(compare(good, stale) == dict(result="DIFF", event="B-release#1",
            field="B.receivedOpen", expected=False, actual=True), "wrong first difference")
    print("Verified source, retained reviews and synthetic trace. No new generations.")


if __name__ == "__main__":
    main()
