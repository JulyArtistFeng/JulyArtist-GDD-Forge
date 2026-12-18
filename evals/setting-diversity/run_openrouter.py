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
        "## SKILL.md\n" + read(ROOT / "SKILL.md"),
        "## Canonical scope standard\n" + read(ROOT / "references" / "57-scope-and-ai-deliverability-management.md"),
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


def request(model: str, messages: list[dict], temperature: float, max_tokens: int) -> dict:
    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        raise RuntimeError("OPENROUTER_API_KEY is not configured")
    payload = json.dumps({
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": False,
    }).encode("utf-8")
    req = urllib.request.Request(URL, data=payload, headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge",
        "X-Title": "JulyArtist-GDD-Forge v7.2.0 Evaluation",
    }, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=240) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:2000]
        raise RuntimeError(f"OpenRouter HTTP {exc.code}: {detail}") from exc


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="openrouter/free", help="Free router; pins the first concrete model for the full run")
    p.add_argument("--limit", type=int, default=50, help="Maximum new successful outputs in this run")
    p.add_argument("--temperature", type=float, default=0.7)
    p.add_argument("--max-tokens", type=int, default=4096)
    p.add_argument("--seed", type=int, default=720243)
    p.add_argument("--retry", type=int, default=8)
    args = p.parse_args()
    if args.limit < 3 or args.limit > 48 or args.limit % 3:
        p.error("--limit must be a multiple of 3 between 3 and 48 to preserve paired A/B/C blocks")
    if not os.environ.get("OPENROUTER_API_KEY"):
        p.error("Set OPENROUTER_API_KEY as an environment secret")

    suite = json.loads(read(SUITE))
    cases = suite["cases"]
    tasks = [(case, sample, arm) for case in cases for sample in range(1, 4) for arm in ARMS]
    rng = random.Random(args.seed)
    rng.shuffle(tasks)
    triplets = {}
    for case, sample, arm in tasks:
        triplets.setdefault((case["id"], sample), {})[arm] = (case, sample, arm)
    block_order = list(triplets.keys())
    rng.shuffle(block_order)
    tasks = [triplets[key][arm] for key in block_order for arm in ARMS]

    OUT.mkdir(parents=True, exist_ok=True)
    output = OUT / "samples.jsonl"
    lock_path = OUT / "model-lock.json"
    completed = set()
    if output.exists():
        for line in output.read_text(encoding="utf-8").splitlines():
            if line.strip():
                row = json.loads(line)
                completed.add((row["case_id"], row["arm"], row["sample_index"]))
    todo = [t for t in tasks if (t[0]["id"], t[1], t[2]) not in completed]
    selected = todo[:args.limit]
    if lock_path.exists():
        model_lock = json.loads(read(lock_path))
        actual_model = model_lock["model"]
    elif args.model == "openrouter/free":
        probe = request("openrouter/free", [{"role": "user", "content": "Reply with exactly: READY"}], 0, 8)
        actual_model = probe.get("model")
        if not actual_model or actual_model == "openrouter/free":
            raise RuntimeError("Free router did not return a concrete model ID; refusing to start")
        model_lock = {"model": actual_model, "selected_by": "openrouter/free", "probe_response_id": probe.get("id"), "selected_at_utc": datetime.now(timezone.utc).isoformat(), "probe_usage": probe.get("usage", {})}
        lock_path.write_text(json.dumps(model_lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        actual_model = args.model
        model_lock = {"model": actual_model, "selection_method": "explicit_model_id"}
        lock_path.write_text(json.dumps(model_lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if output.exists():
        for row_line in output.read_text(encoding="utf-8").splitlines():
            if row_line.strip() and json.loads(row_line).get("model") != actual_model:
                raise RuntimeError("Existing samples use a different model; refusing to mix model conditions")
    print(f"model={actual_model} completed={len(completed)}/243 this_run={len(selected)}", flush=True)
    snapshot = {
        "suite_sha256": sha(read(SUITE)),
        "skill_sha256": sha(read(ROOT / "SKILL.md")),
        "scope_standard_sha256": sha(read(ROOT / "references" / "57-scope-and-ai-deliverability-management.md")),
        "candidate_instruction_sha256": sha(read(EVAL / "candidate-instruction.md")),
        "scope_governor_sha256": sha(read(EVAL / "scope-governor.md")),
    }
    for index, (case, sample, arm) in enumerate(selected, 1):
        context = skill_context(arm)
        messages = build_messages(case, arm, context)
        prompt_blob = json.dumps(messages, ensure_ascii=False, sort_keys=True)
        last_error = None
        for attempt in range(args.retry + 1):
            try:
                result = request(actual_model, messages, args.temperature, args.max_tokens)
                choice = result["choices"][0]["message"]["content"]
                if not isinstance(choice, str) or not choice.strip():
                    raise RuntimeError("Provider returned empty/non-text content")
                usage = result.get("usage", {})
                row = {
                    "case_id": case["id"], "split": case["split"], "group": case["group"],
                    "arm": arm, "sample_index": sample, "model": result.get("model", actual_model), "provider": result.get("provider"),
                    "temperature": args.temperature, "max_tokens": args.max_tokens,
                    "created_at_utc": datetime.now(timezone.utc).isoformat(),
                    "prompt_sha256": sha(prompt_blob), "output_sha256": sha(choice),
                    "snapshot": snapshot, "provider_response_id": result.get("id"),
                    "usage": usage, "output": choice,
                }
                with output.open("a", encoding="utf-8") as stream:
                    stream.write(json.dumps(row, ensure_ascii=False) + "\n")
                completed.add((case["id"], arm, sample))
                print(f"[{index}/{len(selected)}] {case['id']} {arm} sample={sample} OK", flush=True)
                last_error = None
                break
            except Exception as exc:
                last_error = str(exc)
                print(f"ERROR {case['id']} {arm} sample={sample}: {last_error}", file=sys.stderr)
                if "HTTP 401" in last_error or "HTTP 402" in last_error or "HTTP 403" in last_error:
                    return 2
                if attempt < args.retry:
                    import re
                    match = re.search(r'"retry_after_seconds"\s*:\s*(\d+)', last_error)
                    hinted = int(match.group(1)) if match else 0
                    delay = max(hinted, min(120, 15 * (2 ** attempt)))
                    print(f"Retrying after {delay}s (attempt {attempt + 2}/{args.retry + 1})", file=sys.stderr, flush=True)
                    time.sleep(delay)
        if last_error:
            print("Stopping to preserve a clean resumable run.", file=sys.stderr)
            return 1
        time.sleep(1.25)
    print(f"progress={len(completed)}/243 remaining={243-len(completed)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
