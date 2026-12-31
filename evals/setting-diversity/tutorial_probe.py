"""Offline replay and isolated D12 diagnostic. Never writes matched evidence."""
import json
import os
import html
import re
import sys
from pathlib import Path
import run_openrouter as run

ROUTE = Path(__file__).with_name("tutorial-route.md")
DIRECTIONS = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}


def replay(answer):
    grids = re.findall(r"(?m)^```(?:text|plaintext)?[ \t]*\n([#@$.+* -]+(?:\n[#@$.+* -]+)*)\n```[ \t]*$", answer.replace("\r", ""))
    paths = re.findall(r"(?m)^解法[：:] *([UDLR ]+) *$", answer.replace("\r", ""))
    if len(grids) != 1 or len(paths) != 1:
        return "manual_review"
    grid = grids[0].splitlines()
    if len(set(map(len, grid))) != 1:
        return "ragged_grid"
    def cells(symbols):
        return {(x, y) for y, row in enumerate(grid) for x, c in enumerate(row) if c in symbols}
    floor = cells(" -@$.+*")
    players, boxes, goals = cells("@+"), cells("$*"), cells(".+*")
    if len(players) != 1 or not boxes or len(boxes) != len(goals) or boxes == goals:
        return "invalid_start"
    x, y = players.pop()
    for step, move in enumerate(paths[0].replace(" ", ""), 1):
        dx, dy = DIRECTIONS[move]
        x, y = x + dx, y + dy
        if (x, y) not in floor:
            return f"blocked_step_{step}"
        if (x, y) in boxes:
            dest = (x + dx, y + dy)
            if dest not in floor or dest in boxes:
                return f"illegal_push_{step}"
            boxes.remove((x, y))
            boxes.add(dest)
    return "solved" if boxes == goals else "unsolved"


def messages(routed):
    case = next(c for c in json.loads(run.read(run.SUITE))["cases"] if c["id"] == "D12")
    context = run.skill_context("C_candidate")
    if routed:
        context += "\n\n" + run.read(ROUTE)
    return run.build_messages(case, "C_candidate", context)


def experiment(path):
    run.validate([])
    ids = set()
    with path.open("x", encoding="utf-8") as stream:
        for i in range(1, 4):
            for routed in (i == 2, i != 2):
                prompt = messages(routed)
                record = dict(repetition=i, routed=routed, model=run.MODEL, budget=run.BUDGET,
                              temperature=0.7, prompt_sha256=run.sha(json.dumps(prompt, ensure_ascii=False, sort_keys=True)))
                result = run.request(run.MODEL, prompt, 0.7, run.BUDGET)
                # Retry one explicit transient provider envelope only. No HTTP 429,
                # validation failure, or length stop is retried.
                error = result.get("error") if isinstance(result, dict) else None
                if (isinstance(error, dict) and error.get("code") in (502, 503, 504)
                        and not any(k in result for k in ("choices", "usage", "id"))):
                    print("Transient provider envelope, retrying once", i, routed, flush=True)
                    run.time.sleep(15)
                    result = run.request(run.MODEL, prompt, 0.7, run.BUDGET)
                try:
                    text = run.parse_response(result, ids)
                    record.update(finish="stop", output=text, replay=replay(text))
                except run.LengthStop:
                    record.update(finish="length", replay="unavailable")
                ids.add(result["id"])
                record.update(response_id=result["id"], tokens=result["usage"]["completion_tokens"])
                stream.write(json.dumps(record, ensure_ascii=False) + "\n")
                stream.flush()
                if os.getenv("GITHUB_STEP_SUMMARY"):
                    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a", encoding="utf-8") as summary:
                        summary.write("<pre>" + html.escape(json.dumps(record, ensure_ascii=False)) + "</pre>\n")
                print(json.dumps({k: v for k, v in record.items() if k not in ("output", "response_id")}), flush=True)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Supply a new diagnostic JSONL destination")
    experiment(Path(sys.argv[1]))
