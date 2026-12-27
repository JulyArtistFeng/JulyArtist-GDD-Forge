"""Inspect progress without printing responses or admitting partial data to review."""
import json
import run_openrouter as run


def summarize(cases, keys, held):
    blocks = {(case["id"], i) for case in cases for i in (1, 2, 3)}
    if not set(held) <= blocks:
        raise ValueError("Unknown held block")
    missing = {(cid, i): [a for a in run.ARMS if (cid, a, i) not in keys]
               for cid, i in sorted(blocks)}
    batch = run.select(cases, keys, 48, held)
    pending = sum(len(v) for k, v in missing.items() if k not in held)
    blocked = sum(len(missing[k]) for k in held)
    if pending + blocked + len(keys) != len(blocks) * len(run.ARMS):
        raise ValueError("Unexpected checkpoint keys")
    return {
        "accepted": len(keys),
        "target": len(blocks) * len(run.ARMS),
        "complete_triplets": sum(not arms for arms in missing.values()),
        "unmatched_records": sum(3 - len(v) for v in missing.values() if v),
        "missing_held": blocked,
        "missing_runnable": pending,
        "next_batch_size": len(batch),
        "next_request": [batch[0][0]["id"], batch[0][1], batch[0][2]] if batch else None,
        "incomplete_started_or_held": [
            {"case": cid, "repetition": i, "held": (cid, i) in held, "missing": arms}
            for (cid, i), arms in missing.items()
            if arms and (len(arms) < 3 or (cid, i) in held)
        ],
    }


if __name__ == "__main__":
    rows = run.load_rows(run.OUT / "matched-16k.jsonl")
    keys = run.validate(rows)
    cases = json.loads(run.read(run.SUITE))["cases"]
    print(json.dumps(summarize(cases, keys, run.HELD_BLOCKS), indent=2))
