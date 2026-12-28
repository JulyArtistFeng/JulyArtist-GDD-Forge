"""Report D12 attempt outcomes separately from accepted records. No model calls."""
import json
from statistics import median
import run_openrouter as run

# Confirmed finish=length at 16384. The original generic ValueError is unclassified.
LENGTH_RUNS = {
    ("D12", "C_candidate", 1): 51955376783,
    ("D12", "C_candidate", 2): 51955945895,
    ("D12", "C_candidate", 3): 51956611999,
}


def token_counts(usage):
    total = usage["completion_tokens"]
    details = usage.get("completion_tokens_details")
    reasoning = details.get("reasoning_tokens") if isinstance(details, dict) else None
    if type(reasoning) is not int or not 0 <= reasoning <= total:
        reasoning = None
    return {"completion_tokens": total, "reasoning_tokens": reasoning}


def report(rows):
    keys = run.validate(rows)
    if keys.intersection(LENGTH_RUNS):
        raise ValueError("An accepted row overlaps a recorded length stop. Audit replacements.")
    cases = json.loads(run.read(run.SUITE))["cases"]
    slots = [(c["id"], arm, i) for c, i, arm in run.select(cases, set(), 243)
             if c["id"] == "D12"]
    if len(slots) != 9 or not set(LENGTH_RUNS).issubset(slots):
        raise ValueError("D12 slot mismatch")
    accepted = {(r["case_id"], r["arm"], r["sample_index"]): r for r in rows
                if r["case_id"] == "D12"}
    outcomes = []
    for key in slots:
        _, arm, i = key
        item = {"arm": arm, "repetition": i}
        if key in accepted:
            item.update(status="accepted", **token_counts(accepted[key]["usage"]))
        elif key in LENGTH_RUNS:
            item.update(status="length", run_id=LENGTH_RUNS[key],
                        completion_tokens=run.BUDGET, reasoning_tokens=None)
        else:
            item.update(status="deferred")
        outcomes.append(item)
    baseline = {}
    for arm in run.ARMS:
        counts = [r["usage"]["completion_tokens"] for r in rows
                  if r["split"] == "development" and r["case_id"] != "D12" and r["arm"] == arm]
        baseline[arm] = {"n": len(counts), "median": median(counts) if counts else None,
                         "maximum": max(counts, default=None)}
    return {"D12": outcomes, "other_development_completion_tokens": baseline,
            "unclassified_attempt_run": 50962560956}


if __name__ == "__main__":
    print(json.dumps(report(run.load_rows(run.OUT / "matched-16k.jsonl")), indent=2))
