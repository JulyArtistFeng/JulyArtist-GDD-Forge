#!/usr/bin/env python3
"""Run resumable, isolated OpenRouter chat-completion evaluations.

No API key is read from files or printed. One JSONL record is appended per
successful sample. Run repeatedly with --limit to respect free-tier quotas.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EVAL = ROOT / "evals" / "setting-diversity"
ENTRY = EVAL / "skill-v7.1.0.md"  # 38cec5c, independent of the PR merge tree
SCOPE = EVAL / "scope-v7.1.0.md"  # source digest frozen before v7.5
SUITE = EVAL / "suite.json"
OUT = EVAL / "runs" / "openrouter"
URL = "https://openrouter.ai/api/v1/chat/completions"
ARMS = ("A_no_skill", "B_v7.1.0", "C_candidate")


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def skill_context(arm: str) -> str:
    if arm == "A_no_skill":
        return ""
    chunks = [
        "# Applied GDD-Forge Skill snapshot\n",
        "## SKILL.md\n" + read(ENTRY),
        "## Canonical scope standard\n" + read(SCOPE),
    ]
    if arm == "C_candidate":
        chunks += [
            "## Experimental creative-origin instruction\n" + read(EVAL / "candidate-instruction.md"),
            "## Experimental scope governor\n" + read(EVAL / "scope-governor.md"),
        ]
    return "\n\n".join(chunks)


def build_messages(case: dict, arm: str, context: str) -> list[dict]:
    system = (
        "你是一名资深商业游戏设计师。严格遵循用户约束，提供有辨识度、可玩且可交付的设计。"
        "不得展示隐藏思维过程。若任务要求完整文档，完整完成；不要提及实验组或评分标准。"
    )
    if context:
        system += "\n\n以下是本次实验指定使用的 Skill 内容。将其作为设计规范遵循：\n" + context
    user = (
        f"案例编号：{case['id']}\n任务：{case['prompt']}\n"
        f"交付检查点：\n" + "\n".join(f"- {x}" for x in case["checks"])
    )
    return [{"role": "system", "content": system}, {"role": "user", "content": user}]


class Rejected(ValueError):
    """Only fixed, non-sensitive diagnostics may reach the job log."""


class LengthStop(Rejected):
    """Confirmed budget exhaustion, distinct from missing or invalid metadata."""


def parse_response(result, ids):
    if not isinstance(result, dict) or "error" in result:
        raise Rejected("invalid envelope or provider error")
    choices = result.get("choices")
    if not isinstance(choices, list) or len(choices) != 1 or not isinstance(choices[0], dict):
        raise Rejected("invalid choices")
    item = choices[0]
    if result.get("model") != MODEL:
        raise Rejected("model mismatch")
    rid = result.get("id")
    if not isinstance(rid, str) or not rid.strip() or rid in ids:
        raise Rejected("missing or duplicate response id")
    usage = result.get("usage")
    if not isinstance(usage, dict) or type(usage.get("cost")) not in (int, float) or usage["cost"] != 0:
        raise Rejected("missing or nonzero cost")
    count = usage.get("completion_tokens")
    if type(count) is not int or count <= 0:
        raise Rejected("invalid completion token count")
    finish = item.get("finish_reason")
    if finish == "length" and count == BUDGET:
        raise LengthStop(f"completion rejected finish=length tokens={count}")
    if finish != "stop" or count >= BUDGET:
        reason = finish if finish in ("stop", "length", "content_filter", "error") else "unknown"
        raise Rejected(f"completion rejected finish={reason} tokens={count}")
    message = item.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    if not isinstance(content, str) or not content.strip():
        raise Rejected("empty or non-text content")
    return content


def request(model: str, messages: list[dict], temperature: float, max_tokens: int) -> dict:
    if model != MODEL:
        raise ValueError("Only the locked free model is permitted")
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        raise RuntimeError("OPENROUTER_API_KEY is not configured")
    payload = json.dumps({
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": False,
        "provider": {"max_price": {"prompt": 0, "completion": 0, "request": 0}},
    }).encode("utf-8")
    req = urllib.request.Request(URL, data=payload, headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge",
        "X-Title": "JulyArtist-GDD-Forge v7.2.0 Evaluation",
    }, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=600) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"OpenRouter HTTP {exc.code}") from exc
    except OSError as exc:
        raise RuntimeError("provider transport failure") from exc


MODEL = "nvidia/nemotron-3.5-super-vl:free"
BUDGET = 16384
FROZEN = {
    "suite_sha256": "b3eca9c91954220b898217b452b25f9281ec19cabe03e5551741845612aeeaa8",
    "skill_sha256": "9b65ff98acbdb3c8020cc14e5f40a48ff252664b1166418a31db13b6b0bb633b",
    "scope_standard_sha256": "789cb8bc717684df1b64c12dc2501503bc90605749048aeab4c2e6a321d88e62",
    "candidate_instruction_sha256": "63b73bb8046e0622de43bc00a8654ab91b5f798c83c0afe69030d87c7b714f28",
    "scope_governor_sha256": "25a04a292d1134c16b29deea30e96819df1821f3d9fee6eff136240f44651c19"
}


def snapshot_now():
    return {
        "suite_sha256": sha(read(SUITE)),
        "skill_sha256": sha(read(ENTRY)),
        "scope_standard_sha256": sha(read(SCOPE)),
        "candidate_instruction_sha256": sha(read(EVAL / "candidate-instruction.md")),
        "scope_governor_sha256": sha(read(EVAL / "scope-governor.md")),
    }


LENGTH_RUNS = {
    ("D12", "C_candidate", 1): 51955376783,
    ("D12", "C_candidate", 2): 51955945895,
    ("D12", "C_candidate", 3): 51956611999,
    ("D12", "B_v7.1.0", 1): 52792720281,
    ("D12", "B_v7.1.0", 2): 52792720281,
}


def validate(rows, pilot=False):
    return _validate(rows, pilot, False)


def validate_supplement():
    original = load_rows(OUT / "matched-16k.jsonl")
    extra = load_rows(OUT / "supplement-52951295593.jsonl")
    if len(validate(original)) != 238 or len(extra) != 5:
        raise ValueError("Unexpected sample counts")
    for row in extra:
        key = row["case_id"], row["arm"], row["sample_index"]
        if (key not in LENGTH_RUNS or row["original_failure_run"] != LENGTH_RUNS[key]
                or row["run"] != "52951295593" or row["supplemental_attempt"] not in (2, 3)):
            raise ValueError("Unexpected supplemental source")
    combined = original + extra
    if len(_validate(combined, False, True)) != 243:
        raise ValueError("Incomplete supplemental dataset")
    return combined


def _validate(rows, pilot, supplemental):
    cases = {c["id"]: c for c in json.loads(read(SUITE))["cases"]}
    if snapshot_now() != FROZEN or len(cases) != 27:
        raise ValueError("Frozen source changed")
    if json.loads(read(OUT / "model-lock.json"))["model"] != MODEL:
        raise ValueError("Model lock changed")
    keys, ids = set(), set()
    for r in rows:
        cid, arm, i = r["case_id"], r["arm"], r["sample_index"]
        key = cid, arm, i
        if cid not in cases or arm not in ARMS or type(i) is not int or i not in (1, 2, 3) or key in keys:
            raise ValueError(f"Unexpected or duplicate key {key}")
        case = cases[cid]
        messages = build_messages(case, arm, skill_context(arm))
        expected = sha(json.dumps(messages, ensure_ascii=False, sort_keys=True))
        rid = r["provider_response_id"]
        usage = r["usage"]
        cap = 4096 if pilot else BUDGET
        if (r["split"] != case["split"] or r["group"] != case["group"]
                or r["snapshot"] != FROZEN or r["prompt_sha256"] != expected
                or r["model"] != MODEL or r["temperature"] != 0.7 or r["max_tokens"] != cap
                or not isinstance(rid, str) or not rid.strip() or rid in ids
                or not isinstance(r["output"], str) or not r["output"].strip()
                or sha(r["output"]) != r["output_sha256"]
                or type(usage.get("cost")) not in (float, int) or usage["cost"] != 0
                or type(usage.get("completion_tokens")) is not int
                or not 0 < usage["completion_tokens"] <= cap):
            raise ValueError(f"Invalid evidence {key}")
        if not pilot and not supplemental and key in LENGTH_RUNS:
            raise ValueError("D12 recorded length stops cannot be replaced in the original run")
        if not pilot and (r.get("finish_reason") != "stop" or usage["completion_tokens"] >= cap):
            raise ValueError(f"Unconfirmed or truncated completion {key}")
        keys.add(key)
        ids.add(rid)
    return keys


def load_rows(path):
    return [json.loads(line) for line in read(path).split("\n") if line.strip()]


# A length stop is an observed failure, never a completed sample. Keep all
# three arms of this repetition out of generation pending protocol review.
# See RESEARCH-READINESS.md section 10. Never apply this filter to scoring.
HELD_BLOCKS = frozenset(("D12", i) for i in (1, 2, 3))


def select(cases, completed, limit, held=()):
    blocks = [(c, i) for c in cases for i in (1, 2, 3)]
    rng = random.Random(720243)
    rng.shuffle(blocks)
    blocks.sort(key=lambda pair: pair[0]["split"] != "development")
    selected = []
    for case, i in blocks:
        arms = list(ARMS)
        rng.shuffle(arms)
        # Consume the original shuffle even for held blocks to preserve order.
        if (case["id"], i) in held:
            continue
        missing = [(case, i, arm) for arm in arms if (case["id"], arm, i) not in completed]
        if len(selected) + len(missing) > limit:
            break
        selected.extend(missing)
    return selected


def push_message():
    # The workflow checks out the branch tip. A queued earlier push may see
    # newer files, so bind the one-off control phase to its own push event.
    if os.getenv("GITHUB_EVENT_NAME") != "push":
        return ""
    event = json.loads(read(Path(os.environ["GITHUB_EVENT_PATH"])))
    message = (event.get("head_commit") or {}).get("message", "")
    return message


def controls_requested():
    return push_message().startswith("[D12-controls] ")


def deferred_controls(cases, completed, limit):
    """Only first attempts deferred by the earlier whole-triplet hold."""
    if select(cases, completed, 243, HELD_BLOCKS):
        raise ValueError("Finish unaffected blocks before collecting deferred controls")
    if ("D12", "A_no_skill", 3) not in completed:
        raise ValueError("Missing original D12 control")
    controls = []
    for case, i, arm in select(cases, completed, 243):
        if case["id"] == "D12" and (case["id"], arm, i) not in LENGTH_RUNS:
            controls.append((case, i, arm))
    return controls[:limit]


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--limit", type=int, default=48, choices=range(3, 49, 3))
    args = p.parse_args()
    output = OUT / "matched-16k.jsonl"
    rows = load_rows(output) if output.exists() else []
    completed = validate(rows)
    if push_message().startswith(("[verify-243] ", "[supplement-243] ")):
        print(f"Original {len(completed)}/243, with separate supplement {len(validate_supplement())}/243")
        return 0
    if push_message().startswith("[RC76-pair] "):
        if args.limit < 6 or os.getenv("GITHUB_RUN_ATTEMPT", "1") != "1":
            return 2
        from rc76_pair import compare
        return compare()
    if push_message().startswith("[D12-layout] "):
        if args.limit < 3 or os.getenv("GITHUB_RUN_ATTEMPT", "1") != "1":
            return 2
        from tutorial_layout import probe
        return probe()
    cases = json.loads(read(SUITE))["cases"]
    if controls_requested():
        if os.getenv("GITHUB_RUN_ATTEMPT", "1") != "1":
            print("Review previous control attempts before a new push.", file=sys.stderr)
            return 2
        selected = deferred_controls(cases, completed, args.limit)
        print("D12 deferred controls only. All confirmed length stops remain excluded.", flush=True)
    else:
        selected = select(cases, completed, args.limit, HELD_BLOCKS)
        for cid, i in sorted(HELD_BLOCKS):
            print(f"HELD {cid} sample={i} (length stop, excluded from generation only)", flush=True)
    probe = push_message().startswith("[D12-controls] [tutorial-probe] ")
    if probe and (len(selected) != 1 or len(completed) != 237 or args.limit < 7):
        print("Unexpected checkpoint or insufficient batch limit for combined diagnostic", file=sys.stderr)
        return 2
    if not selected and len(completed) < 243:
        print("Incomplete experiment: resolve held blocks before review.", file=sys.stderr)
        return 2
    ids = {r["provider_response_id"] for r in rows}
    actual_model = MODEL
    snapshot = FROZEN
    print(f"completed={len(completed)}/243 planned={len(selected)}", flush=True)
    failed_blocks = set()
    for index, (case, sample, arm) in enumerate(selected, 1):
        block = case["id"], sample
        if block in failed_blocks:
            continue
        context = skill_context(arm)
        messages = build_messages(case, arm, context)
        prompt_blob = json.dumps(messages, ensure_ascii=False, sort_keys=True)
        last_error = None
        for attempt in range(2 + 1):
            try:
                result = request(actual_model, messages, 0.7, BUDGET)
                choice = parse_response(result, ids)
                usage = result.get("usage", {})
                row = {
                    "case_id": case["id"], "split": case["split"], "group": case["group"],
                    "arm": arm, "sample_index": sample, "model": result.get("model"), "provider": result.get("provider"),
                    "temperature": 0.7, "max_tokens": BUDGET,
                    "created_at_utc": datetime.now(timezone.utc).isoformat(),
                    "prompt_sha256": sha(prompt_blob), "output_sha256": sha(choice),
                    "snapshot": snapshot, "provider_response_id": result.get("id"),
                    "finish_reason": result["choices"][0].get("finish_reason"),
                    "usage": usage, "output": choice,
                }
                validate(rows + [row])
                with output.open("a", encoding="utf-8") as stream:
                    stream.write(json.dumps(row, ensure_ascii=False) + "\n")
                rows.append(row)
                ids.add(row["provider_response_id"])
                completed.add((case["id"], arm, sample))
                print(f"[{index}/{len(selected)}] {case['id']} {arm} sample={sample} OK", flush=True)
                last_error = None
                break
            except LengthStop as exc:
                failed_blocks.add(block)
                print(f"HELD {case['id']} {arm} sample={sample}: {exc}", file=sys.stderr)
                last_error = None
                break
            except (Rejected, json.JSONDecodeError, UnicodeDecodeError) as exc:
                reason = str(exc) if isinstance(exc, Rejected) else "invalid JSON or encoding"
                print(f"Rejected {case['id']} {arm} sample={sample}: {reason}", file=sys.stderr)
                return 2
            except (ValueError, KeyError, TypeError, IndexError) as exc:
                print(f"Rejected response ({type(exc).__name__}) for {case['id']} {arm}", file=sys.stderr)
                return 2
            except OSError as exc:
                # A local append may already have succeeded. Never regenerate on disk errors.
                print(f"I/O failure ({type(exc).__name__}), inspect checkpoint", file=sys.stderr)
                return 2
            except RuntimeError as exc:
                last_error = str(exc)
                print(f"ERROR {case['id']} {arm} sample={sample}: {last_error}", file=sys.stderr)
                if "HTTP 4" in last_error or "not configured" in last_error:
                    return 2
                if attempt < 2:
                    time.sleep(15 * 2 ** attempt)
        if last_error:
            print("Stopping to preserve a clean resumable run.", file=sys.stderr)
            return 1
        time.sleep(1.25)
    print(f"progress={len(completed)}/243 remaining={243-len(completed)}")
    if probe:
        from tutorial_probe import experiment
        experiment(OUT / "tutorial-diagnostic-v2.jsonl")
    if failed_blocks:
        print(f"Review length stops before next batch: {sorted(failed_blocks)}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
