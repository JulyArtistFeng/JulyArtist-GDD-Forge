"""Verify a saved GitHub D12 probe summary without sending new requests."""
import html
import json
import re
import sys
from pathlib import Path
from tutorial_probe import messages, replay
import run_openrouter as run


def audit(rows):
    run.validate([])
    order = [(1, False), (1, True), (2, True), (2, False), (3, False), (3, True)]
    if len(rows) != len(order):
        raise ValueError("Expected all six diagnostic outcomes")
    seen = set()
    summary = []
    for row, (rep, routed) in zip(rows, order):
        rid = row.get("response_id")
        expected = run.sha(json.dumps(messages(routed), ensure_ascii=False, sort_keys=True))
        if (not isinstance(rid, str) or not rid.strip() or rid in seen
                or type(row.get("repetition")) is not int or row["repetition"] != rep
                or row.get("routed") is not routed or row.get("prompt_sha256") != expected
                or row.get("model") != run.MODEL or row.get("temperature") != 0.7
                or row.get("budget") != run.BUDGET or type(row.get("tokens")) is not int):
            raise ValueError(f"Invalid metadata for repetition {rep}, routed={routed}")
        seen.add(rid)
        if row.get("finish") == "length":
            if row["tokens"] != run.BUDGET or "output" in row:
                raise ValueError("Invalid length stop")
            outcome = "unavailable"
        elif row.get("finish") == "stop" and 0 < row["tokens"] < run.BUDGET:
            text = row.get("output")
            if not isinstance(text, str) or not text.strip():
                raise ValueError("Cannot verify a log without the response text")
            outcome = replay(text)
        else:
            raise ValueError("Invalid completion")
        if row.get("replay") != outcome:
            raise ValueError("Saved replay disagrees with fresh replay")
        summary.append((rep, routed, row["finish"], row["tokens"], outcome))
    return summary


if __name__ == "__main__":
    data = Path(sys.argv[1]).read_text(encoding="utf-8")
    blocks = re.findall(r"<pre>(.*?)</pre>", data, re.S)
    rows = ([json.loads(html.unescape(s)) for s in blocks] if blocks else
            [json.loads(s) for s in data.splitlines() if s.strip()])
    for result in audit(rows):
        print(*result)
