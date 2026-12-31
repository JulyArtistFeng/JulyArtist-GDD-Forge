import unittest
from pathlib import Path
from scripts.tutorial_layout import construct, replay


class TutorialTests(unittest.TestCase):
    def test_documented_lesson(self):
        root = Path(__file__).resolve().parents[2]
        guide = (root / "references/75-tutorial.md").read_text(encoding="utf-8")
        self.assertIn(construct("R", "U", 2, 2), guide)
        self.assertEqual(replay(guide), "solved")
        self.assertIn("references/75-tutorial.md", (root / "SKILL.md").read_text(encoding="utf-8"))

    def test_all_tutorial_layouts(self):
        layouts = set()
        for first in "UDLR":
            for turn in "LR" if first in "UD" else "UD":
                for a in range(1, 5):
                    for b in range(1, 5):
                        text = construct(first, turn, a, b)
                        self.assertEqual(replay(text), "solved")
                        rows = text.splitlines()[1:-2]
                        self.assertEqual(len(set(map(len, rows))), 1)
                        self.assertEqual(text.split("：")[-1].count(first), a + 1)
                        self.assertEqual(text.split("：")[-1].count(turn), b)
                        layouts.add(text)
        self.assertEqual(len(layouts), 128)
        for args in [("R", "L", 2, 1), ("U", "U", 1, 2), ("D", "R", 0, 1),
                     ("U", "L", True, 2), ("L", "D", 1, 5)]:
            with self.assertRaises(ValueError):
                construct(*args)

    def test_tutorial_replay(self):
        def check(grid, moves):
            return replay("```text\n" + grid + "\n```\n解法：" + moves)
        grid = "#######\n#----.#\n#-----#\n#-@$--#\n#-----#\n#######"
        self.assertEqual(check(grid, "RRDRUU"), "solved")
        self.assertEqual(check(grid, "RR"), "unsolved")
        self.assertEqual(check(grid, "LL"), "blocked_step_2")
        self.assertEqual(check(grid, "RRR"), "illegal_push_3")
        self.assertEqual(check("@$$..", "R"), "illegal_push_1")
        self.assertEqual(check("@$.", "L"), "blocked_step_1")
        self.assertEqual(check("@$.\n##", "R"), "ragged_grid")
        self.assertEqual(check("@@$.", "R"), "invalid_start")
        self.assertEqual(replay("无标准地图"), "manual_review")
