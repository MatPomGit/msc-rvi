"""Offline regression checks for independent prefix search."""
import importlib.util
import copy
import sys
from unittest.mock import patch
from math import nextafter, inf
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "revision_analysis", ROOT / "research/evidence/p01/icaisc/revision-v1.5.0/analyze.py")
analysis = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(analysis)
METRIC_SPEC = importlib.util.spec_from_file_location(
    "revision_metrics", SPEC.origin.replace("analyze.py", "metrics.py"))
metrics = importlib.util.module_from_spec(METRIC_SPEC)
with patch.dict(sys.modules, {"analyze": analysis}):
    METRIC_SPEC.loader.exec_module(metrics)

SENSITIVITY_SPEC = importlib.util.spec_from_file_location(
    "revision_sensitivity", SPEC.origin.replace("analyze.py", "sensitivity.py"))
sensitivity = importlib.util.module_from_spec(SENSITIVITY_SPEC)
with patch.dict(sys.modules, {"metrics": metrics}):
    SENSITIVITY_SPEC.loader.exec_module(sensitivity)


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

    def test_visibility_angular_tolerances(self):
        from math import pi
        scene = self.scene()
        pose = dict(scene["route"][-1], yaw_rad=0.5 + 0.5e-12)
        self.assertEqual(analysis.visible(scene, pose), {"p"})
        pose["yaw_rad"] = 0.5 + 2e-12
        self.assertEqual(analysis.visible(scene, pose), set())
        pose["yaw_rad"] = 0.
        scene["patches"][0]["normal_rad"] = pi - 1. - 0.5e-12
        self.assertEqual(analysis.visible(scene, pose), {"p"})
        scene["patches"][0]["normal_rad"] = pi - 1. - 2e-12
        self.assertEqual(analysis.visible(scene, pose), set())

    def test_visibility_range_boundary(self):
        scene = self.scene()
        pose = scene["route"][-1]
        scene["camera"]["max_range_m"] = 1.
        self.assertEqual(analysis.visible(scene, pose), {"p"})
        scene["camera"]["max_range_m"] = nextafter(1., 0.)
        self.assertEqual(analysis.visible(scene, pose), set())

    def test_collision_tolerance(self):
        scene = self.scene()
        obstacle = {"x": .5, "y": .3 + .5e-10, "radius_m": .2}
        scene["obstacles"] = [obstacle]
        a, b = scene["start"], scene["route"][0]
        self.assertEqual(analysis.transition(scene, a, b, 0.)[0], "path_collision")
        obstacle["y"] = .3 + 2e-10
        self.assertIsNone(analysis.transition(scene, a, b, 0.)[0])

    def test_transition_budget_boundary(self):
        scene = self.scene()
        a, b = scene["start"], scene["route"][0]
        budget = 1.25
        for _ in range(8):
            budget = nextafter(budget, 0.)
        scene["motion"]["max_time_s"] = budget
        self.assertIsNone(analysis.transition(scene, a, b, 0.)[0])
        scene["motion"]["max_time_s"] = nextafter(budget, 0.)
        self.assertEqual(analysis.transition(scene, a, b, 0.)[0],
                         "time_budget_exceeded")

    def test_label_stopped_viable_and_dead_end(self):
        scene = self.scene(3.25)
        scene["scene_id"] = "fixture"
        result = analysis.search(scene)
        case = {"scene": scene}
        row = {"scene_id": "fixture", "method": "fixed_order", "family": "fixture",
               "ratio": 1.0, "success": False, "route": [],
               "coverage": 0., "elapsed_s": 0., "travel_m": 0.,
               "failure_reason": "unreachable_regions"}
        self.assertEqual(analysis.label(case, row, result, True)["category"], "stopped_viable")
        row.update(route=[1], elapsed_s=1.25, travel_m=1.)
        self.assertEqual(analysis.label(case, row, result, True)["flf"], 1)
        row.update(route=[1, 3], failure_reason="time_budget_exceeded")
        label = analysis.label(case, row, result, True)
        self.assertEqual(label["flf"], 1)
        self.assertEqual(label["illegal_attempt"], "time_budget_exceeded")

    def test_later_loss_and_label_corruption(self):
        scene = self.scene(3.5)
        scene["scene_id"] = "fixture"
        result = analysis.search(scene)
        row = {"scene_id": "fixture", "method": "fixed_order", "family": "fixture",
               "ratio": 1.0, "success": False, "route": [1, 2],
               "coverage": 0., "elapsed_s": 2.5, "travel_m": 2.,
               "failure_reason": "unreachable_regions"}
        r = analysis.label({"scene": scene}, row, result, True)
        self.assertEqual(r["flf"], 2)
        case = {"structural": True, "af": result["af"], "a0": result["a0"]}
        metrics.validate_label(r, row, case)
        altered = copy.deepcopy(r)
        altered["flf"] = 1
        with self.assertRaisesRegex(ValueError, "FLF mismatch"):
            metrics.validate_label(altered, row, case)
        altered = copy.deepcopy(r)
        altered["prefix_viable"].pop()
        with self.assertRaisesRegex(ValueError, "Missing prefix label"):
            metrics.validate_label(altered, row, case)

    def test_empty_baseline_rejected(self):
        with self.assertRaisesRegex(ValueError, "Empty baseline denominator"):
            metrics.baseline([], {}, "gain_per_cost")

    def test_exact_resampling_two_families(self):
        r = sensitivity.exact_resampling([(1, 1, -1), (2, 0, 1)])
        self.assertEqual(r["ordered_draws"], 4)
        self.assertEqual(r["valid_draws"], 4)
        self.assertEqual(r["count_vectors"], 3)
        self.assertEqual(r["completion_95_pp"], [0., 100.])
        self.assertEqual(r["first_dead_end_95_pp"], [-100., 50.])

    def test_exact_resampling_empty_family_rejected(self):
        with self.assertRaisesRegex(ValueError, "Empty family denominator"):
            sensitivity.exact_resampling([(0, 0, 0), (1, 0, 0)])


if __name__ == "__main__":
    unittest.main()
