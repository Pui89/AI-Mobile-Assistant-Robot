import math
import unittest

from pui89_engineering_calcs import (
    braking_distance_m,
    static_tipping_factor,
    traction_force_n,
    traction_power_w,
    wheel_speed_rpm,
    wheel_torque_nm,
)


class TestMobileAssistantCalculators(unittest.TestCase):
    def test_flat_ground_traction_force(self):
        self.assertAlmostEqual(traction_force_n(12, 0, 0.04), 12 * 9.80665 * 0.04)

    def test_uphill_traction_and_torque(self):
        force = traction_force_n(12, 5)
        self.assertGreater(force, 0)
        self.assertAlmostEqual(wheel_torque_nm(12, 0.04, 2, 5), force * 0.04 / (2 * 0.8))

    def test_downhill_force_is_signed(self):
        self.assertLess(traction_force_n(12, -10, 0.02), 0)

    def test_static_tip_factor(self):
        self.assertGreater(static_tipping_factor(0.12, 0.5, 0.5), 1)

    def test_zero_lateral_acceleration(self):
        self.assertTrue(math.isinf(static_tipping_factor(0.12, 0.5, 0)))

    def test_braking(self):
        self.assertAlmostEqual(braking_distance_m(2, 1), 2)

    def test_zero_speed_braking_distance(self):
        self.assertEqual(braking_distance_m(0, 1), 0)

    def test_wheel_speed(self):
        self.assertAlmostEqual(wheel_speed_rpm(1.0, 0.04), 1.0 / (2 * math.pi * 0.04) * 60)

    def test_traction_power(self):
        self.assertAlmostEqual(traction_power_w(12, 1.5, 0, 0.04), traction_force_n(12, 0, 0.04) * 1.5)

    def test_invalid_mass_rejected(self):
        for value in (0, -1, float("nan"), float("inf"), True, "12"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                traction_force_n(value)

    def test_driven_wheels_must_be_positive_integer(self):
        for value in (0, -1, 2.5, True, "2"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                wheel_torque_nm(12, 0.04, value)

    def test_efficiency_must_not_exceed_one(self):
        with self.assertRaises(ValueError):
            wheel_torque_nm(12, 0.04, 2, efficiency=1.01)

    def test_invalid_slope_rejected(self):
        for value in (90, -90, float("nan"), float("inf"), True):
            with self.subTest(value=value), self.assertRaises(ValueError):
                traction_force_n(12, value)

    def test_invalid_radius_and_deceleration_rejected(self):
        with self.assertRaises(ValueError):
            wheel_speed_rpm(1, 0)
        with self.assertRaises(ValueError):
            braking_distance_m(2, 0)


if __name__ == "__main__":
    unittest.main()
