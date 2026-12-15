"""Check explicit lineage of the composite v5.8 release regression."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    prior = ROOT / "evals/runs/v5.8.0-final"
    release = ROOT / "evals/runs/v5.8.0-release"
    old, new = read(prior / "manifest.json"), read(release / "manifest.json")
    provenance = read(release / "provenance.json")
    expected = set(new["case_ids"])
    assert set(old["case_ids"]) == expected
    assert set(provenance["origins"]) == expected
    assert old["skill"].get("redacted_files") is True and new["skill"].get("redacted_files") is True
    assert old["skill"]["sha256"] == "ea3d83984644d8bd4853f64134c805364bde3aa5ebae8dda6a25eab83f47fd96"
    assert new["skill"]["sha256"] == "f9b4f44a734b0a430ab41f2dc165cb76cd868caa59d10c5fc966dbfeb2c62319"
    assert "references/52-open-source-reference-distillation.md" not in old["skill"]["files"]
    assert "references/54-pstack-engineering-verification-distillation.md" not in old["skill"]["files"]
    assert "references/55-pstack-task-routing-and-agent-workflows.md" not in old["skill"]["files"]
    changed = {p for p in new["skill"]["files"] if new["skill"]["files"][p] != old["skill"]["files"].get(p)}
    assert changed == {"SKILL.md"}
    for cid, origin in provenance["origins"].items():
        current = release / "outputs" / (cid + ".md")
        assert sha(current) == origin["output_sha256"], cid
        if cid == "rhythm":
            assert origin["method"] == "fresh isolated generation and review"
            assert origin["generation_skill_sha256"] == new["skill"]["sha256"]
            assert current.read_bytes() != (prior / "outputs" / current.name).read_bytes()
        else:
            assert origin["method"] == "exact-byte carry-forward after independent review"
            assert origin["generation_skill_sha256"] == old["skill"]["sha256"]
            assert current.read_bytes() == (prior / "outputs" / current.name).read_bytes(), cid
    print("PASS:17 retained origins and 1 fresh targeted origin; not 18 fresh release generations")


if __name__ == "__main__":
    main()
