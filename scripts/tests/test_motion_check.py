import unittest
from scripts.motion_check import audit


class MotionTest(unittest.TestCase):
    def setUp(self):
        self.first = bytes([20] * 12)
        self.last = bytearray(self.first)
        self.last[8] -= 12
        self.last[11] += 11
        self.leaf = dict(name="leaf", rect=[0, 1, 2, 1], min=.5, max=.5)
        self.root = dict(name="root", rect=[0, 0, 2, 1], min=0, max=0)
        self.plan = dict(view=[2, 2], delta=12, zones=[self.root, self.leaf])

    def test_threshold_and_packed_order(self):
        r = audit(self.first, self.last, self.plan)
        self.assertEqual(r["issues"], [])
        self.assertEqual([z["changed"] for z in r["zones"]], [0, 1])
        self.assertEqual(audit(self.last, self.first, self.plan), r)

    def test_frozen(self):
        self.assertEqual(audit(self.first, self.first, self.plan)["issues"], ["leaf"])

    def test_global_shift(self):
        self.assertEqual(audit(bytes(12), self.first, self.plan)["issues"], ["root", "leaf"])

    def test_control(self):
        for zones in ([], [self.leaf], [self.root], [self.leaf, self.root, self.leaf]):
            with self.assertRaises(ValueError):
                audit(self.first, self.last, dict(self.plan, zones=zones))

    def test_bad_bounds(self):
        for change in (dict(max=float("nan")), dict(min=True), dict(min=.6), dict(max=5),
                       dict(rect=[0, -1, 1, 1]), dict(rect=[1, 0, 2, 1]), dict(rect=[0, 0, 0, 2])):
            with self.assertRaises(ValueError):
                audit(self.first, self.last, dict(self.plan, zones=[self.root, dict(self.leaf, **change)]))

    def test_bad_inputs(self):
        for change in (dict(view=[True, 4]), dict(delta=0), dict(delta=256), dict(view=[2, 3])):
            with self.assertRaises(ValueError):
                audit(self.first, self.last, dict(self.plan, **change))
        with self.assertRaises(ValueError):
            audit(self.first, self.last[:-1], self.plan)
