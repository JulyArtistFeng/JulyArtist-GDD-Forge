"""Check two legal actions under two values of one visible per-unit cost."""
import argparse
import json


def check(actions, costs, minimize=False):
    """Each action has a fixed value and an amount of exposure to the cost."""
    if (len(actions) != 2 or any(len(a) != 2 for a in actions)
            or len(costs) != 2 or costs[0] == costs[1]):
        raise ValueError("Supply two actions and two distinct costs")
    if type(minimize) is not bool or any(type(x) is not int for row in (*actions, costs) for x in row):
        raise ValueError("Use integer units and a boolean objective")
    if any(x < 0 for x in costs) or any(a[1] < 0 for a in actions):
        raise ValueError("Costs and exposure must be non-negative")
    rows = []
    for cost in costs:
        values = [base + (1 if minimize else -1) * quantity * cost
                  for base, quantity in actions]
        best = (min if minimize else max)(values)
        winner = "tie" if values[0] == values[1] else "AB"[values.index(best)]
        rows.append(dict(cost=cost, values=values, winner=winner))
    return dict(rows=rows, reversal={r["winner"] for r in rows} == {"A", "B"})


def letters(result):
    return "".join("T" if row["winner"] == "tie" else row["winner"]
                   for row in result["rows"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("a", "b"):
        parser.add_argument("--" + name, type=int, nargs=2, required=True,
                            metavar=("BASE", "EXPOSURE"))
    parser.add_argument("--costs", type=int, nargs=2, required=True)
    parser.add_argument("--minimize", action="store_true",
                        help="Minimize base plus cost instead of maximizing net return")
    parser.add_argument("--letters", action="store_true",
                        help="Print one A, B or T (tie) per cost, in input order")
    args = parser.parse_args()
    try:
        result = check([args.a, args.b], args.costs, args.minimize)
        print(letters(result) if args.letters else json.dumps(result))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
