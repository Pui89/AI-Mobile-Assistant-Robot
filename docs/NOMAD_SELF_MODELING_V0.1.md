# PUI89 AI NOMAD — Deterministic Self-Model v0.1

**Status:** IMPLEMENTED IN FEATURE BRANCH; test execution and integration remain NOT YET VERIFIED.  
**Purpose:** Give NOMAD software an explicit, inspectable representation of its declared capabilities, limitations, sensor condition and operating state.

## Meaning of “understands itself”

For this project, self-understanding means **bounded system self-modeling**, not consciousness, sentience, subjective experience or human-like introspection. The system maintains a structured snapshot of what it is configured to do, what evidence supports that capability, what sensor reports are available, what is unknown and which operating state is declared.

A self-report is not independent proof. Physical capability and sensor health require independent measurements, calibration records and controlled verification.

## Runtime contract

Module: `homeguard_ai.self_model`

Inputs:
- System identity and declared operating state.
- Required capability names and their status: AVAILABLE, LIMITED, UNAVAILABLE or UNKNOWN.
- Verification flag, operating limit and evidence references for each capability.
- Sensor status: VALID, DEGRADED, INVALID or UNKNOWN.
- Calibration confirmation, age/freshness, uncertainty and optional evidence reference.
- Explicit freshness and uncertainty thresholds.

Outputs:
- ACT, WAIT or ABSTAIN.
- Capability and sensor snapshots.
- Unknowns, blockers and deterministic reasons.
- Advisory-only authority declaration and evidence status.

## Decision policy

| Condition | Decision |
|---|---|
| Every required capability is AVAILABLE and verified; all reported sensors are VALID, calibrated, fresh and within the configured uncertainty threshold | ACT |
| Required capability is missing/UNKNOWN/LIMITED/unverified; sensor status/calibration/freshness/uncertainty is incomplete or degraded; or no sensor report exists | WAIT |
| Any required capability is UNAVAILABLE or any sensor explicitly reports INVALID | ABSTAIN |

**ACT is not a movement or actuator command.** It means only that this software gate found no declared blocker for progressing to the next advisory/review step. All outputs remain advisory; physical actuation is never authorized by this module.

## Safety and governance boundaries

- Missing evidence remains UNKNOWN; do not infer capability from a model prediction.
- Do not let an AI model alter its own verification flag or safety thresholds at runtime.
- Keep emergency stop, power isolation and hardware safety interlocks independent of this module.
- A self-model cannot override the owner-operated physical camera privacy shutter or other physical privacy controls.
- No autonomous following, obstacle avoidance, travel, lock control, battery control or other physical operation is enabled.
- Use synthetic fixtures for software tests; never describe them as physical sensor evidence.
- Do not add dependencies, paid services, cloud compute, GitHub Actions or metered CI.

## Acceptance checks

1. Verified capability + valid, calibrated, fresh, low-uncertainty sensor report -> ACT (advisory only).
2. Missing/unknown/unverified/limited capability -> WAIT.
3. Unavailable required capability -> ABSTAIN.
4. Degraded, unknown, uncalibrated, stale or high-uncertainty sensor -> WAIT.
5. Explicit invalid sensor -> ABSTAIN.
6. Invalid/non-finite numeric input -> reject.
7. Every result states that physical actuation is not authorized.

## Evidence boundary

- Source code and test cases are committed on a feature branch.
- Automated test execution: NOT RUN in this workflow.
- Hardware integration, real sensor self-diagnostics, calibration, physical capability measurement, cybersecurity testing and field validation: NOT YET IMPLEMENTED / NOT YET VERIFIED.
- No model training or physical product validation is claimed.

This module is a first software foundation for NOMAD's self-model. It does not establish novelty, product readiness or safe autonomous operation.
