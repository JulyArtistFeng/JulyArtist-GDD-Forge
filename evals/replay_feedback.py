"""Check feedback release evidence and reproduce a combined-mode failure."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))

from scripts.cue_check import audit
from scripts.skill_eval import digest, read_json, require, skill_snapshot
from replay_direction import fingerprint


def loop_files():
    files = skill_snapshot(ROOT)["files"].copy()
    for key in ("references/72-scene-and-actor-review.md", "scripts/projection_check.py",
                "scripts/tests/test_projection_check.py"):
        del files[key]
    files["SKILL.md"] = digest((HERE / "snapshots/scene-SKILL.md.txt").read_bytes())
    return files


def sequence_files():
    files = loop_files()
    for key in ("references/71-playable-loop.md", "scripts/route_check.py", "scripts/tests/test_route_check.py"):
        del files[key]
    files["SKILL.md"] = digest((HERE / "snapshots/loop-SKILL.md.txt").read_bytes())
    return files


def playable_files():
    files = sequence_files()
    del files["references/70-sequence-review.md"], files["scripts/tests/test_sequence.py"]
    for path in ("SKILL.md", "scripts/preview_check.py", "scripts/tests/test_preview.py"):
        files[path] = digest((HERE / "snapshots" / ("sequence-" + Path(path).name + ".txt")).read_bytes())
    return files


def reuse_files():
    files = playable_files()
    del files["references/69-playable-review.md"], files["scripts/tests/test_review_provenance.py"]
    for path in ("SKILL.md", "references/68-first-player-preview.md",
                 "scripts/preview_check.py", "scripts/tests/test_preview.py"):
        files[path] = digest((HERE / "snapshots" / ("reuse-" + Path(path).name + ".txt")).read_bytes())
    return files


def planning_files():
    files = reuse_files()
    for name in ("references/68-first-player-preview.md", "scripts/preview_check.py",
                 "scripts/tests/test_preview.py"):
        del files[name]
    files["SKILL.md"] = digest((HERE / "snapshots/planning-release.md").read_bytes())
    files["references/67-release-and-rendering.md"] = digest((HERE / "snapshots/planning-guide.md").read_bytes())
    return files


def handoff_files():
    files = planning_files()
    for name in ("references/67-release-and-rendering.md", "scripts/release_window.py"):
        del files[name]
    files["SKILL.md"] = digest((HERE / "snapshots/handoff-release.md").read_bytes())
    return files


def feedback_files():
    files = handoff_files()
    for name in ("references/66-production-handoff.md", "scripts/handoff_check.py",
                 "scripts/tests/test_handoff.py"):
        del files[name]
    files["SKILL.md"] = digest((HERE / "snapshots/feedback-release.md").read_bytes())
    require(fingerprint(files)["sha256"] == read_json(HERE / "feedback-snapshot.json")["skill"],
            "v5.12 source mismatch")
    return files


def previous_files():
    files = feedback_files()
    for name in ("references/65-environment-and-feedback.md", "scripts/cue_check.py",
                 "scripts/tests/test_cue_check.py"):
        del files[name]
    files["SKILL.md"] = digest((HERE / "snapshots/judgment-release.md").read_bytes())
    require(fingerprint(files)["sha256"] == read_json(HERE / "judgment-snapshot.json")["skill"],
            "v5.11 source mismatch")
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
    print("Verified retained evidence and combined-mode counterexample. No runtime claims.")


if __name__ == "__main__":
    main()
