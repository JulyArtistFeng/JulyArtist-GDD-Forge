"""Check tracked screen points during an orthographic translation at fixed zoom."""
import argparse
import json
import math
from pathlib import Path


def pair(value):
    if not isinstance(value, list) or len(value) != 2 or not all(
        type(x) in (float, int) and math.isfinite(x) for x in value
    ):
        raise ValueError("expected two finite pixel coordinates")
    return complex(*value)


def audit(rows, world, tolerance):
    if not isinstance(rows, list) or len(rows) < 5:
        raise ValueError("provide at least five ordered frames")
    if not math.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("tolerance must be finite and positive")
    if not world or set(world).intersection({"pan", "hud", "hit"}):
        raise ValueError("provide distinct world and interface landmarks")
    tracks = {name: [] for name in [*world, "hud", "hit"]}
    cameras = []
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("expected a frame object")
        pan = pair(row.get("pan"))
        cameras.append(pan)
        for name, samples in tracks.items():
            samples.append(pair(row.get(name)) + (pan if name in world else 0))
    if max(abs(p - cameras[0]) for p in cameras) <= 2 * tolerance:
        raise ValueError("insufficient camera travel for the tolerance")
    peaks = {}
    for name, points in tracks.items():
        errors = [abs(p - points[0]) for p in points]
        peaks[name] = {"pixels": max(errors), "frame": errors.index(max(errors))}
    return {"peaks": peaks, "issues": [n for n, v in peaks.items() if v["pixels"] > tolerance]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("--world", action="append", required=True)
    parser.add_argument("--tolerance", type=float, required=True)
    args = parser.parse_args()
    try:
        report = audit(json.loads(args.trace.read_text(encoding="utf8")), args.world, args.tolerance)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2))
    raise SystemExit(int(bool(report["issues"])))
