import json
import random
import unittest
from pathlib import Path

from scripts.cue_check import audit, unique


def fixture():
    return json.loads((Path(__file__).resolve().parents[2] / "examples/probes/ferry-cues.json").read_bytes())


class CueCheck(unittest.TestCase):
    def test_fixture(self):
        self.assertEqual(audit(fixture()), dict(result="PASS", checks=10, clock="simulation ticks", gaps=[]))

    def test_combination_only(self):
        doc = fixture()
        del doc["facts"]["dock aligned"]["alternatives"]["closed ring"]
        self.assertEqual(audit(doc)["gaps"], [
            dict(profile="combined", fact="dock aligned", first_missing=8)])

    def test_contact_sound_cannot_cover_interval(self):
        doc = fixture()
        cues = doc["facts"]["dock aligned"]["alternatives"]
        doc["profiles"] = {"baseline": [], "still-low": ["motion", "reflection"]}
        cues.pop("closed ring")
        self.assertEqual(audit(doc)["gaps"], [
            dict(profile="still-low", fact="dock aligned", first_missing=9)])

    def test_touching_intervals_and_empty_cues(self):
        doc = fixture()
        cues = doc["facts"]["dock aligned"]["alternatives"]
        cues.clear()
        self.assertEqual(len(audit(doc)["gaps"]), 5)
        cues.update(late=dict(active=[10, 14], requires=[]),
                    early=dict(active=[5, 10], requires=[]))
        self.assertEqual(audit(doc)["result"], "PASS")
        cues["early"]["active"] = [5, 9]
        self.assertEqual([g["first_missing"] for g in audit(doc)["gaps"]], [9] * 5)

    def test_strict_input(self):
        for bad in ([False, 8], [2, 2], [3, 0], [0.5, 8], "0,8"):
            doc = fixture()
            doc["facts"]["dock aligned"]["window"] = bad
            with self.assertRaises(ValueError):
                audit(doc)
        for key in ("baseline", "muted"):
            doc = fixture()
            doc["profiles"][key] = ["sounds"]
            with self.assertRaises(ValueError):
                audit(doc)
        with self.assertRaises(ValueError):
            json.loads('{"cue":0,"cue":1}', object_pairs_hook=unique)

    def test_compare_against_tick_enumeration(self):
        rng = random.Random(51)
        for _ in range(100):
            doc = fixture()
            cues = doc["facts"]["dock aligned"]["alternatives"]
            for cue in cues.values():
                cue["active"] = sorted(rng.sample(range(5, 16), 2))
                cue["requires"] = rng.sample(doc["capabilities"], rng.randrange(4))
            expected = []
            for mode, drops in doc["profiles"].items():
                for t in range(8, 12):
                    if not any(a["active"][0] <= t < a["active"][1]
                               and not set(drops).intersection(a["requires"]) for a in cues.values()):
                        expected.append(dict(profile=mode, fact="dock aligned", first_missing=t))
                        break
            self.assertEqual(audit(doc)["gaps"], expected)
