# PUI89 Physical AI — Evidence-Separated Self-Model v0.2

**Status:** IMPLEMENTED IN FEATURE BRANCH; automated execution and integration NOT YET VERIFIED.  
**Scope:** Software-only reference implementation, initially applicable to AI NOMAD and reusable by the PUI89 Physical AI portfolio after product-specific review.

## Purpose

The self-model distinguishes five questions that must not be collapsed into one AI confidence score:

1. **What does the system claim it can do?** A declared/configured capability.
2. **What has been independently verified?** A referenced test or verification result.
3. **What can it currently do?** A runtime state supported by current evidence.
4. **What is unknown or unavailable?** Explicit unknowns and blockers.
5. **What could indicate future degradation?** Measured trends or explicitly supplied degradation signals, not unsupported prediction.

This is bounded system self-modeling, not consciousness, sentience or subjective experience.

## Module

`homeguard_ai.self_model_v02`

Main API: `assess_self_v02(SelfModelV02, required_capabilities=None)`

### Capability evidence dimensions

- Declaration: CLAIMED / NOT_CLAIMED.
- Verification: VERIFIED / UNVERIFIED / FAILED / UNKNOWN.
- Current runtime state: AVAILABLE / LIMITED / UNAVAILABLE / UNKNOWN.
- Evidence references, operating limits and explanatory notes.

The declaration is not evidence. VERIFIED requires at least one evidence reference. The reference itself still requires independent quality review.

### Degradation awareness

- Performance samples are ordered oldest-to-newest and must cite evidence.
- A trend is screened only when at least three samples exist.
- A suspected decline requires monotonically non-increasing scores and a first-to-last drop at or above the configured threshold.
- Explicit degradation signals may be ACTIVE, OBSERVED, CLEARED or UNKNOWN; UNKNOWN itself keeps the decision at WAIT.
- A trend or signal produces a risk flag and WAIT; it does not claim certainty about future failure or diagnose a physical cause.
- Missing history is INSUFFICIENT_HISTORY, never “healthy”.

## Decision policy

| Condition | Result |
|---|---|
| All required capabilities declared, verified with references, currently AVAILABLE, with no risk flags | ACT |
| Missing/unknown/unverified/limited capability or any degradation warning | WAIT |
| Verification FAILED or required capability currently UNAVAILABLE | ABSTAIN |

ACT is advisory progression only. No physical action is authorized. Hardware interlocks, emergency stop, battery protection and human approval remain independent.

## Acceptance coverage

The v0.2 tests cover declared-vs-verified-vs-current state, unknown capabilities, failed verification, unavailability, limited operation, declining performance, insufficient history, observed and cleared degradation signals, duplicate IDs, invalid numeric values and the no-actuation boundary.

## Evidence status

- Implementation: source and tests committed to the feature branch.
- Test execution: NOT RUN in this workflow; no test pass is claimed.
- Real hardware measurements, calibration, sensor integration, cybersecurity review and field validation: NOT YET VERIFIED.
- Performance-trend output is a deterministic screening indicator only, not a validated prognostic-maintenance model.
- No model training, paid API, paid cloud/GPU, GitHub Actions, metered CI, deployment or physical actuation is included.
