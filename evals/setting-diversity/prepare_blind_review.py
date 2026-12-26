#!/usr/bin/env python3
"""Create blinded reviewer packets from complete JSONL experiment outputs.

The answer-to-arm key is written separately. Keep it with the experiment
custodian; never give it to reviewers before all scores are locked.
"""
from __future__ import annotations
import argparse, json, secrets
from validate_results import checked
from run_openrouter import SUITE, read
from pathlib import Path



def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("jsonl", type=Path)
    p.add_argument("--out-dir", type=Path, required=True)
    args = p.parse_args()
    rows = checked(args.jsonl)
    cases = {c["id"]: c for c in json.loads(read(SUITE))["cases"]}
    grouped = {}
    for row in rows:
        grouped.setdefault((row["case_id"], row["sample_index"]), []).append(row)
    rng = secrets.SystemRandom()
    packet, key = [], []
    for (case_id, sample_index), triplet in sorted(grouped.items()):
        shuffled = list(triplet)
        rng.shuffle(shuffled)
        labels = ("Response X", "Response Y", "Response Z")
        for label, row in zip(labels, shuffled):
            rid = secrets.token_hex(16)
            packet.append({
                "review_id": rid, "case_id": case_id, "sample_index": sample_index,
                "task": cases[case_id]["prompt"], "checks": cases[case_id]["checks"],
                "blind_label": label, "output": row["output"],
            })
            key.append({"review_id": rid, "arm": row["arm"], "model": row["model"],
                        "provider": row.get("provider"), "prompt_sha256": row.get("prompt_sha256"),
                        "output_sha256": row.get("output_sha256")})
    rng.shuffle(packet)
    args.out_dir.mkdir(parents=True, exist_ok=False, mode=0o700)
    (args.out_dir / "review-packet.jsonl").write_text(
        "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in packet), encoding="utf-8")
    (args.out_dir / "custodian-key.jsonl").write_text(
        "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in key), encoding="utf-8")
    print(f"Prepared {len(packet)} blinded responses from {len(grouped)} paired blocks.")
    print("Share review-packet.jsonl only; retain custodian-key.jsonl until ratings are locked.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
