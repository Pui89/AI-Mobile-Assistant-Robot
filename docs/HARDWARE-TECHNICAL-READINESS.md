# PUI89 AI NOMAD — Hardware & Technical Readiness

**Document status:** SPECIFIED / proposed engineering handover baseline.  
**Product maturity:** Concept and software/architecture work only unless a linked, dated evidence record explicitly proves otherwise.  
**Last updated:** 2026-12-10 · **Owner:** PUI89

> Engineering discussion baseline only. No manufactured prototype, integrated hardware, physical test, certification, production readiness or customer validation is claimed.

## 1. Product scope and boundary

Upright compact four-wheel AI assistant; Series 01 is the original suitcase-inspired form. It is not ordinary luggage. Four small integrated wheels; Deep Navy/Electric Cyan design direction.

**In scope:** requirements, interface contracts, software integration planning, simulation, bench-test planning, evidence capture, safety analysis and partner co-design.  
**Out of scope until separately approved:** production release, safety-critical autonomous actuation, certification claims, manufacturing commitments and unsupported capabilities.

## 2. System contract

- **Observation:** timestamped source data with units, calibration/version, quality flags, freshness and provenance.
- **WorldState:** derived state with confidence/uncertainty, missing-data flags and evidence references.
- **ActionProposal:** advisory proposal with rationale, preconditions, risk class, expiry and required human approval; never a direct actuator command.
- **FailureReport:** fault code/severity, timestamp, affected component, last safe state, diagnostics and recovery eligibility.

Observation: RGB/depth/thermal only when enabled, IMU/odometry/bump/edge sensors, battery and operator inputs. WorldState: local map, obstacle/route state, posture/mobility health, privacy state and confidence. ActionProposal: route, positioning or alert suggestion; user remains in control. FailureReport: wheel/drive fault, tip risk, blocked route, sensor loss, privacy fault, battery/thermal fault or comms loss.

Version all schemas; validate ranges, units and coordinate frames; reject malformed or stale safety-relevant inputs; log schema/model/config versions. An independent safety controller owns physical interlocks.

## 3. Architecture and hardware handover

Proposed flow: sensors and user input → validated Observation → perception/state estimation → WorldState → independent safety/policy gate → ActionProposal → human decision / independent controller → hardware. FailureReport and traceable logs are emitted throughout.

Partner co-design package:
- System block diagram, electrical architecture and interface-control document.
- Mechanical envelope, CAD, mounting datums, tolerances and service clearances.
- BOM with manufacturer, part number, lifecycle, origin, commercial-use rights and alternatives.
- Connector, voltage/current, grounding, EMC and protection requirements.
- Mass budget, centre of gravity, payload and structural loads.
- Power budget by operating mode, battery protection and charging.
- Thermal budget, cooling, ambient limits and derating.
- Sensor placement, field of view, calibration, synchronisation and environmental protection.
- Diagnostics, service procedures, replaceable modules and safe isolation.

### Open engineering register (TBD)

- [ ] Confirm preliminary target envelope: 35–40 L × 30–33 W × 35–40 H cm; confirm 8–9 kg empty-mass target. Neither is a verified or frozen specification.
- [ ] Establish the approved mass budget and centre-of-gravity envelope; assess static/dynamic tip stability and payload effects.
- [ ] four-wheel geometry and drive/brake architecture
- [ ] handle and user interaction
- [ ] camera locations and physical privacy shutter
- [ ] battery/runtime/charging
- [ ] enclosure/thermal
- [ ] ingress/drop/impact
- [ ] service access
- [ ] sensor FOV and calibration.

Each closure needs an owner, rationale, revision, evidence and approval. Do not silently convert targets into verified specifications.

## 4. Evidence and verification plan

Tip/stability and static/dynamic loading; wheel traction, threshold and floor transitions; turning and stopping distances; obstacle/edge detection; payload and centre-of-gravity matrix; endurance and battery/thermal tests; camera shutter physically blocks view; privacy-zone enforcement; sensor loss and localisation failure; blocked route; manual push/transport; offline alerts and local navigation; controlled restart. No person-following or autonomy claims without documented test scope.

Every test record must contain test/requirement ID, date, hardware/software/model/config revision, environment, procedure, sample count, raw results, metrics, failures/exclusions, reviewer, limitations and reproducibility instructions.

**Evidence labels:** SPECIFIED (documented requirement); PROPOSED (not executed); SIMULATED (simulation only); IMPLEMENTED (code/config exists); TESTED (execution evidence exists); VALIDATED (acceptance criteria and review met for stated scope); CERTIFIED (named competent body has issued applicable certification); NOT YET VERIFIED (no adequate evidence).

No metric without dataset, split, sample count, calculation method and run ID. Separate training/validation/final test sets and prevent near-duplicate leakage. Unknown origin, licence or commercial-use status = HOLD.

## 5. Safety, privacy and fault handling

User-directed mobile assistant, not an autonomous security/enforcement system. AI route suggestions are bounded by independent speed, braking, edge and collision safeguards. Physical camera privacy shutter/disable; no remote camera activation. Human controls movement and acknowledges alerts. Safe stop on tip risk, sensor disagreement, blocked path or low battery; no automatic motion on reconnect.

Minimum state machine: **NORMAL → DEGRADED → SAFE HOLD / ABSTAIN → HUMAN INSPECTION → MANUAL RESET → CONTROLLED RESTART**. No automatic restart after safety-relevant fault, E-stop or communications recovery. Require explicit authorised reset.

Fault injection: sensor missing/stuck/noisy/out-of-range; stale/out-of-order data; timestamp drift; sensor disagreement; compute overload; storage full; low voltage; thermal limit; comms loss; corrupted message; model/config mismatch. Verify safe output and complete diagnostics.

Privacy: data minimisation, purpose limitation, explicit permissions, local-first processing where feasible, retention limits, access control and documented deletion. No covert capture or unauthorised remote activation.

## 6. Offline readiness — OFF-01 to OFF-15

| ID | Scenario | Expected behaviour | Status |
|---|---|---|---|
| OFF-01 | Cold start without internet | Local startup or explicit unavailable state | NOT YET VERIFIED |
| OFF-02 | Inference without cloud | Local path; no hidden network dependency | NOT YET VERIFIED |
| OFF-03 | DNS/network unavailable | No crash; bounded retry | NOT YET VERIFIED |
| OFF-04 | Network lost mid-task | Safe hold / advisory-only fallback | NOT YET VERIFIED |
| OFF-05 | Network restored | No automatic hazardous resume | NOT YET VERIFIED |
| OFF-06 | Optional sensor missing | Mark missing; degrade or abstain | NOT YET VERIFIED |
| OFF-07 | Required sensor missing | Block dependent decision | NOT YET VERIFIED |
| OFF-08 | Stale/out-of-order samples | Reject/quarantine with reason | NOT YET VERIFIED |
| OFF-09 | Low battery/power interruption | Safe state and logs where possible | NOT YET VERIFIED |
| OFF-10 | Storage full | Controlled stop; no silent evidence loss | NOT YET VERIFIED |
| OFF-11 | Process restart | Restore only verified safe configuration | NOT YET VERIFIED |
| OFF-12 | Model/config unavailable | No unapproved substitute | NOT YET VERIFIED |
| OFF-13 | Clock unavailable | Mark time uncertain; retain monotonic order | NOT YET VERIFIED |
| OFF-14 | Corrupt input/log | Reject and report | NOT YET VERIFIED |
| OFF-15 | Recovery after fault | Human-authorised reset and controlled restart | NOT YET VERIFIED |

## 7. Standards and regulatory planning

Prepare a jurisdiction-specific applicability matrix. Candidate references include ISO 12100, IEC 60204-1, ISO 13849-1 / IEC 62061, ISO/IEC 23894 and NIST AI RMF. For road vehicles, qualified specialists must determine applicability of ISO 26262, ISO 21448, cybersecurity standards and relevant UN regulations / national homologation rules. Listing a standard is not evidence of compliance; formal assessment by competent specialists and authorities is required.

## 8. Partner discussion and IP controls

Request partner review of architecture and requirements; feasibility gaps; CAD/electrical/mechanical design; prototype scope, lead time, test equipment and cost estimate; validation plan and acceptance criteria. This document authorises no purchase, paid compute, cloud service or manufacturing commitment.

Before confidential exchange, agree written scope, background/foreground IP, ownership, licences, permitted use, confidentiality, data rights, publication, export controls, security, costs, deliverables, change control and termination. PUI89 retains its brand and core technology/IP unless a separate signed agreement expressly provides otherwise.

## 9. Partner handover checklist

- [ ] Intended use and one-page brief agreed.
- [ ] Block diagram and interface contract reviewed.
- [ ] Mechanical/electrical envelope and TBD register reviewed.
- [ ] Mass, power, thermal and sensor budgets assigned owners.
- [ ] Hazard analysis and safety boundary reviewed by competent engineer.
- [ ] Verification plan, fixtures and acceptance criteria agreed.
- [ ] Dataset/model/software provenance and commercial rights checked.
- [ ] Offline and fault-injection plan agreed.
- [ ] Serviceability, diagnostics and maintenance reviewed.
- [ ] IP, confidentiality, costs and change-control terms signed.
- [ ] Prototype scope and stop/go gate approved in writing.

## 10. Current readiness snapshot

| Area | Status |
|---|---|
| Product scope / concept | SPECIFIED (subject to product baseline) |
| Detailed CAD / hardware architecture | NOT YET VERIFIED unless linked evidence exists |
| Mass / power / thermal budgets | TBD / NOT YET VERIFIED |
| Interface contract | SPECIFIED here; implementation requires verification |
| Software benchmarks | Only claim with linked run evidence |
| Physical prototype / bench tests | NOT CLAIMED |
| Safety controller / interlocks | Requirements specified; implementation NOT YET VERIFIED |
| OFF-01–OFF-15 | Plan specified; all NOT YET VERIFIED |
| Certification / regulatory approval | NOT CLAIMED |

## 11. Change control

Record issue/requirement ID, author, date, rationale, affected interfaces, safety/evidence impact and reviewer approval. Changes to intended use, actuator authority, sensor type, operating envelope or safety boundary require renewed hazard review.

**Shared standard:** [PUI89 Shared AI Core — Hardware & Technical Readiness Standard](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/HARDWARE-TECHNICAL-READINESS-STANDARD.md)
