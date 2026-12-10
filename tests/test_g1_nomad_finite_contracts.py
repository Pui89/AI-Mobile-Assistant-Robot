"""G1 regression checks for NOMAD's software observation and baseline contracts."""
import math
import unittest
from datetime import datetime, timezone

from homeguard_ai.core import Baseline, Observation, evaluate

STAMP = "2026-12-11T10:00:00+00:00"


def observation(**overrides):
    values = dict(
        observation_id="nomad-g1-001", sensor_id="synthetic-sensor",
        domain="environment", metric="temperature", value=25.0,
        unit="degC", timestamp=STAMP, location="test-zone",
        uncertainty=0.1,
    )
    values.update(overrides)
    return Observation(**values)


def baseline(**overrides):
    values = dict(
        metric="temperature", unit="degC", mean=25.0,
        tolerance=2.0, sample_count=5, location="test-zone",
    )
    values.update(overrides)
    return Baseline(**values)


class NomadG1FiniteContractTests(unittest.TestCase):
    def test_non_finite_observation_values_are_rejected(self):
        for value in (math.nan, math.inf, -math.inf, True):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    observation(value=value).validate()

    def test_non_finite_or_negative_uncertainty_is_rejected(self):
        for value in (math.nan, math.inf, -math.inf, -0.01, True):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    observation(uncertainty=value).validate()

    def test_non_finite_baseline_parameters_are_rejected(self):
        for field, value in (("mean", math.nan), ("tolerance", math.inf),
                             ("tolerance", -0.1), ("sample_count", True)):
            with self.subTest(field=field, value=value):
                with self.assertRaises(ValueError):
                    baseline(**{field: value}).validate()

    def test_evaluation_rejects_naive_now_and_invalid_age_window(self):
        with self.assertRaises(ValueError):
            evaluate(observation(), baseline(),
                     now=datetime(2026, 12, 11, 10, 0))
        with self.assertRaises(ValueError):
            evaluate(observation(), baseline(), max_age_seconds=True)

    def test_valid_synthetic_result_remains_explicitly_simulation_only(self):
        result = evaluate(
            observation(), baseline(),
            now=datetime(2026, 12, 11, 10, 0, tzinfo=timezone.utc),
        )
        self.assertEqual(result["evidence_status"], "SIMULATION-ONLY")


if __name__ == "__main__":
    unittest.main()
