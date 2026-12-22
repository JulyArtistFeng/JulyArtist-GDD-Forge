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
    from replay_feedback import handoff_files, fingerprint
    from scripts.release_window import evaluate
    require(fingerprint(handoff_files())["sha256"] == expected["skill"], "6.0 source")
    current = read_json(ROOT / "evals/release-planning.json")
    from replay_feedback import planning_files
    require(fingerprint(planning_files())["sha256"] == current["skill"], "6.1 source")
    preview = read_json(ROOT / "evals/preview-snapshot.json")
    from replay_feedback import preview_files, reuse_files, playable_files
    sequence = read_json(ROOT / "evals/sequence-snapshot.json")
    from replay_feedback import sequence_files, loop_files
    require(fingerprint(read_json(ROOT / "evals/pan-source-hashes.json"))["sha256"]
            == read_json(ROOT / "evals/pan-snapshot.json")["skill"], "6.6.3 recorded source")
    require(fingerprint(read_json(ROOT / "evals/visual-source-hashes.json"))["sha256"]
            == read_json(ROOT / "evals/visual-snapshot.json")["skill"], "6.7.0 recorded source")
    # Pin the v7.4 distribution delta, then reconstruct the previous
    # inventory so the existing v7.3 and v6.8 checks still run unchanged.
    files = skill_snapshot(ROOT)["files"]
    delta = {
        "SKILL.md": "f4f6f9da589ab8d6a4ea4116409ba78bc45b0ea4f1b9b63ca3c15d8656f5dbbc",
        "references/iteration-guide.md": "65c579096ecb592126488495123393b4182de0b8c4016e0a0572fd92877f9cdd",
        "references/73-visual-targets.md": "e8b8d8834d03739cfcf0d03c63ea8f7f4afdfa1a71585fca2b85229daffcc12b",
        "references/74-concept-fidelity.md": "f59313e44dd0b3f9917a57c6154b042cb73bcf1dc3a2ff6e454819b8f08539fb",
        "scripts/concept_check.py": "a40cc6122a949dd21987d4c0a8c9f7c07d7dd14c02bd7384529e8ada750a6b86",
        "scripts/tests/test_concept_check.py": "72ccd2d25c2687f815664e8ea1873da7c05ecff1c104c7f8970522319fab0459",
    }
    for name, sha in delta.items():
        require(files.pop(name) == sha, "7.4.0 source " + name)
    files.update({
        "SKILL.md": "50a8fb46362feb4fc026845105fdc19ebffbc9000424032c3455828d1471d2b8",
        "references/iteration-guide.md": "fdee8ea2694230fc1833e176f7302cf79d3b74cfc6b38d92ec8960ca2ed98efa",
        "references/73-visual-targets.md": "3a61d0d50a0943b2f9bb4dae4af6f872d127e771ec1a3d5153b25bb1e555094c",
    })
    require(files["SKILL.md"] == "50a8fb46362feb4fc026845105fdc19ebffbc9000424032c3455828d1471d2b8",
            "7.3.0 entry point")
    require(files.pop("references/iteration-guide.md") == "fdee8ea2694230fc1833e176f7302cf79d3b74cfc6b38d92ec8960ca2ed98efa", "7.3 guide")
    require(files['scripts/tests/test_project_profile_audit.py'] == 'b41cd0242b969b4fbfd8d39fbe89cea247e21d79368a8698458b1ab7f73bb20a', '7.2 policy tests')
    prior = {**files, 'scripts/tests/test_project_profile_audit.py': '7ba6f7423f8fa92e108a2c936e5770a7533f2ad126a7cd6d3bf8c05bf2f642c6', "SKILL.md": "123787aa2b4e6e7832b150e0a2777e0742e4ab617b276fd342b0b65375701c25"}
    require(fingerprint(prior)["sha256"] == read_json(ROOT / "evals/continuity-snapshot.json")["skill"],
            "6.8.0 source with historical entry point")
    active_skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    require("External dependencies and rights" in active_skill and "PStack" not in active_skill,
            "current Skill source policy")
    require(fingerprint(loop_files())["sha256"] == read_json(ROOT / "evals/loop-snapshot.json")["skill"], "6.5 source")
    require(fingerprint(sequence_files())["sha256"] == sequence["skill"], "6.4 source")
    require(digest((ROOT / "examples/preview/preview.json").read_bytes()) == sequence["example"], "6.4 example")
    playable = read_json(ROOT / "evals/playable-snapshot.json")
    require(fingerprint(playable_files())["sha256"] == playable["skill"], "6.3 source")
    require(digest((ROOT / "evals/snapshots/sequence-preview.json.txt").read_bytes()) == playable["example"], "6.3 example")
    require(fingerprint(preview_files())["sha256"] == preview["skill"], "6.2 source")
    reuse = read_json(ROOT / "evals/reuse-snapshot.json")
    require(fingerprint(reuse_files())["sha256"] == reuse["skill"], "6.2.1 source")
    for p, sha in reuse["evidence"].items():
        require(digest((ROOT / p).read_bytes()) == sha, p)
    for p, sha in preview["evidence"].items():
        if p == "examples/preview/preview.json":
            p = "evals/snapshots/reuse-preview.json.txt"
        require(digest((ROOT / p).read_bytes()) == sha, p)
    for p, sha in current["evidence"].items():
        require(digest((ROOT / p).read_bytes()) == sha, p)
    a = dict(id="first", start="2028-02-27", days=3, source="fiction")
    b = dict(a, id="second", days=2)
    require(evaluate([a, b])["bound"] == "2028-03-01", "parallel waits")
    require(evaluate([a, dict(b, start=None)])["bound"] is None, "missing date")
    for bad in ([a, a], [dict(a, days=True)]):
        try:
            evaluate(bad)
        except ValueError:
            continue
        raise ValueError("invalid calendar accepted")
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
    print("Verified scoped handoff, redacted historical digest records and stale dependency.")


if __name__ == "__main__":
    main()
