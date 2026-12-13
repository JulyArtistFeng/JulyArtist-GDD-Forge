"""Check PNG sprite sheet geometry against project-defined families, without decoding images."""
import argparse
import json
from pathlib import Path
import struct
import zlib


def require(condition, issue):
    if not condition:
        raise ValueError(issue)


def pair(value, minimum):
    return isinstance(value, list) and len(value) == 2 and all(
        type(n) is int and n >= minimum for n in value)


def measure(path):
    with path.open("rb") as stream:
        raw = stream.read(33)
    require(len(raw) == 33 and raw[:16] == b"\x89PNG\r\n\x1a\n\0\0\0\rIHDR",
            "missing PNG header")
    require(zlib.crc32(raw[12:29]) == int.from_bytes(raw[29:33], "big"), "bad IHDR checksum")
    width, height = struct.unpack(">II", raw[16:24])
    require(0 < width < 2**31 and 0 < height < 2**31, "invalid dimensions")
    return width, height


def audit(model, root):
    root = Path(root).resolve()
    require(isinstance(model, dict) and set(model) == {"families", "sheets"}, "invalid manifest")
    groups, rows = model["families"], model["sheets"]
    require(isinstance(groups, dict) and groups and isinstance(rows, list) and rows, "empty input")
    for name, family in groups.items():
        require(isinstance(name, str) and name.strip() and isinstance(family, dict)
                and set(family) == {"frame", "anchor"} and pair(family["frame"], 1)
                and pair(family["anchor"], 0)
                and all(a < w for a, w in zip(family["anchor"], family["frame"])),
                f"bad family {name}")
    issues, seen = [], set()
    for i, row in enumerate(rows):
        require(isinstance(row, dict) and set(row) == {"path", "family", "grid", "anchor"}
                and isinstance(row["family"], str) and row["family"] in groups
                and isinstance(row["path"], str) and row["path"].strip()
                and pair(row["grid"], 1) and pair(row["anchor"], 0), f"invalid sheet {i}")
        key = row["path"]
        rel = Path(key)
        require(not rel.anchor and ".." not in rel.parts and ":" not in key, "use relative paths")
        path = (root / rel).resolve()
        require(path.is_relative_to(root) and path not in seen, "external or duplicate file")
        seen.add(path)
        family = groups[row["family"]]
        if row["anchor"] != family["anchor"]:
            issues.append(f"{key}: declared anchor differs")
        expected = tuple(a * b for a, b in zip(row["grid"], family["frame"]))
        try:
            require(path.is_file(), "missing file")
            actual = measure(path)
            if expected != actual:
                issues.append(f"{key}: expected {expected}, measured {actual}")
        except (ValueError, OSError) as exc:
            issues.append(f"{key}: {exc}")
    return issues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args()
    try:
        issues = audit(json.loads(args.input.read_text(encoding="utf-8-sig")), args.input.parent)
    except (ValueError, OSError, RuntimeError) as exc:
        print("INVALID", exc)
        raise SystemExit(2)
    print("BLOCK" if issues else "PASS (headers and declared anchors only)", *issues, sep="\n")
    raise SystemExit(int(bool(issues)))
