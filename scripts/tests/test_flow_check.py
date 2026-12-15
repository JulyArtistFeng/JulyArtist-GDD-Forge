import unittest
from scripts.flow_check import measure


class FlowTests(unittest.TestCase):
    def setUp(self):
        self.series = [[30 + 4 * x + (90 if x == 6 + t else 0)
                        for x in range(25)] for t in range(10)]

    def test_drop_and_reverse(self):
        self.assertEqual(measure(self.series, 4, 1)["shift"], 1)
        self.assertEqual(measure(self.series, 4, -1)["result"], "reversed")
        self.assertEqual(measure(self.series[::-1], 4, -1)["result"], "aligned")

    def test_frozen_and_global_flicker(self):
        for frames in ([self.series[0]] * 10, [[v] * 25 for v in range(10)]):
            self.assertEqual(measure(frames, 4, 1)["result"], "inconclusive")

    def test_search_boundary(self):
        self.assertEqual(measure(self.series, 1, 1)["result"], "inconclusive")

    def test_bad_data(self):
        for bad in (self.series[:3], self.series + [[0]], [[float("nan")] * 25] * 6):
            with self.assertRaises(ValueError):
                measure(bad, 4, 1)
        for r, d in ((-1, 1), (2, True), (4, 0)):
            with self.assertRaises(ValueError):
                measure(self.series, r, d)
