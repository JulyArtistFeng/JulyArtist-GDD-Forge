"""Track direction along sampled brightness profiles from a locked camera."""
import argparse
import json
import math
from pathlib import Path


def measure(profiles, radius, sign):
    if type(sign) is not int or sign not in (-1, 1):
        raise ValueError("direction must be -1 or 1")
    if type(radius) is not int or radius < 1:
        raise ValueError("invalid search radius")
    if not isinstance(profiles, list) or len(profiles) < 5:
        raise ValueError("need at least five consecutive profiles")
    for row in profiles:
        if (not isinstance(row, list) or len(row) < 2 * radius + 5 or
                len(row) != len(profiles[0]) or
                any(type(v) not in (int, float) or not 0 <= v <= 255 for v in row)):
            raise ValueError("invalid brightness profile")
    avg = [sum(c) / len(c) for c in zip(*profiles)]
    data = [[v - a for v, a in zip(row, avg)] for row in profiles]
    # Every trial uses the same source pixels. Subtract static texture first.
    x = range(radius, len(avg) - radius)
    pairs = list(zip(data, data[1:]))
    energy = sum(a[i] ** 2 for a, _ in pairs for i in x)
    if energy < len(x) * len(pairs):
        return dict(result="inconclusive", reason="low temporal contrast")
    scores = {}
    for d in range(-radius, radius + 1):
        norm = sum(b[i + d] ** 2 for _, b in pairs for i in x)
        cross = sum(a[i] * b[i + d] for a, b in pairs for i in x)
        scores[d] = cross / math.sqrt(energy * norm) if norm else 0.
    best = max(scores, key=scores.get)
    opposite = max(v for d, v in scores.items() if d * best <= 0)
    if abs(best) == radius or scores[best] < .4 or scores[best] - opposite < .08:
        return dict(result="inconclusive", scores=scores)
    return dict(result="aligned" if best * sign > 0 else "reversed",
                shift=best, scores=scores)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("profiles", type=Path)
    p.add_argument("--radius", required=True, type=int)
    p.add_argument("--sign", required=True, type=int)
    args = p.parse_args()
    try:
        report = measure(json.loads(args.profiles.read_text(encoding="utf-8-sig")),
                         args.radius, args.sign)
    except (ValueError, OSError) as exc:
        p.error(str(exc))
    print(json.dumps(report))
    return int(report["result"] != "aligned")


if __name__ == "__main__":
    raise SystemExit(main())
