"""归灯 — a six-turn lantern game with one rest and a third-turn tide."""


def new():
    return {
        "tick": 0,
        "oil": 3,
        "lit": 0,
        "status": "play",
        "rested": False,
        "tide": True,
    }


def load(s):
    """Keep the rules in effect when the saved game began."""
    result = s.copy()
    result.setdefault("rested", False)
    result.setdefault("tide", False)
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
    elif result["tide"] and result["tick"] == 3:
        result["oil"] = max(0, result["oil"] - 1)
    return result
