"""Replay the two captured drafts, completed generation and targeted revision."""
from pathlib import Path
import shutil
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
from scripts.skill_eval import read_json, require, score


def replay(run, source):
    require(read_json(run / "manifest.json")["skill"] == source, "source mismatch")
    result = score(HERE / "invention.json", run, run / "judgments.json")
    require(result == read_json(run / "report.json"), "result drift")
    entries = read_json(run / "judgments.json")["cases"]
    passed = sum(c["pass"] for e in entries for c in e["checks"].values())
    print(run.name, result["result"], passed, "/", len(result["evidence"]))
    return result, {e["id"]: e for e in entries}


def main():
    runs = HERE / "runs"
    first = runs / "invention-initial"
    final = runs / "v5.10.0"
    replay(runs / "invention-baseline", read_json(runs / "v5.9.0/manifest.json")["skill"])
    historical = read_json(final / "manifest.json")["skill"]
    require(historical["sha256"] == "962f6f5ea44b85959628cb827b2c8542efac8dc7c23fc5502de075005ea36d9a"
            and historical.get("redacted_files") is True, "v5.10 historical source digest drift")
    original = read_json(first / "manifest.json")["skill"]
    _, early = replay(first, original)
    with tempfile.TemporaryDirectory() as tmp:
        completed = Path(tmp) / "completed"
        shutil.copytree(first, completed)
        for key in ("chime", "pack"):
            shutil.copyfile(final / "outputs" / (key + ".md"), completed / "outputs" / (key + ".md"))
        shutil.copyfile(HERE / "snapshots/invention-team.md", completed / "outputs/team.md")
        for key in ("judgments", "report"):
            shutil.copyfile(HERE / f"snapshots/invention-completed-{key}.json", completed / f"{key}.json")
        _, later = replay(completed, original)
    result, entries = replay(final, historical)
    require(result["result"] == "PASS", "historical v5.10 release failed")
    require({key for key in early if later[key] != early[key]} == {"team", "chime", "pack"},
            "unexpected changes after preliminary capture")
    require({key for key in later if later[key] != entries[key]} == {"team"},
            "expected exactly one targeted review")
    require(entries["team"]["output_sha256"] != later["team"]["output_sha256"], "missing retest")


if __name__ == "__main__":
    main()
