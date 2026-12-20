"""Unit tests for deterministic NOMAD self-model; synthetic software inputs only."""
import unittest

from homeguard_ai.self_model import (
    Capability, CapabilityStatus, SelfDecision, SelfModel,
    SensorCondition, SensorStatus, assess_self,
)


def ready_model(**overrides):
    values = dict(
        system_id="NOMAD-SIM-01",
        operating_state="SUPERVISED_IDLE",
        capabilities=(Capability(
            "obstacle_perception", CapabilityStatus.AVAILABLE,
            verified=True, evidence_refs=("synthetic-test-01",),
        ),),
        sensors=(SensorCondition(
            "front-depth-sim", SensorStatus.VALID, calibrated=True,
            age_seconds=1.0, uncertainty=0.05, evidence_ref="synthetic-test-01",
        ),),
    )
    values.update(overrides)
    return SelfModel(**values)


class SelfModelTests(unittest.TestCase):
    def test_verified_capability_and_healthy_sensor_allow_advisory_act(self):
        result = assess_self(ready_model(), ["obstacle_perception"])
        self.assertEqual(result["decision"], SelfDecision.ACT.value)
        self.assertFalse(result["authority"]["physical_actuation_authorized"])

    def test_unknown_capability_causes_wait_not_guess(self):
        result = assess_self(ready_model(capabilities=()), ["unknown_capability"])
        self.assertEqual(result["decision"], SelfDecision.WAIT.value)
        self.assertIn("unknown_capability", result["unknowns"])

    def test_unverified_capability_causes_wait(self):
        cap = Capability("obstacle_perception", CapabilityStatus.AVAILABLE, verified=False)
        result = assess_self(ready_model(capabilities=(cap,)), ["obstacle_perception"])
        self.assertEqual(result["decision"], SelfDecision.WAIT.value)

    def test_unavailable_capability_causes_abstain(self):
        cap = Capability("obstacle_perception", CapabilityStatus.UNAVAILABLE, verified=True)
        result = assess_self(ready_model(capabilities=(cap,)), ["obstacle_perception"])
        self.assertEqual(result["decision"], SelfDecision.ABSTAIN.value)

    def test_invalid_sensor_causes_abstain(self):
        sensor = SensorCondition("front-depth", SensorStatus.INVALID, calibrated=False,
                                 age_seconds=1, uncertainty=0.1)
        result = assess_self(ready_model(sensors=(sensor,)), ["obstacle_perception"])
        self.assertEqual(result["decision"], SelfDecision.ABSTAIN.value)

    def test_stale_sensor_causes_wait(self):
        sensor = SensorCondition("front-depth", SensorStatus.VALID, calibrated=True,
                                 age_seconds=100, uncertainty=0.1)
        result = assess_self(ready_model(sensors=(sensor,)), ["obstacle_perception"])
        self.assertEqual(result["decision"], SelfDecision.WAIT.value)

    def test_missing_sensor_report_causes_wait(self):
        result = assess_self(ready_model(sensors=()), ["obstacle_perception"])
        self.assertEqual(result["decision"], SelfDecision.WAIT.value)

    def test_invalid_numeric_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            SensorCondition("s1", SensorStatus.VALID, calibrated=True,
                            age_seconds=float("nan"), uncertainty=0.1).validate()
        with self.assertRaises(ValueError):
            SensorCondition("s1", SensorStatus.VALID, calibrated=True,
                            age_seconds=1, uncertainty=1.1).validate()

    def test_boolean_is_not_accepted_as_numeric_uncertainty(self):
        with self.assertRaises(ValueError):
            SensorCondition("s1", SensorStatus.VALID, calibrated=True,
                            age_seconds=1, uncertainty=True).validate()

    def test_advisory_boundary_is_explicit(self):
        result = assess_self(ready_model(), ["obstacle_perception"])
        self.assertEqual(result["authority"]["mode"], "advisory_only")
        self.assertTrue(result["authority"]["human_approval_required"])
        self.assertEqual(result["evidence_status"], "SOFTWARE_SELF_MODEL_ONLY")


if __name__ == "__main__":
    unittest.main()
