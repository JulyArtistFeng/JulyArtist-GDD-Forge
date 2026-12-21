"""Validate release evidence or audit historical records separately."""
import argparse
from pathlib import Path
from run_openrouter import load_rows, validate


def checked(path, partial=False, pilot=False):
    rows = load_rows(path)
    keys = validate(rows, pilot)
    blocks = {(cid, i) for cid, arm, i in keys}
    if not keys or (not pilot and not partial and len(keys) != 243):
        raise ValueError(f"Expected 243 records, got {len(keys)}")
    incomplete = len(blocks) * 3 - len(keys)
    if incomplete:
        raise ValueError(f"Missing {incomplete} responses in started blocks")
    if pilot:
        capped = sum(r["usage"]["completion_tokens"] == 4096 for r in rows)
        print(f"Pilot only: {len(rows)} records, {capped} at cap. Excluded from scoring.")
    else:
        print(f"Verified {len(rows)}/243 records in {len(blocks)} complete blocks")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("jsonl", type=Path)
    parser.add_argument("--allow-partial", action="store_true")
    parser.add_argument("--audit-pilot", action="store_true")
    args = parser.parse_args()
    checked(args.jsonl, args.allow_partial or args.audit_pilot, args.audit_pilot)
