"""Construct and check a one-box teaching level without asking a model to count tiles."""
from tutorial_probe import DIRECTIONS, replay


def construct(first, turn, a, b):
    dx, dy = DIRECTIONS[first]
    tx, ty = DIRECTIONS[turn]
    if dx * tx + dy * ty or not all(type(n) is int and 1 <= n <= 4 for n in (a, b)):
        raise ValueError("Expected perpendicular directions and push lengths 1..4")
    reverse = dict(U="D", D="U", L="R", R="L")
    # Stop one tile before the corner, walk behind the box, then push to goal.
    player = (-dx, -dy)
    corner = (a * dx, a * dy)
    goal = (corner[0] + b * tx, corner[1] + b * ty)
    cells = {player: "@", (0, 0): "$", goal: "."}
    path = first * a + reverse[turn] + first + turn * b
    x, y = player
    visited = set(cells)
    for step in path:
        vx, vy = DIRECTIONS[step]
        x, y = x + vx, y + vy
        visited.add((x, y))
    xs, ys = zip(*visited)
    width = max(xs) - min(xs) + 3
    wall = "#" * width
    grid = [wall]
    for y in range(min(ys), max(ys) + 1):
        grid.append("#" + "".join(cells.get((x, y), "-") for x in range(min(xs), max(xs) + 1)) + "#")
    grid.append(wall)
    result = "```text\n" + "\n".join(grid) + "\n```\n解法：" + path
    if replay(result) != "solved":
        raise ValueError("Generated path failed forward replay")
    return result


def examples():
    for first, turn in (("R", "U"), ("D", "R"), ("L", "D")):
        yield construct(first, turn, 2, 2)


if __name__ == "__main__":
    print("\n\n".join(examples()))

def render_plan(text):
    import json
    plan = json.loads(text)
    if not isinstance(plan, dict) or set(plan) != {"first", "turn", "a", "b", "hints"}:
        raise ValueError("Unexpected fields")
    hints = plan["hints"]
    if not isinstance(hints, list) or len(hints) != 3 or not all(
            isinstance(h, str) and h.strip() and "\n" not in h for h in hints):
        raise ValueError("Expected three teaching hints")
    layout = construct(plan["first"], plan["turn"], plan["a"], plan["b"])
    answer = "只可上下左右移动，每次推动一格，不能拉箱。# 墙，- 地板，@ 玩家，$ 箱子，. 目标。\n"
    answer += layout + "\n" + "\n".join(f"{i}. {h}" for i, h in enumerate(hints, 1))
    if replay(answer) != "solved":
        raise ValueError("Final answer fails replay")
    return answer


def probe():
    import json
    import run_openrouter as run
    case = next(c for c in json.loads(run.read(run.SUITE))["cases"] if c["id"] == "D12")
    prompt = run.build_messages(case, "C_candidate", "")
    prompt[0]["content"] += """
固定规则的单关教学任务优先执行以下交付协议。只规划一次直推、绕行、转向再推入目标的单箱教学关，不展开其他设计。地图工具会自动生成矩形外墙与空地、放置角色箱子目标并逐步验证。你负责选取设计参数及三个阶段的中文教学提示。只返回一个 JSON 对象，不用代码围栏。字段 first 和 turn 为互相垂直的两个推动方向（单字母 U D L R），a 和 b 分别为两段推动的格数（整数 1 到 4），hints 为三个非空短字符串组成的数组，依次说明首次直推、从侧面绕至第二推动方向的反面、最后推至目标。不得新增机制。"""
    seen = set()
    passed = 0
    for i in range(1, 4):
        result = run.request(run.MODEL, prompt, 0.7, run.BUDGET)
        if isinstance(result, dict) and "error" in result:
            err = result["error"]
            code = err.get("code") if isinstance(err, dict) else None
            print("Provider error code", code if type(code) is int else "unknown", flush=True)
        entry = dict(repetition=i, prompt_sha256=run.sha(json.dumps(prompt, ensure_ascii=False, sort_keys=True)))
        try:
            raw = run.parse_response(result, seen)
        except run.LengthStop:
            entry["status"] = "length"
        else:
            entry["answer"] = raw
            try:
                entry["rendered"] = render_plan(raw)
            except (ValueError, KeyError, TypeError):
                entry["status"] = "invalid_plan"
            else:
                entry["status"] = "solved"
                passed += 1
        seen.add(result["id"])
        entry.update(response_id=result["id"], tokens=result["usage"]["completion_tokens"])
        print("layout_result " + json.dumps(entry, ensure_ascii=False), flush=True)
    return 0 if passed == 3 else 2
