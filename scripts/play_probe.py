"""Bounded paper rules explorer. Exhaust finite integer states or report incomplete."""
import argparse
from collections import defaultdict, deque
import json
from pathlib import Path


def check(ok, message):
    if not ok:
        raise ValueError(message)


def analyze(model, limit=10000):
    """Each move is one decision. Bounds disable moves unless clamp is declared."""
    check(type(limit) is int and 1 <= limit <= 50000, "state limit outside 1..50000")

    def fields(obj, allowed, required=()):
        check(isinstance(obj, dict) and set(required) <= obj.keys() <= set(allowed),
              f"invalid record, expected {allowed} with required {required}")

    def label(s):
        return isinstance(s, str) and s.strip() == s and 0 < len(s) <= 80

    fields(model, ("vars", "moves", "ends", "policies"), ("vars", "moves", "ends"))
    variables = model["vars"]
    check(isinstance(variables, dict) and 1 <= len(variables) <= 24, "need 1..24 variables")
    low, initial, high = [], [], []
    for key, row in variables.items():
        check(label(key) and isinstance(row, list) and len(row) == 3
              and all(type(n) is int for n in row) and row[0] <= row[1] <= row[2],
              f"invalid [min, initial, max] for {key}")
        low.append(row[0])
        initial.append(row[1])
        high.append(row[2])
    start = tuple(initial)
    keys = list(variables)

    def guard(where):
        fields(where, keys)
        result = []
        for key, span in where.items():
            i = keys.index(key)
            check(isinstance(span, list) and len(span) == 2 and all(type(n) is int for n in span)
                  and low[i] <= span[0] <= span[1] <= high[i], f"invalid range for {key}")
            result.append((i, *span))
        return result

    def matches(s, g):
        return all(a <= s[i] <= b for i, a, b in g)

    moves, ends = {}, {}
    for name, bucket, cap in (("moves", moves, 64), ("ends", ends, 32)):
        rows = model[name]
        check(isinstance(rows, dict) and 1 <= len(rows) <= cap, f"invalid {name}")
        for key, spec in rows.items():
            check(label(key), "invalid name")
            if name == "ends":
                fields(spec, ("when", "goal"), ("when", "goal"))
                check(type(spec["goal"]) is bool, "goal must be boolean")
                ends[key] = guard(spec["when"]), spec["goal"]
                continue
            fields(spec, ("when", "add", "clamp"), ("add",))
            fields(spec["add"], keys)
            check(all(type(v) is int for v in spec["add"].values()), "noninteger delta")
            clamp = spec.get("clamp", [])
            check(isinstance(clamp, list) and all(isinstance(k, str) and k in spec["add"]
                                                   for k in clamp), "invalid clamp")
            moves[key] = guard(spec.get("when", {})), [
                (keys.index(k), delta, k in clamp) for k, delta in spec["add"].items()]
    check(any(goal for _, goal in ends.values()), "declare a goal")
    policies = model.get("policies", {})
    check(isinstance(policies, dict) and len(policies) <= 16, "invalid policies")
    for name, order in policies.items():
        check(label(name) and isinstance(order, list) and len(order) == len(moves)
              and all(isinstance(k, str) for k in order) and set(order) == moves.keys(),
              "each policy must order every move once")

    queue = deque([start])
    parents = {start: None}
    edges, reverse, terminal, reached = {}, defaultdict(list), {}, {}
    used = set()

    def trace(s):
        result = []
        while parents[s] is not None:
            s, action = parents[s]
            result.append(action)
        return result[::-1]

    while queue:
        state = queue.popleft()
        hits = [k for k, (g, _) in ends.items() if matches(state, g)]
        check(len(hits) <= 1, f"ambiguous endings at {state}")
        if hits:
            terminal[state] = hits[0]
            if hits[0] not in reached:
                reached[hits[0]] = trace(state)
            continue
        edges[state] = {}
        for action, (g, changes) in moves.items():
            if not matches(state, g):
                continue
            target = list(state)
            for i, delta, clamp in changes:
                v = state[i] + delta
                if not clamp and not low[i] <= v <= high[i]:
                    break
                target[i] = max(low[i], min(high[i], v))
            else:
                nxt = tuple(target)
                if nxt not in parents:
                    if len(parents) >= limit:
                        return {"result": "INCOMPLETE", "states": len(parents), "limit": limit}
                    parents[nxt] = state, action
                    queue.append(nxt)
                edges[state][action] = nxt
                reverse[nxt].append(state)
                used.add(action)

    # Reverse traversal distinguishes intentional losses from traps with no ending.
    escapable = set(terminal)
    queue.extend(terminal)
    while queue:
        for prev in reverse[queue.popleft()]:
            if prev not in escapable:
                escapable.add(prev)
                queue.append(prev)
    trapped = [s for s in edges if s not in escapable]
    dead = [s for s, outgoing in edges.items() if not outgoing]
    missing = sorted(ends.keys() - reached.keys())
    unused = sorted(moves.keys() - used)
    strategies = {}
    for name, order in policies.items():
        seen, path, s = set(), [], start
        while s in edges and edges[s] and s not in seen:
            seen.add(s)
            action = next(k for k in order if k in edges[s])
            path.append(action)
            s = edges[s][action]
        strategies[name] = dict(outcome=terminal.get(s), stop="terminal" if s in terminal
                                else "loop" if s in seen else "dead", steps=len(path),
                                path=path, values=dict(zip(keys, s)))
    wins = [p for k, p in reached.items() if ends[k][1]]
    return dict(shortest_win=min(wins, key=len, default=None), result="BLOCK" if trapped or missing or unused else "PASS",
                states=len(parents), endings=reached, missing_ends=missing, unused_moves=unused,
                dead_ends=len(dead), trapped=len(trapped),
                witness=trace((dead or trapped)[0]) if trapped else None, policies=strategies)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--limit", type=int, default=10000)
    args = parser.parse_args()
    try:
        result = analyze(json.loads(args.input.read_text(encoding="utf-8-sig")), args.limit)
    except (ValueError, OSError, RecursionError) as exc:
        print("INVALID", exc)
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return int(result["result"] != "PASS")


if __name__ == "__main__":
    raise SystemExit(main())
