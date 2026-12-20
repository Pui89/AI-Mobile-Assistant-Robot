"""Evidence-separated self-model v0.2.

Distinguishes declared capability, verification evidence, current runtime state,
and observable degradation signals. This is bounded software self-modeling,
not consciousness and never an actuator authorization.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from enum import Enum
import math
from typing import Iterable


class Declaration(str, Enum):
    CLAIMED = "CLAIMED"
    NOT_CLAIMED = "NOT_CLAIMED"


class Verification(str, Enum):
    VERIFIED = "VERIFIED"
    UNVERIFIED = "UNVERIFIED"
    FAILED = "FAILED"
    UNKNOWN = "UNKNOWN"


class RuntimeState(str, Enum):
    AVAILABLE = "AVAILABLE"
    LIMITED = "LIMITED"
    UNAVAILABLE = "UNAVAILABLE"
    UNKNOWN = "UNKNOWN"


class SignalState(str, Enum):
    OBSERVED = "OBSERVED"
    ACTIVE = "ACTIVE"
    CLEARED = "CLEARED"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True)
class CapabilityProfile:
    """Separate the system's declared ability from what evidence establishes."""

    name: str
    declaration: Declaration
    verification: Verification
    runtime_state: RuntimeState
    evidence_refs: tuple[str, ...] = ()
    operating_limit: str | None = None
    note: str | None = None

    def validate(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("capability name is required")
        if not isinstance(self.declaration, Declaration):
            raise ValueError("invalid declaration state")
        if not isinstance(self.verification, Verification):
            raise ValueError("invalid verification state")
        if not isinstance(self.runtime_state, RuntimeState):
            raise ValueError("invalid runtime state")
        if any(not isinstance(ref, str) or not ref.strip() for ref in self.evidence_refs):
            raise ValueError("evidence references must be non-empty strings")


@dataclass(frozen=True)
class PerformanceSample:
    """Ordered, independently measured capability score; oldest sample first."""

    capability: str
    score: float
    evidence_ref: str

    def validate(self) -> None:
        if not isinstance(self.capability, str) or not self.capability.strip():
            raise ValueError("sample capability is required")
        if isinstance(self.score, bool) or not isinstance(self.score, (int, float)):
            raise ValueError("score must be numeric")
        if not math.isfinite(self.score) or not 0 <= self.score <= 1:
            raise ValueError("score must be finite and between 0 and 1")
        if not isinstance(self.evidence_ref, str) or not self.evidence_ref.strip():
            raise ValueError("sample evidence_ref is required")


@dataclass(frozen=True)
class DegradationSignal:
    """A declared/measured possible degradation factor, never an inferred diagnosis."""

    signal_id: str
    affects_capability: str
    mechanism: str
    state: SignalState
    evidence_ref: str | None = None

    def validate(self) -> None:
        for name, value in (
            ("signal_id", self.signal_id),
            ("affects_capability", self.affects_capability),
            ("mechanism", self.mechanism),
        ):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} is required")
        if not isinstance(self.state, SignalState):
            raise ValueError("invalid degradation signal state")
        if self.evidence_ref is not None and (
            not isinstance(self.evidence_ref, str) or not self.evidence_ref.strip()
        ):
            raise ValueError("evidence_ref must be non-empty when supplied")


@dataclass(frozen=True)
class SelfModelV02:
    system_id: str
    operating_state: str
    capabilities: tuple[CapabilityProfile, ...]
    performance_history: tuple[PerformanceSample, ...] = ()
    degradation_signals: tuple[DegradationSignal, ...] = ()
    decline_threshold: float = 0.10

    def validate(self) -> None:
        if not isinstance(self.system_id, str) or not self.system_id.strip():
            raise ValueError("system_id is required")
        if not isinstance(self.operating_state, str) or not self.operating_state.strip():
            raise ValueError("operating_state is required")
        names = [item.name for item in self.capabilities]
        if len(names) != len(set(names)):
            raise ValueError("capability names must be unique")
        for item in self.capabilities:
            item.validate()
        for item in self.performance_history:
            item.validate()
        for item in self.degradation_signals:
            item.validate()
        if isinstance(self.decline_threshold, bool) or not isinstance(
            self.decline_threshold, (int, float)
        ) or not math.isfinite(self.decline_threshold) or not 0 < self.decline_threshold <= 1:
            raise ValueError("decline_threshold must be finite and in (0, 1]")


def _trend_for(name: str, history: tuple[PerformanceSample, ...],
               threshold: float) -> dict:
    samples = [sample for sample in history if sample.capability == name]
    if len(samples) < 3:
        return {
            "status": "INSUFFICIENT_HISTORY",
            "sample_count": len(samples),
            "observed_drop": None,
            "evidence_refs": [sample.evidence_ref for sample in samples],
        }
    scores = [sample.score for sample in samples]
    drop = scores[0] - scores[-1]
    monotonic_non_increase = all(a >= b for a, b in zip(scores, scores[1:]))
    suspected = monotonic_non_increase and drop >= threshold
    return {
        "status": "DECLINING_TREND_SUSPECTED" if suspected else "NO_DECLINE_CONFIRMED",
        "sample_count": len(samples),
        "observed_drop": round(drop, 6),
        "evidence_refs": [sample.evidence_ref for sample in samples],
        "limitations": (
            ["Trend is a screening signal, not a forecast or proof of physical degradation."]
            if suspected else []
        ),
    }


def assess_self_v02(model: SelfModelV02,
                    required_capabilities: Iterable[str] | None = None) -> dict:
    """Build a transparent self-assessment with explicit unknowns and risk signals."""
    model.validate()
    required = tuple(dict.fromkeys(
        required_capabilities if required_capabilities is not None
        else (item.name for item in model.capabilities)
    ))
    if not required or any(not isinstance(name, str) or not name.strip() for name in required):
        raise ValueError("at least one non-empty required capability name is required")

    profiles = {item.name: item for item in model.capabilities}
    capability_results = []
    unknowns, blockers, limitations, risk_flags = [], [], [], []

    for name in required:
        profile = profiles.get(name)
        if profile is None:
            unknowns.append(name)
            capability_results.append({
                "name": name, "declared": "UNKNOWN", "verified": "UNKNOWN",
                "current_state": "UNKNOWN", "evidence_refs": [],
            })
            continue

        if profile.declaration == Declaration.CLAIMED:
            declared = "SYSTEM_DECLARES_CAPABILITY"
        else:
            declared = "NOT_DECLARED"
            unknowns.append(name)

        if profile.verification == Verification.FAILED:
            verified = "FAILED"
            blockers.append(name)
        elif profile.verification == Verification.VERIFIED and profile.evidence_refs:
            verified = "VERIFIED_WITH_REFERENCED_EVIDENCE"
        elif profile.verification == Verification.VERIFIED:
            verified = "INCOMPLETE_EVIDENCE_REFERENCE"
            unknowns.append(name)
        else:
            verified = profile.verification.value
            unknowns.append(name)

        current = profile.runtime_state.value
        if profile.runtime_state == RuntimeState.UNAVAILABLE:
            blockers.append(name)
        elif profile.runtime_state in (RuntimeState.LIMITED, RuntimeState.UNKNOWN):
            limitations.append(name)
        if profile.declaration == Declaration.CLAIMED and (
            profile.verification != Verification.VERIFIED
            or profile.runtime_state != RuntimeState.AVAILABLE
        ):
            risk_flags.append("DECLARED_CAPABILITY_NOT_FULLY_CONFIRMED:" + name)
        elif profile.declaration == Declaration.NOT_CLAIMED:
            risk_flags.append("CAPABILITY_NOT_DECLARED:" + name)

        trend = _trend_for(name, model.performance_history, model.decline_threshold)
        if trend["status"] == "DECLINING_TREND_SUSPECTED":
            risk_flags.append("PERFORMANCE_DECLINE_TREND:" + name)

        signals = [
            signal for signal in model.degradation_signals
            if signal.affects_capability == name
            and signal.state in (SignalState.ACTIVE, SignalState.OBSERVED, SignalState.UNKNOWN)
        ]
        for signal in signals:
            if signal.state == SignalState.UNKNOWN:
                unknowns.append(name)
                risk_flags.append("DEGRADATION_STATE_UNKNOWN:" + signal.signal_id)
            else:
                risk_flags.append("DEGRADATION_SIGNAL:" + signal.signal_id)

        capability_results.append({
            "name": name,
            "declared": declared,
            "verified": verified,
            "current_state": current,
            "operating_limit": profile.operating_limit,
            "note": profile.note,
            "evidence_refs": list(profile.evidence_refs),
            "performance_trend": trend,
            "degradation_signals": [
                asdict(signal) | {"state": signal.state.value} for signal in signals
            ],
        })

    if blockers:
        decision = "ABSTAIN"
    elif unknowns or limitations or risk_flags:
        decision = "WAIT"
    else:
        decision = "ACT"

    return {
        "schema_version": "0.2.0",
        "system_id": model.system_id,
        "operating_state": model.operating_state,
        "decision": decision,
        "capabilities": capability_results,
        "unknowns": sorted(set(unknowns)),
        "blockers": sorted(set(blockers)),
        "limitations": sorted(set(limitations)),
        "risk_flags": sorted(set(risk_flags)),
        "authority": {
            "mode": "advisory_only",
            "physical_actuation_authorized": False,
            "human_approval_required": True,
        },
        "evidence_status": "SOFTWARE_SELF_MODEL_ONLY",
        "interpretation_limits": [
            "Declared capability is what the system says it is designed/configured to do, not proof.",
            "Verified means a referenced verification result exists; its quality must be independently reviewed.",
            "Current availability is only as reliable as the supplied runtime evidence.",
            "A declining score trend is a screening signal, not a future prediction.",
            "No absent condition is assumed normal; missing information remains UNKNOWN.",
            "This module does not establish consciousness, sentience or subjective self-awareness.",
        ],
    }
