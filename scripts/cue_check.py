"""Check continuous availability of declared game cues under capability loss."""
import argparse
import json
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def record(obj, fields, where):
    require(isinstance(obj, dict) and set(obj) == set(fields), f"{where}: expected {fields}")


def label(name):
    return isinstance(name, str) and name.strip() == name and 0 < len(name) <= 96


def names(value, where):
    require(isinstance(value, list) and all(map(label, value)) and len(set(value)) == len(value),
            f"{where}: expected a list of unique names")
    return set(value)


def span(value, where):
    require(isinstance(value, list) and len(value) == 2 and all(type(i) is int for i in value)
            and value[0] < value[1], f"{where}: expected increasing integer bounds")
    return value


def unique(pairs):
    require(len(pairs) == len(dict(pairs)), "duplicate object key")
    return dict(pairs)


def audit(doc):
    record(doc, ("clock", "capabilities", "profiles", "facts"), "root")
    require(label(doc["clock"]), "name the clock")
    allowed = names(doc["capabilities"], "capabilities")
    profiles = doc["profiles"]
    require(isinstance(profiles, dict) and profiles.get("baseline") == [],
            "profiles require an unmodified baseline")
    disabled = {}
    for mode, drops in profiles.items():
        require(label(mode), "invalid profile")
        disabled[mode] = names(drops, mode)
        require(disabled[mode] <= allowed, f"{mode}: unknown capability")

    facts = doc["facts"]
    require(isinstance(facts, dict) and facts, "empty facts")
    gaps = []
    for fact, rule in facts.items():
        require(label(fact), "invalid fact")
        record(rule, ("window", "alternatives"), fact)
        start, stop = span(rule["window"], fact)
        cues = rule["alternatives"]
        require(isinstance(cues, dict), f"{fact}: expected named alternatives")
        spans = []
        for key, cue in cues.items():
            require(label(key), f"{fact}: invalid cue")
            record(cue, ("active", "requires"), key)
            lo, hi = span(cue["active"], key)
            needs = names(cue["requires"], key)
            require(needs <= allowed, f"{key}: unknown capability")
            spans.append((lo, hi, needs))
        spans.sort(key=lambda row: row[:2])
        for mode, missing in disabled.items():
            cursor = start
            for lo, hi, needs in spans:
                if needs & missing or hi <= cursor:
                    continue
                if lo > cursor:
                    break
                cursor = max(cursor, hi)
                if cursor >= stop:
                    break
            if cursor < stop:
                gaps.append(dict(fact=fact, profile=mode, first_missing=cursor))
    return dict(result="BLOCK" if gaps else "PASS", clock=doc["clock"],
                checks=len(facts) * len(profiles), gaps=gaps)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    try:
        raw = parser.parse_args().file.read_text(encoding="utf-8-sig")
        result = audit(json.loads(raw, object_pairs_hook=unique))
    except (OSError, ValueError, RecursionError) as exc:
        print("INVALID", exc)
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return int(bool(result["gaps"]))


if __name__ == "__main__":
    raise SystemExit(main())
