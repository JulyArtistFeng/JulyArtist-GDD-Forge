"""Replay direct output separately from the failed model transcription trial."""
import json
import subprocess
import sys
from choice_pair import CASES, ROOT

FRESH = [
    ("花粉采集", 10, 0, 25, 5, 3, 4, "TA"),
    ("冰原巡航", 65, 8, 51, 4, 4, 2, "BA"),
    ("高塔发射", -3, 1, -3, 1, 0, 7, "TT"),
    ("林场运木", 40, 2, 28, 0, 6, 1, "TA"),
    ("采集雨露", 25, 0, 60, 8, 1, 5, "BA"),
    ("风筝追光", 70, 4, 44, 1, 8, 9, "AB"),
    ("营地扎帐", 17, 2, 7, 4, 6, 3, "AB"),
    ("维护索道", 35, 5, 50, 2, 5, 1, "TA"),
    ("修补渔网", 14, 3, 14, 2, 3, 0, "BT"),
    ("水车排涝", 0, 4, 20, 0, 6, 4, "BA"),
    ("丛林开路", 10, 3, 12, 4, 0, 3, "AA"),
    ("攀岩架绳", 28, 1, 16, 2, 0, 9, "BB"),
]


def replay(cases):
    for i, (name, a, b, c, d, x, y, expected) in enumerate(cases):
        args = [sys.executable, str(ROOT / "scripts/choice_check.py"), "--letters",
                "--a", str(a), str(b), "--b", str(c), str(d), "--costs", str(x), str(y)]
        if i >= 6:
            args.append("--minimize")
        actual = subprocess.check_output(args, text=True)
        if actual != expected + "\n":
            raise ValueError((name, actual, expected))
    print(f"CLI exact answers {len(cases)}/{len(cases)}")


def scores(name, cases):
    path = ROOT / f"evals/choice-{name}.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf8").splitlines()]
    if len(rows) != 24 or {(r["arm"], r["case"]) for r in rows} != {
            (arm, i) for arm in ("base", "tool") for i in range(12)}:
        raise ValueError("Incomplete model trial")
    if any(r["finish"] != "stop" for r in rows):
        raise ValueError("Unfinished model reply")
    counts = [sum(r["answer"] == cases[r["case"]][-1] for r in rows if r["arm"] == arm)
              for arm in ("base", "tool")]
    print(name, counts)
    return counts


if __name__ == "__main__":
    scores("results", CASES)
    for name, cases in (("direct", CASES), ("fresh", FRESH)):
        replay(cases)
        base, tool = scores(name, cases)
        if tool != len(cases) or tool <= base:
            raise ValueError("Direct output regression")
