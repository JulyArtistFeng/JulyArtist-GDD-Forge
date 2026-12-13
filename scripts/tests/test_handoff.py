import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from scripts.handoff_check import audit


class TestHandoff(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        self.path = self.root / "manifest.json"
        self.doc = {"format": "gdd-handoff/1", "units": [], "targets": {"one": ["entry"], "all": ["rest"]}}
        for key, deps in [("entry", []), ("rest", ["entry"])]:
            src = key + ".md"
            proof = key + ".json"
            files = {src: self.put(src, "spec")}
            rec = {"unit": key, "inputs": files, "checks": ["replay"], "status": "pass"}
            files[proof] = self.put(proof, json.dumps(rec))
            self.doc["units"].append(dict(id=key, owner="game", requires=deps, artifacts=files,
                                          evidence=proof, acceptance="test", recovery="restore"))

    def put(self, rel, body):
        p = self.root / rel
        p.write_bytes(body.encode())
        return hashlib.sha256(p.read_bytes()).hexdigest()

    def check(self):
        self.put(self.path.name, json.dumps(self.doc))
        return audit(self.path)

    def test_success(self):
        self.assertEqual(self.check()["result"], "PASS")

    def test_missing_unit(self):
        self.doc["units"][1]["requires"] = ["absent"]
        with self.assertRaises(ValueError):
            self.check()

    def test_missing_evidence(self):
        self.doc["units"][1]["evidence"] = None
        self.assertEqual(self.check()["targets"], {"one": "PASS", "all": "BLOCK"})

    def test_source_drift(self):
        self.put("entry.md", "changed")
        self.assertEqual(self.check()["targets"], {"one": "BLOCK", "all": "BLOCK"})

    def test_rehash_does_not_revalidate(self):
        self.doc["units"][1]["artifacts"]["rest.md"] = self.put("rest.md", "changed")
        self.assertEqual(self.check()["targets"]["all"], "BLOCK")

    def test_cycle(self):
        self.doc["units"][0]["requires"] = ["rest"]
        with self.assertRaises(ValueError):
            self.check()

    def test_conflicts(self):
        self.doc["units"][1]["artifacts"]["entry.md"] = "0"*64
        with self.assertRaises(ValueError):
            self.check()

    def test_traversal(self):
        self.doc["units"][0]["artifacts"]["../outside"] = "0"*64
        with self.assertRaises(ValueError):
            self.check()
