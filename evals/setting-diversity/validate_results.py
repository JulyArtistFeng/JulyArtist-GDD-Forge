#!/usr/bin/env python3
"""Validate collected LLM experiment records; does not score design quality."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path

ARMS = {"A_no_skill", "B_v7.1.0", "C_candidate"}

def fail(message: str) -> None:
    raise SystemExit(f"INVALID: {message}")

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("jsonl", type=Path)
    p.add_argument("--allow-partial", action="store_true")
    args = p.parse_args()
    rows = []
    seen = set()
    models = set()
    for line_no, line in enumerate(args.jsonl.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            fail(f"line {line_no}: invalid JSON: {exc}")
        key = (row.get("case_id"), row.get("arm"), row.get("sample_index"))
        if key in seen:
            fail(f"duplicate sample key: {key}")
        seen.add(key)
        if row.get("arm") not in ARMS:
            fail(f"line {line_no}: invalid arm")
        output = row.get("output")
        if not isinstance(output, str) or not output.strip():
            fail(f"line {line_no}: missing output")
        if hashlib.sha256(output.encode()).hexdigest() != row.get("output_sha256"):
            fail(f"line {line_no}: output hash mismatch")
        if not row.get("model") or not row.get("prompt_sha256"):
            fail(f"line {line_no}: missing model or prompt hash")
        models.add(row["model"])
        rows.append(row)
    if len(models) > 1:
        fail(f"model drift detected: {sorted(models)}")
    # Require complete A/B/C triplets for each case/sample.
    blocks = {}
    for row in rows:
        blocks.setdefault((row["case_id"], row["sample_index"]), set()).add(row["arm"])
    partial = [key for key, arms in blocks.items() if arms != ARMS]
    if partial:
        fail(f"incomplete paired blocks: {partial[:10]}")
    if not args.allow_partial and len(rows) != 243:
        fail(f"expected 243 records, found {len(rows)}")
    print(f"PASS: {len(rows)}/243 records; {len(blocks)} complete paired blocks; models={sorted(models)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
