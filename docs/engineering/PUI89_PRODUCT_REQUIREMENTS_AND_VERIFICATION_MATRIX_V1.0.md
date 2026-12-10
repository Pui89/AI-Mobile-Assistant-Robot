# PUI89 AI NOMAD — Product Requirements & Engineering Verification Matrix v1.0

**Product ID:** NOMAD  
**Baseline date:** 10 December 2026  
**Maturity:** Preliminary requirements for a concept and software/architecture engineering track.  
**Product direction:** Upright vertical four-wheel mobile assistant with integrated handle for supervised, user-directed indoor/outdoor assistance; not luggage and not an autonomous follower.  
**Preliminary envelope:** 600–680 × 380–420 × 250–300 mm (H × W × D, upright body); mass and payload TBD.

## 1. Purpose and status

This matrix converts the current product concept baseline into traceable requirements and verification plans. It does not claim that a physical product has been built, integrated, tested, field-validated or certified. Dimensions are preliminary targets. Any acceptance values not explicitly quantified here must be baselined through a controlled engineering decision before verification begins.

## 2. Requirements and verification

| Requirement ID | Requirement | Acceptance criteria | Verification method | Required evidence | Current evidence status |
|---|---|---|---|---|---|
| NOMAD-SYS-001 | Upright envelope | Controlled design shall record H 600–680 mm, W 380–420 mm, D 250–300 mm in upright configuration and include handle, wheel and accessory datums. | CAD dimensional inspection against controlled drawing. | CAD, drawing, dimensional review. | Specified; physical dimensions not verified. |
| NOMAD-ID-001 | Product identity and user-directed use | Requirements, UI and product documentation shall consistently describe an upright mobile assistant with integrated handle; explicitly exclude luggage use and autonomous-following behavior. | Documentation/UI consistency audit and user-task walkthrough. | Terminology checklist, UI review, task walkthrough record. | Specified; physical product identity not built. |
| NOMAD-OPS-001 | User-directed supervised movement | Movement proposals shall originate from explicit user direction and remain supervised; no autonomous user-following mode shall be enabled by default or implied. | State-machine and authorization tests, including lost-user/context and stop requests. | State transition tests, command audit, operator workflow evidence. | Specified; mobility behavior unverified. |
| NOMAD-AI-001 | Obstacle and spatial awareness | System shall identify obstacle/clearance uncertainty and provide bounded advisory navigation cues; missing or conflicting spatial data shall trigger abstention/stop recommendation. | Recorded-scene and simulation evaluation; obstacle, occlusion and sensor-loss tests. | Scenario set, localization/perception metrics, failure cases. | Specified concept; model performance unverified. |
| NOMAD-SAFE-001 | Independent drive safety | AI shall not directly command wheel torque, steering or braking; independent low-level safety and human stop authority must remain effective offline. | API boundary review, fault injection and HIL tests when hardware exists. | Control architecture, API tests, HIL evidence. | Specified principle; hardware not established. |
| NOMAD-MASS-001 | Mass, payload and stability definition | Mass, payload, centre of gravity, tip stability, handle loads, runtime and environmental rating shall remain TBD until supported by engineering calculations and measurements. | Structural analysis followed by static/dynamic tests on instrumented prototype. | Load cases, FEA assumptions/results, measured mass/CoG and stability reports. | Not yet verified. |
| NOMAD-OFF-001 | Offline-first user control | Core user controls, local status, stop request and event logging shall remain available without cloud/mobile-app dependency; reconnect shall not auto-resume motion. | Network-isolation test and reconnect/fault-injection test. | Offline test log, state audit, recovery evidence. | Specified; execution pending. |

## 3. Common software and AI requirements

| Requirement ID | Requirement | Acceptance criteria | Verification method | Required evidence | Current evidence status |
|---|---|---|---|---|---|
| NOMAD-CORE-001 | Shared contract compatibility | Product adapter uses versioned Observation, WorldState, ActionProposal and FailureReport contracts; preserves timestamps, provenance, quality, uncertainty and missing/conflicting data. | Schema validation, contract tests and compatibility tests. | Adapter implementation, schema-validation output, compatibility report. | Specified by Shared AI Core; product adapter not yet verified. |
| NOMAD-CORE-002 | Advisory-only AI boundary | AI may observe, interpret and propose; no direct actuator command or bypass of independent product safety/human authority. | Static/interface audit, negative tests and safety review. | Interface map, negative-test output, hazard review. | Specified principle; product integration not established. |
| NOMAD-CORE-003 | Offline-first operation | Core status, safety-relevant state and local evidence handling operate without cloud; reconnection never automatically resumes hazardous activity. | Network isolation, reconnect and fault-injection tests. | Test logs, state-transition trace, recovery review. | Specified; product execution not yet verified. |
| NOMAD-CORE-004 | Abstention and degraded state | Insufficient, stale, invalid or conflicting evidence produces explicit unknown/abstain/degraded state rather than an unsupported confident output. | Negative, stale-data, sensor-loss and conflict tests. | Test fixtures, outputs, error analysis. | Specified; product execution not yet verified. |
| NOMAD-CORE-005 | Traceable evidence | Every material AI output links to source evidence, model/version, timestamp, quality, uncertainty and operator disposition where applicable. | End-to-end lineage and integrity tests. | Evidence bundle, hash/metadata audit, test report. | Specified; end-to-end product evidence not yet verified. |

## 4. Verification gates

- **V0 — Requirements review:** IDs, assumptions, interfaces, operating domain and measurable acceptance criteria reviewed and approved.
- **V1 — Software verification:** schema, unit, integration, negative, security/privacy and fault-injection tests executed; results retained.
- **V2 — Simulation:** scenario coverage, assumptions, model/version and repeatable results retained. Simulation is not physical validation.
- **V3 — Bench/prototype verification:** calibrated instruments, controlled setup, safety controls and repeatable test records.
- **V4 — Controlled field/closed-course validation:** approved protocol, representative conditions, risk controls, incidents/deviations and independent review.
- **V5 — Compliance/certification:** applicable standards and independent conformity evidence completed where required.

A gate is **not passed** until the required evidence is attached, reviewed and dispositioned. Do not mark a requirement PASS from a proposed design, a document, a generated image or an unexecuted test.

## 5. Change control and ownership

- Requirement IDs are stable; changes require revision history and rationale.
- Product-specific numerical acceptance limits must be approved before a test is considered pass/fail.
- A test record must identify requirement ID, build/commit, hardware and software versions, model/data provenance, setup, operator, date, raw result, deviations and reviewer.
- Safety-critical requirements require independent review; AI model metrics alone cannot establish system safety.
- This matrix is documentation and planning. It does not authorize procurement, hazardous actuation, public-road testing, physical deployment or certification.

## 6. Related baseline

Refer to the product's `PUI89_PRODUCT_CONCEPT_BASELINE_V1.1.md` and the Shared AI Core common contracts and portfolio registry. Keep concept targets, implemented artifacts, test results and validated performance separate.
