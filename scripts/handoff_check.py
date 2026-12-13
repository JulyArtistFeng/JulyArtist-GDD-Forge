"""Verify a scoped production manifest. Never execute files from the package."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath


def need(ok, where):
    if not ok:
        raise ValueError(where)


def unique(pairs):
    need(len(pairs) == len(dict(pairs)), "duplicate JSON field")
    return dict(pairs)


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


def name(value):
    return type(value) is str and value.strip() == value and 0 < len(value) <= 160


def labels(items):
    return type(items) is list and all(map(name, items)) and len(set(items)) == len(items)


def local(root, rel):
    need(name(rel) and "\\" not in rel and ":" not in rel, f"invalid path {rel}")
    parts = PurePosixPath(rel)
    need(not parts.is_absolute() and ".." not in parts.parts and parts.as_posix() == rel, rel)
    path = (root / rel).resolve()
    need(path.is_relative_to(root), f"path escapes package: {rel}")
    return path


def audit(path):
    root = path.resolve().parent
    doc = read(path)
    need(type(doc) is dict and set(doc) == {"format", "units", "targets"}
         and doc["format"] == "gdd-handoff/1", "expected gdd-handoff/1")
    units, targets = doc["units"], doc["targets"]
    need(type(units) is list and units and type(targets) is dict and targets, "empty manifest")
    index, owners, issues, pending = {}, {}, {}, {}
    for unit in units:
        need(type(unit) is dict and set(unit) == {"id", "owner", "requires", "artifacts",
             "acceptance", "recovery", "evidence"}, "unit fields")
        key = unit["id"]
        need(name(key) and key not in index, f"duplicate or invalid unit {key}")
        need(all(name(unit[k]) for k in ("owner", "acceptance", "recovery")), key)
        need(labels(unit["requires"]), f"{key}: bad dependencies")
        need(type(unit["artifacts"]) is dict and unit["artifacts"], f"{key}: no artifacts")
        index[key] = unit
        pending[key] = set(unit["requires"])
        for rel, digest in unit["artifacts"].items():
            file = local(root, rel)
            need(file not in owners, f"conflicting owners of {rel}")
            owners[file] = key
            need(type(digest) is str and len(digest) == 64 and
                 all(c in "0123456789abcdef" for c in digest), f"{key}: digest {rel}")
            if not file.is_file() or not file.stat().st_size:
                issues.setdefault(key, []).append("missing or empty: " + rel)
            elif hashlib.sha256(file.read_bytes()).hexdigest() != digest:
                issues.setdefault(key, []).append("stale: " + rel)
            elif file.suffix.lower() == ".json":
                try:
                    read(file)
                except ValueError:
                    issues.setdefault(key, []).append("invalid JSON: " + rel)
        proof = unit["evidence"]
        if proof is None:
            issues.setdefault(key, []).append("no evidence")
        else:
            need(name(proof) and proof in unit["artifacts"], f"{key}: unbound evidence")
            if key not in issues:
                receipt = read(local(root, proof))
                need(type(receipt) is dict and receipt.get("unit") == key, f"{key}: receipt owner")
                sources = {k: v for k, v in unit["artifacts"].items() if k != proof}
                if (not sources or receipt.get("inputs") != sources or receipt.get("status") != "pass"
                        or not labels(receipt.get("checks")) or not receipt["checks"]):
                    issues.setdefault(key, []).append("missing checks, failed or stale evidence")
    for key, deps in pending.items():
        need(deps <= index.keys(), f"{key}: undefined {sorted(deps - index.keys())}")
    order = []
    while pending:
        batch = sorted(k for k, deps in pending.items() if not deps)
        need(batch, f"unseeded dependency cycle or downstream units: {sorted(pending)}")
        for key in batch:
            del pending[key]
            order.append(key)
            for dep in index[key]["requires"]:
                if dep in issues:
                    issues.setdefault(key, []).append("blocked by " + dep)
        for deps in pending.values():
            deps.difference_update(batch)
    report = {}
    for target, roots in targets.items():
        need(name(target) and labels(roots) and roots and set(roots) <= index.keys(), "target roots")
        report[target] = "BLOCK" if any(k in issues for k in roots) else "PASS"
    return {"result": "BLOCK" if issues else "PASS", "targets": report, "order": order,
            "issues": issues, "scope": "declared files, recorded evidence and dependencies only"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--target")
    args = parser.parse_args()
    try:
        result = audit(args.manifest)
        need(not args.target or args.target in result["targets"], "unknown target")
        print(json.dumps(result, ensure_ascii=False))
        return int(result["targets"].get(args.target, result["result"]) != "PASS")
    except (OSError, ValueError, RuntimeError, RecursionError) as exc:
        print("INVALID", exc)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
