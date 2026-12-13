import json
from pathlib import Path
import struct
import tempfile
import unittest
import zlib

from scripts.play_probe import analyze
from scripts.sheet_probe import audit

ROOT = Path(__file__).resolve().parents[2]


def fixture(name="key"):
    return json.loads((ROOT / f"examples/probes/{name}.json").read_text(encoding="utf8"))


class PlayTests(unittest.TestCase):
    def test_inventory(self):
        r = analyze(fixture())
        self.assertEqual(r["result"], "PASS")
        self.assertEqual(r["endings"]["home"], ["inspect", "open"])

    def test_soft_lock_after_skip(self):
        m = fixture()
        del m["moves"]["recover"]
        r = analyze(m)
        self.assertEqual((r["result"], r["dead_ends"], r["witness"]), ("BLOCK", 1, ["skip"]))

    def test_trapped_cycle(self):
        m = fixture()
        m["moves"]["recover"]["add"] = {}
        r = analyze(m)
        self.assertEqual((r["trapped"], r["dead_ends"]), (1, 0))

    def test_policy_loop_with_exit(self):
        m = fixture()
        m["moves"]["wait"] = {"add": {}}
        m["policies"] = {"idle": ["wait"] + list(m["moves"])[:-1]}
        r = analyze(m)
        self.assertEqual(r["trapped"], 0)
        self.assertEqual(r["policies"]["idle"]["stop"], "loop")

    def test_unreachable(self):
        m = fixture()
        m["moves"]["open"]["when"]["room"] = [3, 3]
        r = analyze(m)
        self.assertEqual(r["unused_moves"], ["open"])
        self.assertEqual(r["missing_ends"], ["home"])

    def test_budget(self):
        r = analyze(fixture("orchard"))
        self.assertEqual(r["states"], 15)
        self.assertEqual(r["policies"]["invest"]["values"]["fruit"], 6)
        self.assertEqual(r["policies"]["immediate"]["outcome"], "short")

    def test_bounds_are_explicit(self):
        m = fixture("orchard")
        m["vars"]["water"][1] = 2
        m["policies"]["first"] = ["fill", "pick", "tend"]
        self.assertEqual(analyze(m)["policies"]["first"]["path"][0], "fill")
        del m["moves"]["fill"]["clamp"]
        self.assertEqual(analyze(m)["policies"]["first"]["path"][0], "pick")

    def test_limit(self):
        self.assertEqual(analyze(fixture(), 2)["result"], "INCOMPLETE")

    def test_unknown_variable_and_invalid_types(self):
        for bad in ({"unknown": 1}, {"key": True}, [], None):
            m = fixture()
            m["moves"]["inspect"]["add"] = bad
            with self.assertRaises(ValueError):
                analyze(m)

    def test_ambiguous(self):
        m = fixture()
        m["ends"]["another"] = m["ends"]["home"]
        with self.assertRaises(ValueError):
            analyze(m)


def chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))


class SheetTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.path = self.root / "walk.png"
        self.path.write_bytes(b"\x89PNG\r\n\x1a\n" +
                              chunk(b"IHDR", struct.pack(">IIBBBBB", 4, 2, 8, 0, 0, 0, 0)) +
                              chunk(b"IDAT", zlib.compress(bytes(10))) + chunk(b"IEND", b""))
        self.row = dict(path="walk.png", family="npc", grid=[2, 1], anchor=[1, 1])
        self.data = dict(families={"npc": dict(frame=[2, 2], anchor=[1, 1])}, sheets=[self.row])

    def test_valid(self):
        self.assertEqual(audit(self.data, self.root), [])

    def test_anchor_and_dimensions(self):
        self.row.update(anchor=[0, 0], grid=[3, 1])
        self.assertEqual(len(audit(self.data, self.root)), 2)

    def test_bad_header(self):
        self.path.write_bytes(self.path.read_bytes()[:30] + b"bad")
        self.assertIn("checksum", audit(self.data, self.root)[0])

    def test_path(self):
        self.row["path"] = "../image.png"
        with self.assertRaises(ValueError):
            audit(self.data, self.root)

    def test_missing_or_duplicate(self):
        self.row["path"] = "other.png"
        self.assertTrue(audit(self.data, self.root))
        self.data["sheets"].append(self.row)
        with self.assertRaises(ValueError):
            audit(self.data, self.root)
