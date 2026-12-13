"""归灯：在六个有效回合内点亮三盏灯，新局第三回合结束时迎来潮汐。"""

import json


def new() -> dict:
    return {
        "tick": 0,
        "oil": 3,
        "lit": 0,
        "status": "play",
        "rested": False,
        "tide": True,
    }


def load(s: dict | str) -> dict:
    """恢复字典或 JSON 文本。旧存档沿用无潮汐规则，读档不结算回合。"""
    result = json.loads(s) if isinstance(s, str) else s.copy()
    result.setdefault("rested", False)
    result.setdefault("tide", False)
    return result


def step(s: dict, action: str) -> dict:
    """返回独立的下一状态，无效操作不占用回合或休息机会。"""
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
