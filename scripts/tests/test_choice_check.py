import itertools
import subprocess
import sys
import unittest
from pathlib import Path

from scripts.choice_check import check, letters

SCRIPT = Path(__file__).resolve().parents[1] / "choice_check.py"


class ChoiceTests(unittest.TestCase):
    def test_independent_margin(self):
        for a, b, u, v, x, y, low in itertools.product(
                range(-3, 4), range(-3, 4), range(4), range(4), range(5), range(5), (False, True)):
            if x == y:
                continue
            result = check([(a,u), (b,v)], [x,y], low)
            # Positive margin favors A. Compute differences before costing.
            margins = [(b-a if low else a-b) + (v-u)*k for k in (x,y)]
            expected = "".join("A" if m > 0 else "B" if m < 0 else "T" for m in margins)
            self.assertEqual(letters(result), expected)
            self.assertEqual(result["reversal"], margins[0]*margins[1] < 0)

    def test_rows(self):
        data = check([(19,4), (12,1)], [3,1])
        self.assertEqual([r["values"] for r in data["rows"]], [[7,9], [15,11]])
        self.assertEqual(letters(data), "BA")
        self.assertEqual(letters(check([(1,0), (1,0)], [0,1])), "TT")

    def test_invalid(self):
        for actions, costs in [
                ([(1,2)], [1,2]), ([(1,2),(0,)], [1,2]), ([(1,-2),(2,1)], [1,2]),
                ([(1,2),(2,1)], [1,1]), ([(1,2),(2,1)], [-1,1]),
                ([(1,2),(True,1)], [1,2]), ([(1,2),(2,1)], [1.1,2])]:
            with self.assertRaises(ValueError):
                check(actions, costs)

    def test_cli(self):
        args = [sys.executable, str(SCRIPT), "--letters", "--a", "9", "1", "--b",
                "3", "3", "--costs", "3", "4", "--minimize"]
        self.assertEqual(subprocess.check_output(args, text=True), "TA\n")

    def test_recorded_delivery(self):
        replay = SCRIPT.parents[1] / "evals/replay_choice.py"
        subprocess.run([sys.executable, str(replay)], check=True, capture_output=True)
