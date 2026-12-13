"""归灯：在六个有效回合内点亮三盏灯。"""


def new() -> dict:
    return {"tick": 0, "oil": 3, "lit": 0, "status": "play"}


def step(s: dict, action: str) -> dict:
    """返回独立的下一状态。无效操作保留原状态的全部数值。"""
    result = s.copy()
    if s["status"] != "play":
        return result

    if action == "light" and s["oil"] >= 2:
        result["oil"] -= 2
        result["lit"] += 1
    elif action == "gather" and s["oil"] < 4:
        result["oil"] += 1
    else:
        return result

    result["tick"] += 1
    if result["lit"] >= 3:
        result["status"] = "win"
    elif result["tick"] >= 6:
        result["status"] = "lose"
    return result
