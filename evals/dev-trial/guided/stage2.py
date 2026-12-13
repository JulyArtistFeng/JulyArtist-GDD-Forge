"""归灯：在六个有效回合内点亮三盏灯，每局可休息一次。"""

import json


def new() -> dict:
    return {"tick": 0, "oil": 3, "lit": 0, "status": "play", "rested": False}


def load(s: dict | str) -> dict:
    """从字典或 JSON 文本恢复存档，旧存档保留原有结局。"""
    result = json.loads(s) if isinstance(s, str) else s.copy()
    result.setdefault("rested", False)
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
    return result
