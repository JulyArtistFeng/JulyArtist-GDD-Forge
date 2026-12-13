"""Compare ordered, aligned observations from two replays. No engine required."""
import argparse
import json
import math
from pathlib import Path


def check(test, msg):
    if not test:
        raise ValueError(msg)


def scalar(value):
    return type(value) in (bool, str, int) or (type(value) is float and math.isfinite(value))


def validate(trace):
    check(isinstance(trace, dict) and set(trace) == {"scenario", "steps"}, "need scenario and steps")
    check(isinstance(trace["scenario"], str) and trace["scenario"].strip(), "empty scenario")
    steps = trace["steps"]
    check(isinstance(steps, list) and steps, "empty trace")
    seen = set()
    for i, step in enumerate(steps):
        check(isinstance(step, dict) and set(step) == {"event", "observe"}, f"step {i}: fields")
        event, obs = step["event"], step["observe"]
        check(isinstance(event, str) and event.strip() and event not in seen,
              f"step {i}: use unique event ids with occurrence numbers")
        seen.add(event)
        check(isinstance(obs, list) and obs, f"{event}: empty observations")
        labels = set()
        for pair in obs:
            check(isinstance(pair, list) and len(pair) == 2, f"{event}: need [label, scalar]")
            key, val = pair
            check(isinstance(key, str) and key.strip() and key not in labels and scalar(val),
                  f"{event}: duplicate label or invalid observation")
            labels.add(key)


def compare(expected, actual):
    for trace in (expected, actual):
        validate(trace)
    check(expected["scenario"] == actual["scenario"], "different scenario or starting conditions")
    left, right = expected["steps"], actual["steps"]
    for index, (a, b) in enumerate(zip(left, right)):
        event = a["event"]
        if event != b["event"]:
            return dict(result="UNALIGNED", step=index, expected=event, actual=b["event"])
        for (key, want), (other, got) in zip(a["observe"], b["observe"]):
            if key != other:
                return dict(result="UNALIGNED", event=event, expected=key, actual=other)
            if type(want) is not type(got) or want != got:
                return dict(result="DIFF", event=event, field=key, expected=want, actual=got)
        if len(a["observe"]) != len(b["observe"]):
            return dict(result="UNALIGNED", event=event, reason="observation count")
    if len(left) != len(right):
        return dict(result="UNALIGNED", step=min(len(left), len(right)), reason="event count")
    return dict(result="MATCH", steps=len(left))


def unique(pairs):
    check(len(dict(pairs)) == len(pairs), "duplicate JSON key")
    return dict(pairs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("expected", type=Path)
    parser.add_argument("actual", type=Path)
    args = parser.parse_args()
    try:
        result = compare(*(json.loads(p.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
                           for p in (args.expected, args.actual)))
    except (OSError, ValueError, RecursionError) as exc:
        print("INVALID", exc)
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return {"MATCH": 0, "DIFF": 1, "UNALIGNED": 2}[result["result"]]


if __name__ == "__main__":
    raise SystemExit(main())
