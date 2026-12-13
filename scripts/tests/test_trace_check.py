import json
from copy import deepcopy
from pathlib import Path
import unittest

from scripts.trace_check import compare, unique

ROOT = Path(__file__).resolve().parents[2] / "examples/probes"
BASE = json.loads((ROOT / "bridge.json").read_bytes())


class TraceChecks(unittest.TestCase):
    def test_match(self):
        self.assertEqual(compare(BASE, deepcopy(BASE)), {"result": "MATCH", "steps": 3})

    def test_first_observed_difference(self):
        actual = json.loads((ROOT / "bridge-stale.json").read_bytes())
        actual["steps"][1]["observe"][3][1] = True
        self.assertEqual(compare(BASE, actual), dict(result="DIFF", event="B-release#1",
                         field="B.receivedOpen", expected=False, actual=True))

    def test_boolean_is_not_an_integer(self):
        actual = deepcopy(BASE)
        actual["steps"][0]["observe"][0][1] = 1
        self.assertEqual(compare(BASE, actual)["result"], "DIFF")

    def test_unaligned(self):
        for mutation in ("missing", "order", "field", "extra"):
            actual = deepcopy(BASE)
            steps = actual["steps"]
            if mutation == "missing":
                steps.pop()
            elif mutation == "order":
                steps.reverse()
            elif mutation == "extra":
                steps[0]["observe"].append(["audio", True])
            else:
                steps[0]["observe"].reverse()
            self.assertEqual(compare(BASE, actual)["result"], "UNALIGNED")

    def test_invalid(self):
        for bad in ([], [["field", None]], [["x", []]], [["t", float("nan")]],
                    [["k", 1], ["k", 2]]):
            actual = deepcopy(BASE)
            actual["steps"][0]["observe"] = bad
            with self.assertRaises(ValueError):
                compare(BASE, actual)
        with self.assertRaises(ValueError):
            json.loads('{"a":1,"a":2}', object_pairs_hook=unique)
        with self.assertRaises(ValueError):
            compare(BASE, dict(BASE, scenario="other"))
        with self.assertRaises(ValueError):
            compare(BASE, dict(BASE, steps=BASE["steps"] * 2))
