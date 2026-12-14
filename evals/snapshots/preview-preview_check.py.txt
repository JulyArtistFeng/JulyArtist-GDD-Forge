"""Check recorded first-play evidence. Does not judge art, audio or release readiness."""
import argparse
import hashlib
import json
from pathlib import Path
if __package__:
    from .handoff_check import local, name, read, need
else:
    from handoff_check import local, name, read, need

REVIEWS = ("first_frame", "motion", "interface", "music", "mix", "agency", "retry", "performance", "rights")
CAPTURES = ("opening", "action", "playthrough", "game_audio")


def check(path):
    data = read(path)
    need(type(data) is dict, "object required")
    gaps = []
    for key in ("build", "target", "route", "intent"):
        if not name(data.get(key)):
            gaps.append(key)
    if data.get("audience") != "first_player":
        gaps.append("internal or unspecified audience")
    for key in ("placeholders", "open_defects"):
        if data.get(key) != []:
            gaps.append(key)
    silent = data.get("sound") == "authored_silence"
    if silent:
        if not name(data.get("silence_basis")):
            gaps.append("intentional silence needs design basis")
    elif data.get("sound") != "integrated":
        gaps.append("sound")
    for section, keys in (("reviews", REVIEWS), ("captures", CAPTURES)):
        entries = data.get(section, {})
        need(type(entries) is dict, section)
        seen = set()
        for k in keys:
            if silent and k == "game_audio":
                continue
            row = entries.get(k)
            if type(row) is not dict or row.get("build") != data.get("build"):
                gaps.append(k)
                continue
            if section == "reviews":
                if row.get("pass") is not True or not name(row.get("observed")):
                    gaps.append(k)
                continue
            file = local(path.resolve().parent, row.get("path"))
            if not file.is_file() or not file.stat().st_size:
                gaps.append(k)
                continue
            h = hashlib.sha256()
            with file.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1048576), b""):
                    h.update(chunk)
            if h.hexdigest() in seen or h.hexdigest() != row.get("sha256"):
                gaps.append(k)
            seen.add(h.hexdigest())
    return {"result": "BLOCK" if gaps else "RECORD_COMPLETE", "gaps": gaps}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    try:
        result = check(parser.parse_args().record)
    except (ValueError, OSError, RuntimeError) as exc:
        print("INVALID", exc)
        raise SystemExit(2)
    print(json.dumps(result))
    raise SystemExit(int(bool(result["gaps"])))
