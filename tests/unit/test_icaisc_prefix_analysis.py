"""Offline regression checks for independent prefix search."""
import importlib.util
from math import nextafter, inf
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "revision_analysis", ROOT / "research/evidence/p01/icaisc/revision-v1.5.0/analyze.py")
analysis = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(analysis)


class PrefixTests(unittest.TestCase):
    def scene(self, budget=10.):
        return {
            "start": {"x": 0., "y": 0., "yaw_rad": 0.},
            "route": [{"x": 1., "y": 0., "yaw_rad": 0.},
                      {"x": 2., "y": 0., "yaw_rad": 0.},
                      {"x": 3., "y": 0., "yaw_rad": 0.}],
            "patches": [{"identifier": "p", "x": 4., "y": 0.,
                         "normal_rad": 3.141592653589793, "area_m2": 1.}],
            "camera": {"min_range_m": 0.1, "max_range_m": 1.1,
                       "horizontal_fov_rad": 1., "max_incidence_rad": 1.},
            "motion": {"linear_speed_m_s": 1., "angular_speed_rad_s": 1.,
                       "robot_radius_m": .1, "capture_duration_s": .25,
                       "max_time_s": budget}, "obstacles": []}

    def test_budget_boundary(self):
        b = 1.
        t = b
        for _ in range(8):
            t = nextafter(t, inf)
        self.assertTrue(analysis.budget_ok(t, b))
        self.assertFalse(analysis.budget_ok(nextafter(t, inf), b))

    def test_zero_gain_transit(self):
        result = analysis.search(self.scene())
        self.assertEqual(result["af"], {1, 2, 3})
        self.assertEqual(result["af_plus"], {3})
        self.assertIn((1,), result["viable"])
        self.assertIn((1,), result["positive"])
        self.assertNotIn((3, 1), result["viable"])

    def test_budget_monotonicity(self):
        low = analysis.search(self.scene(3.25))
        high = analysis.search(self.scene(10.))
        self.assertEqual(low["af"], {3})
        self.assertLessEqual(low["af"], high["af"])

    def test_illegal_attempt_not_executed(self):
        scene = self.scene(2.)
        result = analysis.search(scene)
        executed, _, _, _, reason, _ = analysis.replay(scene, [1, 3], result)
        self.assertEqual(executed, (1,))
        self.assertEqual(reason, "time_budget_exceeded")

    def test_duplicate_attempt_rejected(self):
        scene = self.scene()
        with self.assertRaisesRegex(ValueError, "Invalid attempted route"):
            analysis.replay(scene, [1, 1], analysis.search(scene))


if __name__ == "__main__":
    unittest.main()
