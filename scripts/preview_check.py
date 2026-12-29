"""Check recorded first-play evidence. Does not judge art, audio or release readiness."""
import argparse
import hashlib
import re
import json
from pathlib import Path
if __package__:
    from .handoff_check import labels, local, name, read, need
else:
    from handoff_check import labels, local, name, read, need

REVIEWS = ("first_frame", "motion", "interface", "music", "mix", "agency", "retry", "performance", "rights")
CAPTURES = ("opening", "action", "playthrough", "game_audio")
METHODS = {
    "motion": (("watch", "play"), ("playthrough",)),
    "interface": (("inspect", "play"), ("action", "playthrough")),
    "music": (("listen",), ("game_audio", "playthrough")),
    "mix": (("listen",), ("game_audio", "playthrough")),
    "agency": (("play",), ("playthrough",)),
}


def reused(root, data, silent):
    if not name(data.get("reuse")):
        return False
    path = local(root, data["reuse"])
    if not path.is_file():
        return False
    doc = read(path)
    if type(doc) is not dict or doc.get("build") != data.get("build"):
        return False
    if doc.get("planned_rebuilds") != [] or doc.get("rights_cleared") is not True:
        return False
    if not all(name(doc.get(k)) for k in ("clean_import", "scene", "second_context")):
        return False
    if doc["scene"] == doc["second_context"]:
        return False
    families = ["art", "motion", "interface"] + ([] if silent else ["music", "sound"])
    for k in ("preview", "production", "probe"):
        if type(doc.get(k)) is not dict:
            return False
    for family in families:
        row = doc["preview"].get(family)
        if type(row) is not dict or not name(row.get("id")):
            return False
        if not name(row.get("sha256")) or not re.fullmatch("[a-f0-9]{64}", row["sha256"]):
            return False
        if any(doc[k].get(family) != row for k in ("production", "probe")):
            return False
    return True


def stage_gaps(root, data):
    if not name(data.get("stage1")):
        return ["stage1"]
    inventory = read(local(root, data["stage1"]))
    if (type(inventory) is not dict or not name(inventory.get("revision"))
            or not inventory.get("items") or not labels(inventory["items"])):
        return ["stage1"]
    coverage = data.get("coverage")
    if type(coverage) is not dict:
        return ["coverage"]
    gaps = []
    for key in inventory["items"]:
        row = coverage.get(key)
        if (type(row) is not dict or row.get("revision") != inventory["revision"]
                or row.get("build") != data.get("build") or row.get("pass") is not True
                or not name(row.get("observed")) or not name(row.get("playthrough_location"))):
            gaps.append("stage1:" + key)
    for key in sorted(coverage.keys() - set(inventory["items"])):
        gaps.append("outside_stage1:" + key)
    return gaps


def check(path):
    data = read(path)
    need(type(data) is dict, "object required")
    gaps = stage_gaps(path.resolve().parent, data)
    repairs = data.get("repairs")
    if type(repairs) is not list:
        gaps.append("repairs")
    else:
        for i, repair in enumerate(repairs):
            fields = ("action", "expected", "divergence", "cause", "before", "change", "after", "neighbor")
            if (type(repair) is not dict or any(not name(repair.get(k)) for k in fields)
                    or repair["before"] == repair["after"] or repair["neighbor"] == repair["action"]
                    or repair.get("build") != data.get("build") or repair.get("retested") is not True
                    or repair.get("evidence") not in ("action", "playthrough", "game_audio")
                    or (data.get("sound") == "authored_silence" and repair["evidence"] == "game_audio")):
                gaps.append(f"repairs[{i}]")
    alternate = data.get("alternate_route")
    if not name(alternate) or alternate.strip() == str(data.get("route")).strip():
        gaps.append("alternate_route")
    for key in ("build", "target", "route", "intent"):
        if not name(data.get(key)):
            gaps.append(key)
    if data.get("audience") != "first_player":
        gaps.append("internal or unspecified audience")
    for key in ("placeholders", "open_defects"):
        if data.get(key) != []:
            gaps.append(key)
    silent = data.get("sound") == "authored_silence"
    sequence = data.get("sequence")
    fields = ("idle", "action", "response", "recovery", "cancel", "retry")
    if (type(sequence) is not dict or sequence.get("build") != data.get("build")
            or sequence.get("evidence") != "playthrough"
            or not all(name(sequence.get(k)) for k in fields)
            or len({sequence[k].casefold() for k in fields}) != len(fields)):
        gaps.append("sequence")
    elif not silent and (type(sequence.get("sound_trials")) is not int or sequence["sound_trials"] < 3
                         or not name(sequence.get("repeated_sound"))
                         or sequence.get("audio_evidence") not in ("game_audio", "playthrough")):
        gaps.append("sequence_audio")
    if silent:
        if not name(data.get("silence_basis")):
            gaps.append("intentional silence needs design basis")
    elif data.get("sound") != "integrated":
        gaps.append("sound")
    if not reused(path.resolve().parent, data, silent):
        gaps.append("production_reuse")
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
                elif k in METHODS and not (silent and k in ("music", "mix")):
                    methods, captures = METHODS[k]
                    if row.get("method") not in methods or row.get("evidence") not in captures:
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
