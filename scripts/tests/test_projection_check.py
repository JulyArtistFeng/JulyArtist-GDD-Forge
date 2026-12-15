import unittest
from scripts.projection_check import audit


class ProjectionTests(unittest.TestCase):
    def setUp(self):
        self.row = dict(point="step", view=[800, 600], surface=[4, 6], actor=[7, 10])
        self.args = (["step"], ["800x600"], 5)

    def test_boundary(self):
        self.assertEqual(audit([self.row], *self.args), [])

    def test_camera_sign(self):
        self.assertTrue(audit([dict(self.row, actor=[4, 450])], *self.args))

    def test_offscreen_agreement(self):
        self.assertTrue(audit([dict(self.row, surface=[800, 1], actor=[800, 1])], *self.args))

    def test_missing_view(self):
        self.assertTrue(audit([self.row], ["step"], ["800x600", "400x300"], 5))

    def test_duplicate(self):
        self.assertTrue(audit([self.row, self.row], *self.args))

    def test_invalid(self):
        for value in [float("nan"), True, "1", None]:
            with self.assertRaises(ValueError):
                audit([dict(self.row, actor=[value, 9])], *self.args)
