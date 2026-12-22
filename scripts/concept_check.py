"""Read-only concept preflight and comparison of declared observations. Python 3.10+.

This does not parse a prose GDD or recognise pixels. Keep source extraction and
image inspection independent. Never use a preflight as visual evidence.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path

if __package__:
    from . import visual_targets as vt
else:
    import visual_targets as vt


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def rows(data, key):
    return vt.unique(vt.sequence(data, key), key)


def values(value, key):
    """Require a concrete, finite observation. An empty list can assert absence."""
    if isinstance(value, list):
        for item in value:
            values(item, key)
    elif isinstance(value, dict):
        vt.insist(value and all(name.strip() for name in value), key + " empty object or key")
        for item in value.values():
            values(item, key)
    elif isinstance(value, str):
        vt.insist(value.strip(), key + " blank value")
    else:
        vt.insist(type(value) in (bool, int) or
                  type(value) is float and math.isfinite(value), key + " unresolved value")


def exact(value):
    # Keep false, 0 and "0" distinct, even when nested in a cast list.
    return json.dumps(value, sort_keys=True, allow_nan=False, ensure_ascii=False)


def authorities(root, data):
    if "authorities" not in data:
        return {}
    records = {}
    for key, entry in rows(data, "authorities").items():
        vt.words(entry, "file sha256")
        name = Path(entry["file"])
        path = (root / name).resolve()
        vt.insist(not name.anchor and path.is_relative_to(root.resolve()) and
                  path.suffix.lower() == ".json" and path.is_file(), key + " invalid source path")
        vt.insist(path.stat().st_size <= 64 * 1024 * 1024 and digest(path) == entry["sha256"],
                  key + " design file changed or oversized")
        records[key] = vt.load(path)
    return records


def check_read(fact, records, key):
    read = fact["read"]
    vt.words(read, "authority")
    name = read["authority"]
    vt.insist(name in records, key + " unknown authority")
    item = records[name]
    for field in vt.sequence(read, "path"):
        if isinstance(item, dict) and isinstance(field, str) and field in item:
            item = item[field]
        elif isinstance(item, list) and type(field) is int and 0 <= field < len(item):
            item = item[field]
        else:
            raise ValueError(key + " missing design value")
    vt.insist(exact(item) == exact(fact["value"]), key + " conflicts with design data")
    return name


def resolve(path):
    data = vt.load(path)
    vt.insist(data.get("format") == "concept-source/1", "unsupported design extract")
    vt.words(data, "revision")
    scenes = rows(data, "scenes")
    records = authorities(path.parent, data)
    read_files = set()
    vt.insist(set(scenes) == vt.identities(data, "required"), "missing or extra design states")
    refs = vt.unique(data["references"], "reference") if isinstance(data.get("references"), list) else None
    vt.insist(refs is not None, "declare references, use [] for none")
    for ref in refs.values():
        vt.words(ref, "take exclude")
        vt.insist(ref["take"].strip() != ref["exclude"].strip(), "contradictory reference role")
    used = set()
    for sid, scene in scenes.items():
        vt.words(scene, "route next near_miss")
        canvas = scene.get("canvas")
        vt.insist(isinstance(canvas, list) and len(canvas) == 2 and
                  all(type(v) is int and 0 < v <= 65535 for v in canvas), sid + " canvas")
        ids = vt.identities(scene, "references") if scene.get("references") != [] else set()
        vt.insist(ids <= refs.keys(), sid + " unknown reference")
        used.update(ids)
        for fid, fact in rows(scene, "facts").items():
            vt.words(fact, "source")
            values(fact.get("value"), sid + "/" + fid)
            if "read" in fact:
                read_files.add(check_read(fact, records, sid + "/" + fid))
    vt.insist(read_files == set(records), "unused authority")
    vt.insist(used == set(refs), "reference without an assigned scene")
    return data["revision"], scenes, refs


def audit(source, observations=None, targets=None, brief=None):
    source = Path(source)
    revision, scenes, refs = resolve(source)
    stamp = digest(source)
    vt.insist(not targets or observations, "--targets requires --observations")
    if brief is not None:
        vt.insist(not observations and brief in scenes, "choose one existing brief without observations")
        state = scenes[brief]
        return {"stage": "brief only", "revision": revision, "source_sha256": stamp,
                "scene": state, "visual_roles": [refs[k] for k in state["references"]]}
    if not observations:
        return {"stage": "preflight only", "source_sha256": stamp, "states": len(scenes)}
    observations = Path(observations)
    report = vt.load(observations)
    vt.insist(report.get("format") == "concept-observations/1", "unsupported observations")
    vt.insist(report.get("source_sha256") == stamp, "design changed, review affected states")
    shots = rows(report, "scenes")
    vt.insist(set(shots) == set(scenes), "missing or extra observations")
    selected = {}
    if targets:
        targets = Path(targets)
        vt.audit(targets)
        packet = vt.load(targets)
        vt.insist(packet["revision"] == revision, "target revision differs")
        selected = rows(packet, "screens")
        vt.insist(set(selected) == set(scenes), "target states differ")
    seen = set()
    for key, state in scenes.items():
        shot = shots[key]
        vt.words(shot, "finding")
        width, height = vt.picture(shot, observations.parent)
        vt.insist(shot["sha256"] not in seen, key + " reused image")
        seen.add(shot["sha256"])
        w, h = state["canvas"]
        vt.insist(abs(width*h/(height*w)-1) <= .01, key + " unexpected aspect")
        actual = shot.get("observed")
        facts = rows(state, "facts")
        vt.insist(isinstance(actual, dict) and set(actual) == set(facts),
                  key + " missing or unexpected facts")
        for fid, fact in facts.items():
            values(actual[fid], key + "/" + fid)
            vt.insist(exact(actual[fid]) == exact(fact["value"]),
                      f"{key}/{fid} differs from {fact['source']}")
        vt.insist(shot.get("visual_verdict") == "matched", key + " unresolved visual review")
        if selected:
            target = selected[key]
            vt.insist("crop" not in target and target["canvas"] == state["canvas"] and
                      target["sha256"] == shot["sha256"], key + " selected target differs")
    return {"stage": "reported observations match", "states": len(scenes),
            "targets_bound": bool(selected), "source_sha256": stamp}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--brief")
    parser.add_argument("--observations", type=Path)
    parser.add_argument("--targets", type=Path)
    try:
        output = audit(**vars(parser.parse_args()))
    except (ValueError, TypeError, OSError, RecursionError) as error:
        parser.error(str(error))
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
