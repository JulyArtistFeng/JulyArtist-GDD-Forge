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
    # Validate the Stage 1 changes before replaying the prior distributions.
    files = skill_snapshot(ROOT)["files"]
    choice_delta = {
        "SKILL.md": ("43841af17fccf4adfa20469dabdf222b6cfe95c298b55f85f50f548fc198486f", 'f2b29f6dda91b0564dd0ed4a0d65ce4e34cfc1d74b9e5254bea3d186544d216d'),
        "references/62-original-play.md": ("7e40bc49131c326d1837dded1ecb1413c11f85667b4c59d4e029af8392c00ec6", 'be22513da439864ce2d083d7c04ca04c521780faabf88b21b4504fe46d042986'),
        "references/iteration-guide.md": ("a57163aa296d7b5cc63ffc1d859e3b628020bb1238011c725a5f3808b1d29f11", 'e9fb97ce2fdb849c41959e05d5e5de60f1965fe124c0ff720be438e8a2f25a1d'),
        "scripts/choice_check.py": ("312e4a3e46541cb1d4ee0ddfbb454d73da5d17d597c27a051141fe4bceb88334", None),
        "scripts/tests/test_choice_check.py": ("b3e98e14d17c3085a1c444bddc631dfc9c6888e19e8e916fd38745cdf411bd66", None),
    }
    for name, (active, prior_hash) in choice_delta.items():
        require(files.pop(name) == active, "7.7.0 source " + name)
        if prior_hash:
            files[name] = prior_hash
    # Verify v7.6.0 before reconstructing the v7.5 distribution.
    tutorial_delta = {
        "SKILL.md": ("f2b29f6dda91b0564dd0ed4a0d65ce4e34cfc1d74b9e5254bea3d186544d216d", '3ac23523e4684ad7b6be24a006f3619232cf9265f9b6e0cb0ed2659f9fba8199'),
        "references/iteration-guide.md": ("e9fb97ce2fdb849c41959e05d5e5de60f1965fe124c0ff720be438e8a2f25a1d", 'b34cbe08cdc5cf5241c4f0eb21397b9f01196fff231a89168d6ab5fc951197fd'),
        "references/75-tutorial.md": ("b6380ccd15c58a6513d98d0b23174c37bf95c228ab9de75a82855d0cfbf9f80e", None),
        "scripts/tutorial_layout.py": ("5b17d458fd1962bccbf0727f544db6aa709b0189f4c4d6a11ffd204ec4a870b9", None),
        "scripts/tests/test_tutorial_layout.py": ("253385a26d296de8085abe602b4a59ed35d0d80660ba742acd0426a75bd420ee", None),
    }
    for name, (active, prior_hash) in tutorial_delta.items():
        require(files.pop(name) == active, "7.6.0 source " + name)
        if prior_hash:
            files[name] = prior_hash
    stage_changes = {
        "SKILL.md": (
            "3ac23523e4684ad7b6be24a006f3619232cf9265f9b6e0cb0ed2659f9fba8199",
            "f4f6f9da589ab8d6a4ea4116409ba78bc45b0ea4f1b9b63ca3c15d8656f5dbbc"),
        "references/57-scope-and-ai-deliverability-management.md": (
            "aedc6d47c2212f5fbfc18d791b2d5cf890b555f2fc02a637ed58fc8086e04201",
            "789cb8bc717684df1b64c12dc2501503bc90605749048aeab4c2e6a321d88e62"),
        "references/67-release-and-rendering.md": (
            "c35efa61bae9c4fa497d17327e8e90c8d8a4240e18c31ea25402c7d7be2b2677",
            "ca194acda3c4fb90fd29ecd13187081d9d0eeef7473683ba7eb90b9779952bee"),
        "references/68-first-player-preview.md": (
            "4ae5e63fd257b49677fc5bcf7788dcdbf8752a1a9ba1404c475fecd63249b696",
            "315cb4e46a9997b135f20cee7f861cc1b322f34a07ab92c207ad7b2bf6f014ac"),
        "references/73-visual-targets.md": (
            "e9dfbb4ba9548533d2724b939269ace02f46745132ddd7b53666f151c238e8e8",
            "e8b8d8834d03739cfcf0d03c63ea8f7f4afdfa1a71585fca2b85229daffcc12b"),
        "references/iteration-guide.md": (
            "b34cbe08cdc5cf5241c4f0eb21397b9f01196fff231a89168d6ab5fc951197fd",
            "65c579096ecb592126488495123393b4182de0b8c4016e0a0572fd92877f9cdd"),
        "scripts/preview_check.py": (
            "5a2760e29220ae5a02b33ef4221e70e2211fc0921d5a1ce8fbe42f90543e4eeb",
            "a708e683e771123dd0d59c8196795e969e9c00940b719c4e58ae187f09aca456"),
        "scripts/tests/test_preview.py": (
            "902f73de342224110a133528eed59b9205eb6502cf3bdcb893736c79d5f2fe3b",
            "bee17152235bcd38b10500894c8cf4fd89324841247b4512cb4eb004a652e9b8"),
    }
    for name, (current_sha, previous_sha) in stage_changes.items():
        require(files[name] == current_sha, "7.5.0 source " + name)
        files[name] = previous_sha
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
    require(digest((ROOT / "evals/snapshots/v6.4-preview.json.txt").read_bytes()) == sequence["example"], "6.4 example")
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
