import unittest
from scripts.pan_check import audit


class PanTests(unittest.TestCase):
    def setUp(self):
        self.rows = [dict(pan=[x, x/2], rock=[10-x, 30-x/2], hud=[5, 6], hit=[7, 6])
                     for x in (0, 1.25, 3.5, 2, -1, 0)]

    def test_round_trip(self):
        self.assertEqual(audit(self.rows, ["rock"], .4)["issues"], [])

    def test_one_bad_frame(self):
        for track in ("rock", "hud", "hit"):
            with self.subTest(track=track):
                self.rows[2][track][0] += 1
                report = audit(self.rows, ["rock"], .4)
                self.assertEqual(report["issues"], [track])
                self.assertEqual(report["peaks"][track]["frame"], 2)
                self.rows[2][track][0] -= 1

    def test_invalid(self):
        for rows in (self.rows[:4], self.rows[:1]*6, self.rows + [{}]):
            with self.assertRaises(ValueError):
                audit(rows, ["rock"], .4)
        self.rows[1]["hud"][1] = float("nan")
        with self.assertRaises(ValueError):
            audit(self.rows, ["rock"], .4)
