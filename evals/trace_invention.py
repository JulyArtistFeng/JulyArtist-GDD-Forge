"""Independent checks of two generated paper designs. See the evaluation record."""
from itertools import product


def route(path, next_fruit):
    fruit = (4, 1)
    body = [(3, 1), (2, 1), (1, 1)]
    directions = {"R": (1, 0), "L": (-1, 0), "U": (0, -1), "D": (0, 1)}
    for index, key in enumerate(path, 1):
        d = directions[key]
        target = tuple(v + step for v, step in zip(body[0], d))
        if target == body[1] or target in body[:-1] or not all(1 <= n <= 6 for n in target):
            raise ValueError(f"illegal step {index} of {path}")
        if target == fruit:
            body.insert(0, target)
            body.reverse()
            if len(body) == 5:
                return index
            if next_fruit in body:
                raise ValueError("trace requires an unused preview cell")
            fruit = next_fruit
        else:
            body = [target] + body[:-1]
    raise ValueError("second fruit not reached")


def convoy(a, b, red, blue):
    """Return red damage dealt minus blue damage dealt for the initial draft."""
    left, right = a ^ (red == "divert"), b ^ (blue == "divert")
    red_moves = blue != "block" or left != a
    blue_moves = red != "block" or right != b
    if left == right and red_moves and blue_moves:
        return int(red == "escort") - int(blue == "escort")
    return int(red_moves) - int(blue_moves)


if __name__ == "__main__":
    arrivals = [route("DRURR", (5, 1)), route("RDRRRRU", (5, 1)), route("RDD", (1, 3))]
    if arrivals != [5, 7, 3]:
        raise ValueError("route drift")
    print("Second fruit arrival steps", arrivals)
    commands = ("escort", "divert", "block")
    scores = [convoy(a, b, "block", blue) for a, b, blue in product(range(2), range(2), commands)]
    if min(scores) != 0 or max(scores) != 1:
        raise ValueError("initial intercept counterexample changed")
    print("Initial block margin across 12 replies and lane pairs", scores)

    # For the revised three-bridge game the fourth option means missing a post.
    def bridge(a, b):
        if a == b:
            return 0
        if a == 3 or b == 3:
            return 1 if b == 3 else -1
        return 1 if (a + 1) % 3 == b else -1

    table = [[bridge(a, b) for b in range(4)] for a in range(4)]
    if table != [[0, 1, -1, 1], [-1, 0, 1, 1], [1, -1, 0, 1], [-1, -1, -1, 0]]:
        raise ValueError("reply table drift")
    if not all(min(row) == -1 for row in table):
        raise ValueError("unanswerable repeated lane")
    if sum(bridge(a, 0) for a in (1, 2, 2)) != 1:
        raise ValueError("failed comeback trace")
    print("Each fixed lane can lose a wave", table)
