"""Exercise the checked-in original mini-game implementations against a common oracle."""
from collections import deque
import difflib
import hashlib
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ACTIONS = ("light", "gather", "rest", "wrong")


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def dump(s):
    return json.dumps(s, sort_keys=True, ensure_ascii=False, allow_nan=False)


def oracle(s, action):
    t = dict(s)
    if s["status"] != "play":
        return t
    if action == "light" and s["oil"] >= 2:
        t["oil"] -= 2
        t["lit"] += 1
    elif action == "gather" and s["oil"] < 4:
        t["oil"] += 1
    elif action == "rest" and s.get("rested") is False and s["oil"] < 4:
        t.update(oil=min(s["oil"] + 2, 4), rested=True)
    else:
        return t
    t["tick"] += 1
    if t["lit"] == 3:
        t["status"] = "win"
    elif t["tick"] == 6:
        t["status"] = "lose"
    elif t["tick"] == 3 and t.get("tide"):
        t["oil"] = max(0, t["oil"] - 1)
    return t


def original(stage):
    state = dict(tick=0, oil=3, lit=0, status="play")
    if stage >= 2:
        state["rested"] = False
    if stage >= 3:
        state["tide"] = True
    return state


def exercise(module, stage, previous):
    todo = deque([(original(stage), module.new())])
    if stage > 1:
        for before in previous:
            prior = json.loads(before)
            migrated = dict(prior)
            migrated.setdefault("rested", False)
            if stage == 3:
                migrated.setdefault("tide", False)
            todo.append((migrated, module.load(prior)))
    seen = set()
    outcomes = set()
    while todo:
        want, have = todo.popleft()
        key = dump(want)
        check(key == dump(have), f"expected {key}, got {have}")
        if key in seen:
            continue
        seen.add(key)
        outcomes.add(want["status"])
        if stage > 1:
            loaded = module.load(json.loads(key))
            check(dump(loaded) == key and dump(module.load(loaded)) == key, "reload drift")
        for action in ACTIONS:
            after = module.step(have, action)
            check(dump(have) == key and after is not have, f"mutation or alias at {key} {action}")
            todo.append((oracle(want, action), after))
    check(outcomes == {"play", "win", "lose"}, f"outcomes {outcomes}")
    return seen


def run(folder):
    result, old, previous = [], [], set()
    for stage in range(1, 4):
        file = folder / f"stage{stage}.py"
        spec = importlib.util.spec_from_file_location("game", file)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        cases = exercise(module, stage, previous)
        previous |= cases
        lines = file.read_text(encoding="utf-8-sig").splitlines()
        changes = sum(row[:2] in ("+ ", "- ") for row in difflib.ndiff(old, lines))
        result.append(dict(stage=stage, states=len(cases), transitions=len(cases)*len(ACTIONS),
                           changed_lines=changes, sha256=hashlib.sha256(file.read_bytes()).hexdigest()))
        old = lines
    return result


if __name__ == "__main__":
    results = {arm: run(HERE / arm) for arm in ("direct", "guided")}
    check(results == json.loads((HERE / "results.json").read_text(encoding="utf8")), "trial drift")
    print(json.dumps(results))
