import unittest
from scripts.tests import test_preview

class Provenance(unittest.TestCase):
    setUp = test_preview.Preview.setUp
    gaps = test_preview.Preview.gaps

    def test_meters_are_not_listening(self):
        self.d["reviews"]["music"]["method"]="meter"
        self.assertIn("music", self.gaps())

    def test_no_live_route(self):
        self.d["reviews"]["agency"]["method"]="replay"
        self.assertIn("agency", self.gaps())

    def test_single_frame_motion(self):
        self.d["reviews"]["motion"]["method"]="still"
        self.assertIn("motion", self.gaps())

    def test_unsupported_claim(self):
        del self.d["reviews"]["interface"]["evidence"]
        self.assertIn("interface", self.gaps())

    def test_wrong_capture(self):
        self.d["reviews"]["mix"]["evidence"]="opening"
        self.assertIn("mix", self.gaps())

    def test_no_counterexample(self):
        self.d.pop("alternate_route")
        self.assertIn("alternate_route", self.gaps())

    def test_repair_replay(self):
        row = dict(action="Skip dock", expected="See prompt", divergence="Stopped short",
                   cause="Radius mismatch", before="old clip 3s", change="Align radii",
                   after="new clip 4s", neighbor="Return via dock", build=self.d["build"],
                   evidence="playthrough", retested=True)
        self.d["repairs"] = [row]
        self.assertEqual([], self.gaps())
        for patch in (dict(build="old"), dict(retested=False), dict(neighbor=row["action"]),
                      dict(after=row["before"]), dict(cause=""), dict(evidence="unknown")):
            with self.subTest(patch=patch):
                self.d["repairs"] = [dict(row, **patch)]
                self.assertIn("repairs[0]", self.gaps())

    def test_missing_history(self):
        del self.d["repairs"]
        self.assertIn("repairs", self.gaps())
