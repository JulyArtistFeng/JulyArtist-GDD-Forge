import unittest
from scripts.tests import test_preview


class Sequence(unittest.TestCase):
    setUp = test_preview.Preview.setUp
    gaps = test_preview.Preview.gaps

    def test_no_sequence(self):
        del self.d["sequence"]
        self.assertIn("sequence", self.gaps())

    def test_still_or_stale(self):
        for change in (dict(evidence="action"), dict(build="old"), dict(cancel=""), dict(response="step")):
            with self.subTest(change=change):
                self.setUp()
                self.d["sequence"].update(change)
                self.assertIn("sequence", self.gaps())

    def test_repeated_listening(self):
        for change in (dict(sound_trials=2), dict(sound_trials=True), dict(sound_trials="4"),
                       dict(audio_evidence="opening"), dict(repeated_sound="")):
            with self.subTest(change=change):
                self.setUp()
                self.d["sequence"].update(change)
                self.assertIn("sequence_audio", self.gaps())

    def test_intentional_silence(self):
        self.d.update(sound="authored_silence", silence_basis="No audio by design")
        del self.d["sequence"]["sound_trials"]
        self.assertEqual([], self.gaps())
