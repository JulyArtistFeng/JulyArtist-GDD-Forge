"""Compare a pair of fixed-camera, tightly packed RGB24 frames against local expectations."""
import argparse
import json
from pathlib import Path


def audit(before, after, plan):
    if not isinstance(plan, dict):
        raise ValueError("invalid plan")
    view, delta, zones = (plan.get(k) for k in ("view", "delta", "zones"))
    if (not isinstance(view, list) or len(view) != 2 or
            any(type(v) is not int or v < 1 for v in view)):
        raise ValueError("invalid physical size")
    w, h = view
    if any(not isinstance(f, (bytes, bytearray)) or len(f) != 3 * w * h for f in (before, after)):
        raise ValueError("RGB24 frame size mismatch")
    if type(delta) is not int or not 1 <= delta <= 255:
        raise ValueError("invalid channel delta")
    if not isinstance(zones, list) or not zones:
        raise ValueError("missing zones")
    seen, results, issues = set(), [], []
    active, stable = False, False
    for zone in zones:
        if not isinstance(zone, dict):
            raise ValueError("invalid zone")
        name, rect = zone.get("name"), zone.get("rect")
        if not isinstance(name, str) or not name.strip() or name.strip() in seen:
            raise ValueError("empty or repeated name")
        name = name.strip()
        seen.add(name)
        if not isinstance(rect, list) or len(rect) != 4 or any(type(i) is not int for i in rect):
            raise ValueError(f"invalid rectangle for {name}")
        x, y, width, height = rect
        if min(x, y) < 0 or min(width, height) <= 0 or x + width > w or y + height > h:
            raise ValueError(f"rectangle outside view for {name}")
        lo, hi = zone.get("min"), zone.get("max")
        if type(lo) not in (int, float) or type(hi) not in (int, float) or not 0 <= lo <= hi <= 1:
            raise ValueError(f"invalid bounds for {name}")
        active |= lo > 0
        stable |= lo == 0 and hi < 1
        count = 0
        for row in range(y, y + height):
            start = 3 * (row * w + x)
            for i in range(start, start + 3 * width, 3):
                if any(abs(before[j] - after[j]) >= delta for j in range(i, i + 3)):
                    count += 1
        fraction = count / (width * height)
        results.append(dict(name=name, changed=count, fraction=fraction))
        if not lo <= fraction <= hi:
            issues.append(name)
    if not (active and stable):
        raise ValueError("include both expected motion and a stable control")
    return dict(zones=results, issues=issues)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("before", "after", "plan"):
        p.add_argument(key, type=Path)
    args = p.parse_args()
    try:
        result = audit(args.before.read_bytes(), args.after.read_bytes(),
                       json.loads(args.plan.read_text(encoding="utf-8-sig")))
    except (ValueError, OSError) as exc:
        p.error(str(exc))
    print(json.dumps(result, allow_nan=False))
    return int(bool(result["issues"]))


if __name__ == "__main__":
    raise SystemExit(main())
