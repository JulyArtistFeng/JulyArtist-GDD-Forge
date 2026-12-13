"""Earliest calendar bound only, never a release authorization."""
import datetime as dt
import json
from pathlib import Path
import sys


def evaluate(rows):
    if type(rows) is not list or not rows:
        raise ValueError("missing constraints")
    dates, missing = {}, []
    for row in rows:
        if type(row) is not dict or set(row) != {"id", "start", "days", "source"}:
            raise ValueError("constraint fields")
        key, start, days = row["id"], row["start"], row["days"]
        if not all(type(s) is str and s.strip() == s and s for s in (key, row["source"])):
            raise ValueError("identify constraint and source")
        if key in dates or key in missing or type(days) is not int or days < 0:
            raise ValueError(key)
        if start is None:
            missing.append(key)
            continue
        if type(start) is not str or dt.date.fromisoformat(start).isoformat() != start:
            raise ValueError(key)
        dates[key] = (dt.date.fromisoformat(start) + dt.timedelta(days=days)).isoformat()
    return dict(bound=None if missing else max(dates.values()), dates=dates, missing=missing)


if __name__ == "__main__":
    try:
        result = evaluate(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")))
    except (ValueError, OverflowError, OSError, IndexError) as exc:
        print("INVALID", exc)
        sys.exit(2)
    print(json.dumps(result))
    sys.exit(int(bool(result["missing"])))
