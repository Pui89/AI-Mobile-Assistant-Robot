import unittest

from simulation.nomad_side_by_side_sim import (
    Config, Frame, SideBySideSimulator, State, scenario_catalog,
)


class SideBySideSimulatorTests(unittest.TestCase):
    def setUp(self):
        self.sim = SideBySideSimulator()

    def test_sb01_straight_walk_is_bounded(self):
        result = self.sim.step(Frame(owner_speed_mps=0.30))
        self.assertEqual(result.state, State.SIDE_BY_SIDE_MOVING)
        self.assertEqual(result.linear_speed_mps, 0.30)

    def test_sb02_turn_with_unambiguous_heading_remains_bounded(self):
        result = self.sim.step(Frame(owner_heading_unambiguous=True))
        self.assertEqual(result.state, State.SIDE_BY_SIDE_MOVING)

    def test_sb03_narrow_corridor_stops(self):
        result = self.sim.step(Frame(corridor_clearance_m=0.50))
        self.assertEqual(result.state, State.SAFE_STOP)
        self.assertEqual(result.reason, "NO_SAFE_CORRIDOR")

    def test_sb04_obstacle_yields(self):
        result = self.sim.step(Frame(obstacle_intrusion=True))
        self.assertEqual(result.state, State.YIELDING)
        self.assertEqual(result.linear_speed_mps, 0.0)

    def test_sb05_blocked_selected_side_stops_without_switching(self):
        result = self.sim.step(Frame(selected_side_blocked=True))
        self.assertEqual(result.reason, "SELECTED_SIDE_BLOCKED")
        self.assertEqual(result.linear_speed_mps, 0.0)

    def test_sb06_lost_owner_session_stops(self):
        self.assertEqual(self.sim.step(Frame(owner_session_valid=False)).reason, "OWNER_SESSION_LOST")

    def test_sb07_ambiguous_owner_track_stops(self):
        self.assertEqual(self.sim.step(Frame(owner_track_ambiguous=True)).state, State.SAFE_STOP)

    def test_sb08_sensor_dropout_stops(self):
        self.assertEqual(self.sim.step(Frame(sensor_ok=False)).reason, "SENSOR_UNAVAILABLE")

    def test_sb09_localization_uncertainty_stops(self):
        self.assertEqual(self.sim.step(Frame(localization_ok=False)).reason, "LOCALIZATION_UNCERTAIN")

    def test_sb10_actuator_mismatch_latches_fault(self):
        result = self.sim.step(Frame(actuator_ok=False))
        self.assertEqual(result.state, State.FAULT_LATCHED)
        self.assertTrue(result.drive_inhibit)

    def test_sb11_estop_latches_fault(self):
        result = self.sim.step(Frame(estop_active=True))
        self.assertEqual(result.reason, "E_STOP")
        self.assertTrue(result.drive_inhibit)

    def test_sb12_watchdog_failure_latches_fault(self):
        self.assertEqual(self.sim.step(Frame(watchdog_ok=False)).state, State.FAULT_LATCHED)

    def test_sb13_low_battery_stops(self):
        self.assertEqual(self.sim.step(Frame(battery_ok=False)).reason, "ENERGY_RESERVE_LOW")

    def test_sb14_manual_mode_has_zero_assist_command(self):
        result = self.sim.step(Frame(manual_mode=True))
        self.assertEqual(result.state, State.READY_MANUAL)
        self.assertEqual(result.linear_speed_mps, 0.0)

    def test_sb15_crowd_outside_envelope_stops(self):
        self.assertEqual(self.sim.step(Frame(crowd_within_envelope=False)).reason, "CROWD_OUTSIDE_ENVELOPE")

    def test_sb16_accessibility_conflict_stops(self):
        self.assertEqual(self.sim.step(Frame(accessibility_conflict=True)).reason, "ACCESSIBILITY_CONFLICT")

    def test_speed_is_clamped_to_configured_simulation_limit(self):
        sim = SideBySideSimulator(Config(max_speed_mps=0.25))
        result = sim.step(Frame(owner_speed_mps=1.2))
        self.assertEqual(result.linear_speed_mps, 0.25)

    def test_negative_owner_speed_never_commands_reverse(self):
        result = self.sim.step(Frame(owner_speed_mps=-0.2))
        self.assertEqual(result.linear_speed_mps, 0.0)

    def test_latched_fault_requires_explicit_human_reset(self):
        self.sim.step(Frame(estop_active=True))
        self.assertFalse(self.sim.reset_fault(human_acknowledged=False))
        self.assertEqual(self.sim.step(Frame()).state, State.FAULT_LATCHED)
        self.assertTrue(self.sim.reset_fault(human_acknowledged=True))
        self.assertEqual(self.sim.step(Frame()).state, State.SIDE_BY_SIDE_MOVING)


if __name__ == "__main__":
    unittest.main()
