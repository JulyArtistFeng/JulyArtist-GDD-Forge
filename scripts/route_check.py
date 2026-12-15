"""Audit a single plain-text replay log. No execution of game code."""
import argparse
import json
import re
from pathlib import Path

ERROR = re.compile(
    r"\b(?:(?:SCRIPT|RUNTIME|FATAL)\s+)?(?:ERROR|FATAL|FAIL|FAILED|EXCEPTION)\b"
    r"|Traceback \(most recent call last\)|\b\w+(?:Error|Exception):"
    r"|\bleaked at exit\b|\bassertion failed\b", re.I
)


def audit(lines, start, steps, finish, exit_code=None):
    labels = [start, *steps, finish]
    if (not steps or any(not label or label != label.strip() or len(label.splitlines()) != 1
                         for label in labels) or len(set(labels)) != len(labels)):
        raise ValueError("provide distinct, nonempty single-line markers and at least one step")
    issues = []
    if exit_code not in (None, 0):
        issues.append("process exit " + str(exit_code))
    index = 0
    for number, raw in enumerate(lines, 1):
        line = raw.strip()
        if ERROR.search(line):
            issues.append("engine failure at line " + str(number))
        hits = [i for i, token in enumerate(labels) if line == token or line.startswith(token + " ")]
        if not hits:
            continue
        if len(hits) > 1:
            issues.append("ambiguous marker at line " + str(number))
            continue
        i = hits[0]
        if i == index:
            index += 1
        elif i > index or i in (0, len(labels) - 1) or index == len(labels):
            issues.append("unexpected marker at line " + str(number))
    if index < len(labels):
        issues.append("missing " + labels[index])
    return {"result": "BLOCK" if issues else "LOG_COMPLETE", "issues": issues,
            "exit_code": exit_code, "matched": index}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("log", type=Path)
    p.add_argument("--start", required=True)
    p.add_argument("--step", action="append", required=True)
    p.add_argument("--finish", required=True)
    p.add_argument("--exit-code", type=int)
    args = p.parse_args()
    try:
        with args.log.open(encoding="utf-8-sig") as stream:
            report = audit(stream, args.start, args.step, args.finish, args.exit_code)
    except (ValueError, OSError) as exc:
        p.error(str(exc))
    print(json.dumps(report, ensure_ascii=False))
    return int(bool(report["issues"]))


if __name__ == "__main__":
    raise SystemExit(main())
