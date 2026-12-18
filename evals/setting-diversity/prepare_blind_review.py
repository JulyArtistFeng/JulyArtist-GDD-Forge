#!/usr/bin/env python3
"""Create blinded reviewer packets from complete JSONL experiment outputs.

The answer-to-arm key is written separately. Keep it with the experiment
custodian; never give it to reviewers before all scores are locked.
"""
from __future__ import annotations
import argparse, hashlib, json, random
from pathlib import Path

ARMS = ("A_no_skill", "B_v7.1.0", "C_candidate")

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("jsonl", type=Path)
    p.add_argument("--out-dir", type=Path, required=True)
    p.add_argument("--seed", type=int, default=720243)
    args = p.parse_args()
    rows = [json.loads(x) for x in args.jsonl.read_text(encoding="utf-8").splitlines() if x.strip()]
    keys = {(r["case_id"], r["sample_index"], r["arm"]) for r in rows}
    if len(keys) != 243 or len(rows) != 243:
        raise SystemExit(f"Need exactly 243 unique records; found {len(rows)}")
    models = {r["model"] for r in rows}
    if len(models) != 1:
        raise SystemExit(f"Model drift: {sorted(models)}")
    expected = {(case, sample, arm) for case in {r["case_id"] for r in rows} for sample in (1,2,3) for arm in ARMS}
    if keys != expected:
        raise SystemExit("Missing or unexpected paired samples")
    grouped = {}
    for row in rows:
        grouped.setdefault((row["case_id"], row["sample_index"]), []).append(row)
    rng = random.Random(args.seed)
    packet, key = [], []
    for (case_id, sample_index), triplet in sorted(grouped.items()):
        shuffled = list(triplet)
        rng.shuffle(shuffled)
        labels = ("Response X", "Response Y", "Response Z")
        for label, row in zip(labels, shuffled):
            rid = hashlib.sha256(f"{args.seed}:{case_id}:{sample_index}:{label}".encode()).hexdigest()[:16]
            packet.append({
                "review_id": rid, "case_id": case_id, "sample_index": sample_index,
                "blind_label": label, "output": row["output"],
            })
            key.append({"review_id": rid, "arm": row["arm"], "model": row["model"],
                        "provider": row.get("provider"), "prompt_sha256": row.get("prompt_sha256"),
                        "output_sha256": row.get("output_sha256")})
    rng.shuffle(packet)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "review-packet.jsonl").write_text(
        "".join(json.dumps(x, ensure_ascii=False) + "\\n" for x in packet), encoding="utf-8")
    (args.out_dir / "custodian-key.jsonl").write_text(
        "".join(json.dumps(x, ensure_ascii=False) + "\\n" for x in key), encoding="utf-8")
    print(f"Prepared {len(packet)} blinded responses from {len(grouped)} paired blocks.")
    print("Share review-packet.jsonl only; retain custodian-key.jsonl until ratings are locked.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
