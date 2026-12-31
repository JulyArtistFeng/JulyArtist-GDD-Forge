"""Supplemental collection. Never edit the frozen ledger or count failed attempts."""
import json
import os
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
import run_openrouter as r


def collect(rows):
    keys = r.validate(rows)
    cases = json.loads(r.read(r.SUITE))["cases"]
    pending = r.select(cases, keys, 243)
    if len(keys) != 238 or {(c["id"], a, i) for c, i, a in pending} != set(r.LENGTH_RUNS):
        raise ValueError("Unexpected baseline")
    ids = {x["provider_response_id"] for x in rows}

    def ask(task):
        c, i, a = task
        messages = r.build_messages(c, a, r.skill_context(a))
        try:
            result = r.request(r.MODEL, messages, 0.7, r.BUDGET)
        except RuntimeError as exc:
            if str(exc) not in ("OpenRouter HTTP 502", "OpenRouter HTTP 503", "OpenRouter HTTP 504"):
                raise
            result = {"error": {"code": int(str(exc)[-3:])}}
        return messages, result

    with ThreadPoolExecutor(max_workers=3) as pool:
        for attempt in range(2, 4):
            if not pending:
                break
            again = []
            jobs = [(task, pool.submit(ask, task)) for task in pending]
            for task, job in jobs:
                messages, result = job.result()
                c, i, a = task
                row = dict(case_id=c["id"], split=c["split"], group=c["group"], arm=a,
                           sample_index=i, supplemental_attempt=attempt,
                           original_failure_run=r.LENGTH_RUNS[c["id"], a, i],
                           run=os.environ["GITHUB_RUN_ID"], model=r.MODEL, temperature=0.7,
                           max_tokens=r.BUDGET, snapshot=r.FROZEN,
                           created_at_utc=datetime.now(timezone.utc).isoformat(),
                           prompt_sha256=r.sha(json.dumps(messages, ensure_ascii=False, sort_keys=True)))
                if isinstance(result, dict) and "error" in result:
                    err = result["error"]
                    code = err.get("code") if isinstance(err, dict) else None
                    print("supplement_error", a, i, attempt, code if type(code) is int else "unknown", flush=True)
                    if code in (502, 503, 504) and not any(k in result for k in ("usage", "choices", "id")):
                        again.append(task)
                        continue
                    return 2
                try:
                    text = r.parse_response(result, ids)
                except r.LengthStop:
                    row.update(finish_reason="length")
                    again.append(task)
                else:
                    row.update(finish_reason="stop", output=text, output_sha256=r.sha(text))
                ids.add(result["id"])
                row.update(provider_response_id=result["id"], usage=result["usage"], provider=result.get("provider"))
                print("supplement_record " + json.dumps(row, ensure_ascii=False), flush=True)
            pending = again
    print("supplement_remaining", len(pending))
    return 2 if pending else 0
