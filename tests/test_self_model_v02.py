"""Tests for evidence-separated NOMAD self-model v0.2; synthetic fixtures only."""
import unittest

from homeguard_ai.self_model_v02 import (
    CapabilityProfile, Declaration, DegradationSignal, PerformanceSample,
    RuntimeState, SelfModelV02, SignalState, Verification, assess_self_v02,
)


def profile(**overrides):
    values = dict(
        name="terrain_perception",
        declaration=Declaration.CLAIMED,
        verification=Verification.VERIFIED,
        runtime_state=RuntimeState.AVAILABLE,
        evidence_refs=("synthetic-verification-01",),
    )
    values.update(overrides)
    return CapabilityProfile(**values)


def model(**overrides):
    values = dict(
        system_id="SENTINEL-SIM-01",
        operating_state="SUPERVISED_IDLE",
        capabilities=(profile(),),
    )
    values.update(overrides)
    return SelfModelV02(**values)


class SelfModelV02Tests(unittest.TestCase):
    def test_separates_declared_verified_and_currently_available(self):
        result = assess_self_v02(model(), ["terrain_perception"])
        item = result["capabilities"][0]
        self.assertEqual(item["declared"], "SYSTEM_DECLARES_CAPABILITY")
        self.assertEqual(item["verified"], "VERIFIED_WITH_REFERENCED_EVIDENCE")
        self.assertEqual(item["current_state"], "AVAILABLE")
        self.assertEqual(result["decision"], "ACT")

    def test_declared_but_unverified_is_unknown_and_waits(self):
        result = assess_self_v02(
            model(capabilities=(profile(verification=Verification.UNVERIFIED),)),
            ["terrain_perception"],
        )
        self.assertEqual(result["decision"], "WAIT")
        self.assertIn("terrain_perception", result["unknowns"])

    def test_failed_verification_causes_abstain(self):
        result = assess_self_v02(
            model(capabilities=(profile(verification=Verification.FAILED),)),
            ["terrain_perception"],
        )
        self.assertEqual(result["decision"], "ABSTAIN")

    def test_currently_unavailable_causes_abstain(self):
        result = assess_self_v02(
            model(capabilities=(profile(runtime_state=RuntimeState.UNAVAILABLE),)),
            ["terrain_perception"],
        )
        self.assertEqual(result["decision"], "ABSTAIN")

    def test_missing_capability_is_unknown_not_false_or_true(self):
        result = assess_self_v02(model(capabilities=()), ["unknown_function"])
        self.assertEqual(result["decision"], "WAIT")
        self.assertIn("unknown_function", result["unknowns"])

    def test_limited_runtime_state_waits(self):
        result = assess_self_v02(
            model(capabilities=(profile(runtime_state=RuntimeState.LIMITED),)),
            ["terrain_perception"],
        )
        self.assertEqual(result["decision"], "WAIT")

    def test_not_declared_capability_remains_unknown(self):
        result = assess_self_v02(
            model(capabilities=(profile(declaration=Declaration.NOT_CLAIMED),)),
            ["terrain_perception"],
        )
        self.assertEqual(result["decision"], "WAIT")
        self.assertIn("terrain_perception", result["unknowns"])

    def test_unknown_degradation_signal_causes_wait(self):
        signal = DegradationSignal(
            "unknown-condition", "terrain_perception", "Condition not yet assessed",
            SignalState.UNKNOWN,
        )
        result = assess_self_v02(model(degradation_signals=(signal,)))
        self.assertEqual(result["decision"], "WAIT")
        self.assertIn("DEGRADATION_STATE_UNKNOWN:unknown-condition", result["risk_flags"])

    def test_empty_required_capability_set_is_rejected(self):
        with self.assertRaises(ValueError):
            assess_self_v02(model(), [])

    def test_declining_performance_is_flagged_not_predicted(self):
        history = tuple(
            PerformanceSample("terrain_perception", score, f"fixture-{i}")
            for i, score in enumerate((0.95, 0.90, 0.80), start=1)
        )
        result = assess_self_v02(model(performance_history=history))
        trend = result["capabilities"][0]["performance_trend"]
        self.assertEqual(trend["status"], "DECLINING_TREND_SUSPECTED")
        self.assertIn("PERFORMANCE_DECLINE_TREND:terrain_perception", result["risk_flags"])
        self.assertTrue(any("not a forecast" in x for x in trend["limitations"]))

    def test_insufficient_history_remains_unknown_about_trend(self):
        history = (PerformanceSample("terrain_perception", 0.9, "one"),)
        result = assess_self_v02(model(performance_history=history))
        self.assertEqual(
            result["capabilities"][0]["performance_trend"]["status"],
            "INSUFFICIENT_HISTORY",
        )

    def test_observed_degradation_signal_is_visible(self):
        signal = DegradationSignal(
            "battery-capacity-check", "terrain_perception",
            "Measured power reserve below configured threshold",
            SignalState.OBSERVED, "synthetic-battery-test",
        )
        result = assess_self_v02(model(degradation_signals=(signal,)))
        self.assertIn("DEGRADATION_SIGNAL:battery-capacity-check", result["risk_flags"])
        self.assertEqual(result["decision"], "WAIT")

    def test_cleared_signal_does_not_create_active_risk_flag(self):
        signal = DegradationSignal(
            "old-signal", "terrain_perception", "test signal",
            SignalState.CLEARED, "fixture-cleared",
        )
        result = assess_self_v02(model(degradation_signals=(signal,)))
        self.assertNotIn("DEGRADATION_SIGNAL:old-signal", result["risk_flags"])

    def test_duplicate_capability_names_rejected(self):
        with self.assertRaises(ValueError):
            model(capabilities=(profile(), profile())).validate()

    def test_non_finite_performance_score_rejected(self):
        with self.assertRaises(ValueError):
            PerformanceSample("terrain_perception", float("nan"), "fixture").validate()

    def test_act_never_authorizes_hardware(self):
        result = assess_self_v02(model())
        self.assertFalse(result["authority"]["physical_actuation_authorized"])
        self.assertTrue(result["authority"]["human_approval_required"])


if __name__ == "__main__":
    unittest.main()
