"""Check feedback release evidence and reproduce a combined-mode failure."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))

from scripts.cue_check import audit
from scripts.skill_eval import digest, read_json, require
from replay_direction import fingerprint


def recorded_skill(snapshot_name):
    snapshot = read_json(HERE / snapshot_name)
    require(isinstance(snapshot.get("skill"), str), snapshot_name + ": missing historical digest")
    return {"sha256": snapshot["skill"], "redacted_historical_digest": True}


def loop_files():
    return recorded_skill("loop-snapshot.json")


def sequence_files():
    return recorded_skill("sequence-snapshot.json")


def playable_files():
    return recorded_skill("playable-snapshot.json")


def preview_files():
    return recorded_skill("preview-snapshot.json")


def reuse_files():
    return recorded_skill("reuse-snapshot.json")


def planning_files():
    return recorded_skill("release-planning.json")


def handoff_files():
    return recorded_skill("handoff-snapshot.json")


def feedback_files():
    files = recorded_skill("feedback-snapshot.json")
    require(fingerprint(files)["sha256"] == read_json(HERE / "feedback-snapshot.json")["skill"],
            "v5.12 historical digest mismatch")
    return files


def previous_files():
    files = recorded_skill("judgment-snapshot.json")
    require(fingerprint(files)["sha256"] == read_json(HERE / "judgment-snapshot.json")["skill"],
            "v5.11 historical digest mismatch")
    return files


def main():
    previous_files()
    snapshot = read_json(HERE / "feedback-snapshot.json")
    require(fingerprint(feedback_files())["sha256"] == snapshot["skill"], "feedback source drift")
    for path, sha in snapshot["evidence"].items():
        require(digest((ROOT / path).read_bytes()) == sha, "artifact changed: " + path)
    require(len(read_json(HERE / "feedback-prompts.json")) == 2, "wrong prompt count")
    answers = read_json(HERE / "feedback-answers.json")
    require(set(answers) == {"direct", "previous", "candidate"}, "missing arm")
    doc = read_json(ROOT / "examples/probes/ferry-cues.json")
    require(audit(doc)["result"] == "PASS", "missing cue in baseline")
    del doc["facts"]["dock aligned"]["alternatives"]["closed ring"]
    require(audit(doc)["gaps"] == [dict(profile="combined", fact="dock aligned",
                                        first_missing=8)], "unexpected counterexample")
    print("Verified retained evidence and combined-mode counterexample. Historical skill digests are retained as redacted identifiers; no runtime claims.")


if __name__ == "__main__":
    main()
