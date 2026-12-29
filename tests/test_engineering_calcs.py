import math, unittest
from pui89_engineering_calcs import traction_force_n, wheel_torque_nm, static_tipping_factor, braking_distance_m
class TestMobileAssistantCalculators(unittest.TestCase):
    def test_traction_and_torque(self):
        self.assertGreater(traction_force_n(12,5),0)
        self.assertGreater(wheel_torque_nm(12,0.04,2),0)
    def test_static_tip_factor(self):
        self.assertGreater(static_tipping_factor(0.12,0.5,0.5),1)
    def test_zero_lateral_acceleration(self):
        self.assertTrue(math.isinf(static_tipping_factor(0.12,0.5,0)))
    def test_braking(self):
        self.assertAlmostEqual(braking_distance_m(2,1),2)
if __name__ == "__main__": unittest.main()
