import unittest
from scripts.route_check import audit


class Route(unittest.TestCase):
    log = ["BUILD 42 | demo", "PASS collect", "PASS restore id=1", "ROUTE PASS"]

    def check(self, log, code=0):
        return audit(log, "BUILD 42", ["PASS collect", "PASS restore"], "ROUTE PASS", code)["result"]

    def test_complete(self):
        self.assertEqual(self.check(self.log), "LOG_COMPLETE")

    def test_false_green(self):
        for message in ("SCRIPT ERROR: nil", "ERROR: render", "FAIL button", "TypeError: missing",
                        "Traceback (most recent call last):", "objects leaked at exit"):
            for pos in (0, 2, 4):
                with self.subTest(message=message, pos=pos):
                    self.assertEqual(self.check(self.log[:pos] + [message] + self.log[pos:]), "BLOCK")

    def test_stale_or_partial(self):
        for lines in (self.log[1:], self.log[:-1], self.log[::-1], self.log * 2,
                      ["BUILD 421"] + self.log[1:], self.log[:1] + self.log[2:]):
            self.assertEqual(self.check(lines), "BLOCK")

    def test_process_exit(self):
        self.assertEqual(self.check(self.log, 1), "BLOCK")

    def test_bad_markers(self):
        with self.assertRaises(ValueError):
            audit(self.log, "A", ["B"], "A")
