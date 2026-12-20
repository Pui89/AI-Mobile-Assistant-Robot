"""Deterministic self-model for capability, sensor and operating-state awareness.

This module models declared system properties; it does not create consciousness,
infer unmeasured physical abilities, or authorize hardware actuation.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from enum import Enum
import math
from typing import Iterable


class CapabilityStatus(str, Enum):
    AVAILABLE = "AVAILABLE"
    LIMITED = "LIMITED"
    UNAVAILABLE = "UNAVAILABLE"
    UNKNOWN = "UNKNOWN"


class SensorStatus(str, Enum):
    VALID = "VALID"
    DEGRADED = "DEGRADED"
    INVALID = "INVALID"
    UNKNOWN = "UNKNOWN"


class SelfDecision(str, Enum):
    ACT = "ACT"
    WAIT = "WAIT"
    ABSTAIN = "ABSTAIN"


@dataclass(frozen=True)
class Capability:
    """A declared capability and the evidence supporting its current status."""

    name: str
    status: CapabilityStatus
    verified: bool = False
    operating_limit: str | None = None
    evidence_refs: tuple[str, ...] = ()

    def validate(self) -> None:
        if not self.name.strip():
            raise ValueError("capability name is required")
        if not isinstance(self.status, CapabilityStatus):
            raise ValueError("status must be a CapabilityStatus")
        if not isinstance(self.verified, bool):
            raise ValueError("verified must be boolean")
        if any(not ref.strip() for ref in self.evidence_refs):
            raise ValueError("evidence references must be non-empty strings")


@dataclass(frozen=True)
class SensorCondition:
    """Latest sensor self-report; missing facts must remain UNKNOWN."""

    sensor_id: str
    status: SensorStatus
    calibrated: bool | None = None
    age_seconds: float | None = None
    uncertainty: float | None = None
    evidence_ref: str | None = None

    def validate(self) -> None:
        if not self.sensor_id.strip():
            raise ValueError("sensor_id is required")
        if not isinstance(self.status, SensorStatus):
            raise ValueError("status must be a SensorStatus")
        if self.calibrated is not None and not isinstance(self.calibrated, bool):
            raise ValueError("calibrated must be boolean or None")
        for field_name, value in (("age_seconds", self.age_seconds),
                                  ("uncertainty", self.uncertainty)):
            if value is not None and (
                isinstance(value, bool) or not isinstance(value, (int, float))
                or not math.isfinite(value) or value < 0
            ):
                raise ValueError(f"{field_name} must be a finite non-negative number")
        if self.uncertainty is not None and self.uncertainty > 1:
            raise ValueError("uncertainty must be between 0 and 1")
        if self.evidence_ref is not None and not self.evidence_ref.strip():
            raise ValueError("evidence_ref must be non-empty when supplied")


@dataclass(frozen=True)
class SelfModel:
    """A snapshot of what the system can supportably say about itself."""

    system_id: str
    operating_state: str
    capabilities: tuple[Capability, ...]
    sensors: tuple[SensorCondition, ...]
    max_sensor_age_seconds: float = 30.0
    max_uncertainty: float = 0.25

    def validate(self) -> None:
        if not self.system_id.strip():
            raise ValueError("system_id is required")
        if not self.operating_state.strip():
            raise ValueError("operating_state is required")
        if not self.capabilities:
            raise ValueError("at least one declared capability is required")
        for capability in self.capabilities:
            capability.validate()
        for sensor in self.sensors:
            sensor.validate()
        for field_name, value in (
            ("max_sensor_age_seconds", self.max_sensor_age_seconds),
            ("max_uncertainty", self.max_uncertainty),
        ):
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
                raise ValueError(f"{field_name} must be finite and non-negative")
        if self.max_uncertainty > 1:
            raise ValueError("max_uncertainty must be between 0 and 1")


def assess_self(model: SelfModel, required_capabilities: Iterable[str]) -> dict:
    """Return ACT/WAIT/ABSTAIN from explicit evidence, never from model intuition.

    ACT means only that this software gate found no declared blocker for the
    requested *next advisory step*. It never sends a motor, lock, battery,
    actuator, emergency or other physical command.
    """
    model.validate()
    required = tuple(dict.fromkeys(required_capabilities))
    if not required or any(not isinstance(name, str) or not name.strip() for name in required):
        raise ValueError("required_capabilities must contain non-empty names")

    capability_map = {item.name: item for item in model.capabilities}
    reasons: list[str] = []
    missing: list[str] = []
    blockers: list[str] = []
    uncertain: list[str] = []

    for name in required:
        item = capability_map.get(name)
        if item is None or item.status == CapabilityStatus.UNKNOWN:
            missing.append(name)
            reasons.append(f"Capability evidence is unknown: {name}")
        elif item.status == CapabilityStatus.UNAVAILABLE:
            blockers.append(name)
            reasons.append(f"Required capability is unavailable: {name}")
        elif item.status == CapabilityStatus.LIMITED:
            uncertain.append(name)
            reasons.append(f"Required capability is limited: {name}")
        elif not item.verified:
            uncertain.append(name)
            reasons.append(f"Capability is declared available but not verified: {name}")

    for sensor in model.sensors:
        if sensor.status == SensorStatus.INVALID:
            blockers.append(sensor.sensor_id)
            reasons.append(f"Sensor reports invalid data: {sensor.sensor_id}")
        elif sensor.status != SensorStatus.VALID:
            uncertain.append(sensor.sensor_id)
            reasons.append(f"Sensor status is not fully valid: {sensor.sensor_id}")
        if sensor.calibrated is not True:
            uncertain.append(sensor.sensor_id)
            reasons.append(f"Sensor calibration is not confirmed: {sensor.sensor_id}")
        if sensor.age_seconds is None or sensor.age_seconds > model.max_sensor_age_seconds:
            uncertain.append(sensor.sensor_id)
            reasons.append(f"Sensor freshness is unknown or stale: {sensor.sensor_id}")
        if sensor.uncertainty is None or sensor.uncertainty > model.max_uncertainty:
            uncertain.append(sensor.sensor_id)
            reasons.append(f"Sensor uncertainty is unknown or above threshold: {sensor.sensor_id}")

    if blockers:
        decision = SelfDecision.ABSTAIN
    elif missing or uncertain:
        decision = SelfDecision.WAIT
    else:
        decision = SelfDecision.ACT

    if not model.sensors:
        decision = SelfDecision.WAIT
        reasons.append("No sensor self-report is available")

    return {
        "schema_version": "0.1.0",
        "system_id": model.system_id,
        "operating_state": model.operating_state,
        "decision": decision.value,
        "required_capabilities": list(required),
        "capability_snapshot": [
            {**asdict(item), "status": item.status.value}
            for item in model.capabilities
        ],
        "sensor_snapshot": [
            {**asdict(item), "status": item.status.value}
            for item in model.sensors
        ],
        "unknowns": sorted(set(missing + uncertain)),
        "blockers": sorted(set(blockers)),
        "reasons": list(dict.fromkeys(reasons)),
        "authority": {
            "mode": "advisory_only",
            "physical_actuation_authorized": False,
            "human_approval_required": True,
        },
        "evidence_status": "SOFTWARE_SELF_MODEL_ONLY",
        "limitations": [
            "This is a deterministic record of declared inputs, not consciousness or human-like self-awareness.",
            "A self-report does not independently prove physical capability, sensor health or calibration.",
            "ACT permits only progression to the next advisory/review step; it does not authorize physical action.",
        ],
    }
