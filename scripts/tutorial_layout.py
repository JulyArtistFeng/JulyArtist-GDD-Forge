"""Construct one-box teaching layouts or check an existing witness path."""
import argparse
import re
from pathlib import Path

DIRECTIONS = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}


def replay(answer):
    grids = re.findall(r"(?m)^```(?:text|plaintext)?[ \t]*\n([#@$.+* -]+(?:\n[#@$.+* -]+)*)\n```[ \t]*$", answer.replace("\r", ""))
    paths = re.findall(r"(?m)^解法[：:] *([UDLR ]+) *$", answer.replace("\r", ""))
    if len(grids) != 1 or len(paths) != 1:
        return "manual_review"
    grid = grids[0].splitlines()
    if len(set(map(len, grid))) != 1:
        return "ragged_grid"
    def cells(symbols):
        return {(x, y) for y, row in enumerate(grid) for x, c in enumerate(row) if c in symbols}
    floor = cells(" -@$.+*")
    players, boxes, goals = cells("@+"), cells("$*"), cells(".+*")
    if len(players) != 1 or not boxes or len(boxes) != len(goals) or boxes == goals:
        return "invalid_start"
    x, y = players.pop()
    for step, move in enumerate(paths[0].replace(" ", ""), 1):
        dx, dy = DIRECTIONS[move]
        x, y = x + dx, y + dy
        if (x, y) not in floor:
            return f"blocked_step_{step}"
        if (x, y) in boxes:
            dest = (x + dx, y + dy)
            if dest not in floor or dest in boxes:
                return f"illegal_push_{step}"
            boxes.remove((x, y))
            boxes.add(dest)
    return "solved" if boxes == goals else "unsolved"


def construct(first, turn, a, b):
    if first not in DIRECTIONS or turn not in DIRECTIONS:
        raise ValueError("Directions must be U D L R")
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--build", nargs=4, metavar=("FIRST", "TURN", "A", "B"))
    group.add_argument("--check", type=Path)
    args = parser.parse_args()
    if args.build:
        first, turn, a, b = args.build
        try:
            print(construct(first, turn, int(a), int(b)))
        except ValueError as exc:
            parser.error(str(exc))
        return 0
    result = replay(args.check.read_text(encoding="utf-8-sig"))
    print(result)
    return 0 if result == "solved" else 1


if __name__ == "__main__":
    raise SystemExit(main())
