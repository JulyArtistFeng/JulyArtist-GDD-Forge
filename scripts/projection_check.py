"""Compare independently observed screen anchors in physical pixels."""
import argparse
import json
import math
from pathlib import Path
import re


def numeric(value):
    return type(value) in (int, float) and abs(value) < 1e12 and math.isfinite(value)


def audit(rows, points, views, tolerance):
    if not numeric(tolerance) or tolerance < 0:
        raise ValueError("invalid tolerance")
    if not isinstance(rows, list) or not points or not views:
        raise ValueError("supply rows, points and views")
    if any(not isinstance(p, str) or not p.strip() for p in points):
        raise ValueError("invalid landmark")
    if any(not re.fullmatch(r"[1-9][0-9]*x[1-9][0-9]*", v) for v in views):
        raise ValueError("invalid view")
    required = {(p, v) for p in points for v in views}
    seen = set()
    issues = []
    for i, row in enumerate(rows):
        if not isinstance(row, dict):
            raise ValueError(f"invalid row {i}")
        size = row.get("view")
        p = row.get("point")
        if (not isinstance(size, list) or len(size) != 2 or
                any(type(n) is not int or n <= 0 for n in size) or
                not isinstance(p, str) or not p.strip()):
            raise ValueError(f"invalid identity at {i}")
        key = (p, f"{size[0]}x{size[1]}")
        if key in seen:
            issues.append(f"duplicate {key}")
        seen.add(key)
        for field in ("surface", "actor"):
            a = row.get(field)
            if not isinstance(a, list) or len(a) != 2 or not all(map(numeric, a)):
                raise ValueError(f"invalid {field} at {i}")
            if any(x < 0 or x >= n for x, n in zip(a, size)):
                issues.append(f"offscreen {field} at {key}")
        distance = math.dist(row["actor"], row["surface"])
        if distance > tolerance:
            issues.append(f"offset {distance:.3f} px at {key}")
    return issues + [f"missing {k}" for k in sorted(required - seen)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--point", required=True, action="append")
    parser.add_argument("--view", required=True, action="append")
    parser.add_argument("--tolerance", required=True, type=float)
    args = parser.parse_args()
    try:
        data = json.loads(args.path.read_text(encoding="utf-8-sig"))
        issues = audit(data, args.point, args.view, args.tolerance)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps({"observations": len(data), "issues": issues}))
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())
