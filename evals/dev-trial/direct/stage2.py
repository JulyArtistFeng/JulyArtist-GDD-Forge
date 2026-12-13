"""归灯 — a six-turn lantern game with one rest per game."""


def new():
    return {"tick": 0, "oil": 3, "lit": 0, "status": "play", "rested": False}


def load(s):
    """Copy a decoded save, filling in the flag missing from older saves."""
    result = s.copy()
    result.setdefault("rested", False)
    return result


def step(s, action):
    """Return a fresh state, even for an ignored action."""
    result = load(s)
    if result["status"] != "play":
        return result

    if action == "light" and result["oil"] >= 2:
        result["oil"] -= 2
        result["lit"] += 1
    elif action == "gather" and result["oil"] < 4:
        result["oil"] += 1
    elif action == "rest" and not result["rested"] and result["oil"] < 4:
        result["oil"] = min(4, result["oil"] + 2)
        result["rested"] = True
    else:
        return result

    result["tick"] += 1
    if result["lit"] >= 3:
        result["status"] = "win"
    elif result["tick"] >= 6:
        result["status"] = "lose"
    return result
