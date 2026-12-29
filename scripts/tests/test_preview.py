import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from scripts.preview_check import check, read

SAMPLE = Path(__file__).resolve().parents[2] / "examples/preview/preview.json"


class Preview(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.p = Path(temp.name) / "example.json"
        self.d = read(SAMPLE)
        self.stage = self.p.parent / self.d["stage1"]
        self.stage.write_bytes((SAMPLE.parent / "stage1.json").read_bytes())
        for key, result, location in [("deliver", "Paid once", "01:10"),
                                      ("reload", "Payment persists", "01:40")]:
            self.d["coverage"][key] = dict(self.d["coverage"]["dock"], observed=result,
                                           playthrough_location=location)
        self.d.update(placeholders=[], open_defects=[], audience="first_player", sound="integrated")
        self.d["sequence"].update(evidence="playthrough", idle="Reed bends", action="Step",
                                  response="Splash", recovery="Foot plants", cancel="Stop on shore",
                                  retry="Return crossing", sound_trials=3, audio_evidence="game_audio",
                                  repeated_sound="Water masks a repeated click")
        self.d["reuse"] = "reuse.json"
        self.d["alternate_route"] = "Turn back before the dock and retry."
        self.reuse = self.p.parent / "reuse.json"
        inventory = {k: dict(id=k, sha256=hashlib.sha256(k.encode()).hexdigest())
                     for k in ("art", "motion", "interface", "music", "sound")}
        self.reuse.write_text(json.dumps(dict(build=self.d["build"], scene="pier",
                              second_context="evening", clean_import="fixture import",
                              rights_cleared=True, planned_rebuilds=[], preview=inventory,
                              production=inventory, probe=inventory)), encoding="utf8")
        for k, row in self.d["reviews"].items():
            row.update({"pass": True, "observed": "Synthetic record for " + k})
            row.update(method="listen" if k in ("music","mix") else "play", evidence="playthrough")
        for k, row in self.d["captures"].items():
            (self.p.parent / row["path"]).write_bytes(k.encode())
            row["sha256"] = hashlib.sha256(k.encode()).hexdigest()

    def gaps(self):
        self.p.write_text(json.dumps(self.d), encoding="utf8")
        return check(self.p)["gaps"]

    def test_opening_alone_is_internal(self):
        self.d["coverage"] = {"dock": self.d["coverage"]["dock"]}
        self.assertEqual(self.gaps(), ["stage1:deliver", "stage1:reload"])

    def test_inventory_required(self):
        del self.d["stage1"]
        self.assertEqual(self.gaps(), ["stage1"])

    def test_invalid_inventory(self):
        for items in ([], ["dock", "dock"], "dock"):
            self.stage.write_text(json.dumps(dict(revision="ferry-1", items=items)), encoding="utf8")
            self.assertIn("stage1", self.gaps())

    def test_unverified_item(self):
        original = self.d["coverage"]["reload"]
        for change in [dict(build="old"), dict(revision="old"), {"pass": False},
                       dict(observed=""), dict(playthrough_location="")]:
            self.d["coverage"]["reload"] = dict(original, **change)
            self.assertEqual(self.gaps(), ["stage1:reload"])

    def test_extra_item_cannot_replace_missing_item(self):
        self.d["coverage"]["other"] = self.d["coverage"].pop("deliver")
        self.assertEqual(self.gaps(), ["stage1:deliver", "outside_stage1:other"])

    def test_internal(self):
        self.assertIn("placeholders", check(SAMPLE)["gaps"])
        self.d["audience"] = "internal"
        self.assertTrue(self.gaps())

    def test_rough_invitation(self):
        self.d.update(sound="temporary", placeholders=["debug panels"])
        self.assertEqual(set(self.gaps()), {"sound", "placeholders"})

    def test_complete_records(self):
        self.assertEqual(self.gaps(), [])

    def test_old_build(self):
        self.d["captures"]["action"]["build"] = "old"
        self.d["reviews"]["motion"]["build"] = "old"
        self.assertEqual(set(self.gaps()), {"action", "motion"})

    def test_changed_audio(self):
        (self.p.parent / "game_audio.missing").write_bytes(b"replacement")
        self.assertIn("game_audio", self.gaps())

    def test_silent_design(self):
        del self.d["captures"]["game_audio"]
        self.d["sound"] = "authored_silence"
        self.assertTrue(self.gaps())
        self.d["silence_basis"] = "Signed brief requires a completely silent game"
        self.assertFalse(self.gaps())

    def test_unreviewed(self):
        self.d["reviews"]["first_frame"]["observed"] = ""
        self.assertIn("first_frame", self.gaps())

    def test_reused_frame(self):
        self.d["captures"]["opening"] = self.d["captures"]["action"]
        self.assertIn("action", self.gaps())

    def test_polished_throwaway(self):
        row = read(self.reuse)
        row["planned_rebuilds"] = ["redraw houses after demo"]
        self.reuse.write_text(json.dumps(row), encoding="utf8")
        self.assertIn("production_reuse", self.gaps())

    def test_demo_music_fork(self):
        row = read(self.reuse)
        row["production"]["music"]["id"] = "different"
        self.reuse.write_text(json.dumps(row), encoding="utf8")
        self.assertIn("production_reuse", self.gaps())

    def test_fake_second_context(self):
        row = read(self.reuse)
        row["second_context"] = row["scene"]
        self.reuse.write_text(json.dumps(row), encoding="utf8")
        self.assertIn("production_reuse", self.gaps())
