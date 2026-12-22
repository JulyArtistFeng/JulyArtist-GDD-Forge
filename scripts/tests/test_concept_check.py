"""Synthetic fixtures only. Tests do not score pictures or model behavior."""
import json
from pathlib import Path
import tempfile
import unittest

from scripts.concept_check import audit, digest
from scripts.tests.test_visual_targets import png

ROOT = Path(__file__).resolve().parents[2]


def save(file, value):
    file.write_text(json.dumps(value), encoding="utf-8")


class ConceptFidelity(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        self.source = root / "design.json"
        self.obs = root / "observations.json"
        self.targets = root / "targets.json"
        (root/"desk-rules.json").write_bytes((ROOT/"examples/concepts/desk-rules.json").read_bytes())
        self.data = json.loads((ROOT/"examples/concepts/desk.json").read_text(encoding="utf8"))
        save(self.source, self.data)
        self.report = dict(format="concept-observations/1", source_sha256=digest(self.source), scenes=[])
        self.selected = dict(format="visual-targets/1", revision="Last Post 3", scope="bell",
                             direction="rim light", required=["ready", "locked"], screens=[])
        for index, key in enumerate(("ready", "locked")):
            image = root / (key + ".png")
            image.write_bytes(png([31, 32, 33+index]))
            actual = dict(occupied=[3], hooks=6, badge="1/6", extras=[],
                          couriers=[dict(id="carrier.1", scarf="green", held=1)],
                          send="disabled" if index else "enabled", bell="still" if index else "raised")
            self.report["scenes"].append(dict(id=key, observed=actual, visual_verdict="matched",
                                              finding="one green scarf, parcel on third hook",
                                              png=image.name, sha256=digest(image)))
            self.selected["screens"].append(dict(id=key, canvas=[1600, 900], png=image.name,
                sha256=digest(image), intent="sort", action="inspect", source="test",
                type="serif", icons="ink", interface="right rail", review="synthetic",
                metrics={"badge_height":[18, 1]}))
        save(self.obs, self.report)
        save(self.targets, self.selected)

    def test_preflight_does_not_claim_art(self):
        self.assertEqual(audit(self.source)["stage"], "preflight only")
        brief = audit(self.source, brief="locked")
        self.assertEqual("brief only", brief["stage"])
        self.assertIn("five hooks", brief["visual_roles"][0]["exclude"])
        self.assertEqual("locked", brief["scene"]["id"])
        with self.assertRaises(ValueError):
            audit(self.source, brief="future")
        with self.assertRaises(ValueError):
            audit(self.source, targets=self.targets)

    def test_bound_target_and_independent_observations(self):
        self.assertFalse(audit(self.source, self.obs)["targets_bound"])
        self.assertTrue(audit(self.source, self.obs, self.targets)["targets_bound"])

    def test_same_count_wrong_position_form_controls_and_extras(self):
        for key, wrong in [("hooks", 5), ("occupied", [4]), ("occupied", list(range(1, 7))),
                           ("couriers", []), ("badge", "6/6"), ("send", "enabled"),
                           ("couriers", [dict(id="carrier.1", scarf="violet", held=1)]),
                           ("couriers", [dict(id="carrier.1", scarf="green", held=True)]),
                           ("extras", ["bonus"]), ("bell", "raised"), ("badge", None),
                           ("hooks", float("inf"))]:
            with self.subTest(key=key, wrong=wrong), self.assertRaises(ValueError):
                actual = self.report["scenes"][1]["observed"]
                prior = actual[key]
                actual[key] = wrong
                save(self.obs, self.report)
                actual[key] = prior
                audit(self.source, self.obs)

    def test_read_exact_authoritative_value(self):
        rules = self.source.parent/"desk-rules.json"
        self.data["scenes"][1]["facts"][1]["value"] = 5
        save(self.source, self.data)
        with self.assertRaisesRegex(ValueError, "conflicts with design data"):
            audit(self.source)
        rules.write_bytes(rules.read_bytes() + b" ")
        with self.assertRaisesRegex(ValueError, "design file changed"):
            audit(self.source)

    def test_paths_and_record_binding(self):
        source = self.data["scenes"][1]["facts"][2]
        source["read"]["path"].extend([0, "scarf"])
        source["value"] = "green"
        save(self.source, self.data)
        audit(self.source)
        for wrong in [-1, True, "0", 1, "absent"]:
            source["read"]["path"][-2] = wrong
            save(self.source, self.data)
            with self.assertRaisesRegex(ValueError, "missing design value"):
                audit(self.source)
        self.data["authorities"][0]["file"] = "../desk-rules.json"
        save(self.source, self.data)
        with self.assertRaisesRegex(ValueError, "invalid source path"):
            audit(self.source)

    def test_stale_design(self):
        self.data["scenes"][1]["route"] = "new story event"
        save(self.source, self.data)
        with self.assertRaisesRegex(ValueError, "design changed"):
            audit(self.source, self.obs)

    def test_reject_missing_states_sources_and_exclusions(self):
        for change in (lambda d: d["scenes"].pop(),
                       lambda d: d["references"][0].pop("exclude"),
                       lambda d: d["scenes"][0]["references"].append("unused"),
                       lambda d: d["scenes"][0]["facts"][0].pop("source"),
                       lambda d: d["scenes"][1]["facts"].append(d["scenes"][1]["facts"][0]),
                       lambda d: d["scenes"][0].update(canvas=[True, 9])):
            data = json.loads(self.source.read_text(encoding="utf8"))
            change(data)
            save(self.source, data)
            with self.assertRaises(ValueError):
                audit(self.source)
            save(self.source, self.data)

    def test_without_reference(self):
        self.data["references"] = []
        for row in self.data["scenes"]:
            row["references"] = []
        save(self.source, self.data)
        self.assertEqual(audit(self.source, brief="ready")["visual_roles"], [])

    def test_incomplete_or_unreviewed(self):
        for change in (lambda a: a.pop(), lambda a: a.append(a[0]),
                       lambda a: a[1].update(visual_verdict="unresolved"),
                       lambda a: a[1]["observed"].pop("extras"),
                       lambda a: a[1]["observed"].update(extra=True),
                       lambda a: a[1].update(finding=" "),
                       lambda a: a[1].update(png="../outside.png"),
                       lambda a: a[1].update(png=a[0]["png"], sha256=a[0]["sha256"])):
            report = json.loads(json.dumps(self.report))
            change(report["scenes"])
            save(self.obs, report)
            with self.assertRaises(ValueError):
                audit(self.source, self.obs)

    def test_target_swap_or_reframe(self):
        for patch in [dict(png="locked.png", sha256=self.report["scenes"][1]["sha256"]),
                      dict(crop=[0, 0, 16, 9]), dict(canvas=[3200, 1800])]:
            data = json.loads(json.dumps(self.selected))
            data["screens"][0].update(patch)
            save(self.targets, data)
            with self.assertRaises(ValueError):
                audit(self.source, self.obs, self.targets)
        self.selected["revision"] = "stale"
        save(self.targets, self.selected)
        with self.assertRaises(ValueError):
            audit(self.source, self.obs, self.targets)

    def test_file_changed(self):
        (self.source.parent/"locked.png").write_bytes(png([1, 2, 3]))
        with self.assertRaisesRegex(ValueError, "image changed"):
            audit(self.source, self.obs)

    def test_routing_to_pre_generation_check(self):
        for name in ["SKILL.md", "references/iteration-guide.md", "references/73-visual-targets.md"]:
            self.assertIn("74-concept-fidelity.md", (ROOT/name).read_text(encoding="utf8"))
