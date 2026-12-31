#!/usr/bin/env python3
"""Validate the frozen v7.2.0 setting/scope evaluation suite.

This checks experiment bookkeeping only. It does not score generated designs,
prove creativity, or certify scope discipline.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

EXPECTED_ARMS = 3
EXPECTED_REPEATS = 3
EXPECTED_DEV = 16
EXPECTED_HELD_OUT = 11


def fail(message: str) -> None:
    raise SystemExit(f"INVALID: {message}")


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("suite.json")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"cannot read valid JSON: {exc}")

    cases = data.get("cases")
    if not isinstance(cases, list) or not cases:
        fail("cases must be a non-empty list")

    ids = [case.get("id") for case in cases]
    if any(not isinstance(item, str) or not item for item in ids):
        fail("every case needs a non-empty string id")
    if len(ids) != len(set(ids)):
        fail("case IDs must be unique")

    for case in cases:
        if case.get("split") not in {"development", "held-out"}:
            fail(f"{case.get('id')}: invalid split")
        if not isinstance(case.get("group"), str) or not case["group"]:
            fail(f"{case.get('id')}: missing group")
        if not isinstance(case.get("prompt"), str) or not case["prompt"].strip():
            fail(f"{case.get('id')}: missing prompt")
        checks = case.get("checks")
        if not isinstance(checks, list) or not checks or any(
            not isinstance(item, str) or not item.strip() for item in checks
        ):
            fail(f"{case.get('id')}: checks must be a non-empty list of strings")

    dev = sum(case["split"] == "development" for case in cases)
    held = sum(case["split"] == "held-out" for case in cases)
    if (dev, held) != (EXPECTED_DEV, EXPECTED_HELD_OUT):
        fail(f"expected {EXPECTED_DEV} development and {EXPECTED_HELD_OUT} held-out cases; got {dev}/{held}")

    plan = data.get("sample_plan", {})
    expected_outputs = len(cases) * EXPECTED_ARMS * EXPECTED_REPEATS
    expected = {
        "independent_samples_per_case_per_arm": EXPECTED_REPEATS,
        "arms": EXPECTED_ARMS,
        "total_outputs": expected_outputs,
        "development_cases": dev,
        "held_out_cases": held,
    }
    if plan != expected:
        fail(f"sample_plan drift: expected {expected}, got {plan}")
    if data.get("total_cases") != len(cases):
        fail("total_cases does not match actual case count")

    required_groups = {
        "scope-governance",
        "full-gdd-scope",
        "explicit-lock",
        "process-only",
        "user-intent-protection",
    }
    present_groups = {case["group"] for case in cases}
    missing = required_groups - present_groups
    if missing:
        fail(f"missing required evaluation groups: {sorted(missing)}")

    print(
        "PASS: suite integrity only — "
        f"{len(cases)} cases ({dev} development, {held} held-out), "
        f"{expected_outputs} planned outputs"
    )


if __name__ == "__main__":
    main()
