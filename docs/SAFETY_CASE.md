# PUI89 AI NOMAD — Initial Safety Case and Validation Gates

**Canonical form:** Upright premium suitcase-style four-wheel mobile assistant with four integrated wheels and a retractable telescopic handle.  
**Status:** PROPOSED / DOCUMENTARY BASELINE ONLY. This is not a completed hazard analysis, verified safety system, certification or permission to operate a physical robot.

## Intended use and boundaries

PUI89 AI NOMAD is an early-stage, owner-supervised mobile-assistant concept with a familiar premium-luggage appearance. Its current design identity is an upright suitcase-style enclosure, four integrated wheels, a retractable telescopic handle, Deep Navy finish and restrained Electric Cyan details. The understated appearance is a visual-design objective; it must not conceal safety-critical status, required disclosures or venue rules.

Candidate use includes user-directed manual handling and future supervised mobility only after the mechanical, electrical and safety design is established. Autonomous following, unsupervised public-space operation, emergency response, security/enforcement, child or pet care, mobility-aid use and hazardous-area entry are not assumed or authorised by this document.

**No current dimensions, complete-system mass, payload, drive layout, speed, braking distance, slope limit, threshold limit, endurance or environmental rating is established by this safety case.** Previous dimensions and mass targets associated with an earlier compact rover direction are superseded. Current values must be derived from the suitcase-form design and verified calculations/tests.

## Safety principles

1. No physical motion in software tests. Movement interfaces remain mock, proposal-only or simulation-only unless a separately reviewed physical test plan is approved.
2. Human supervision and explicit user control are required for any future powered movement.
3. Fail closed on uncertainty: missing, stale, conflicting, implausible or uncalibrated inputs must not be interpreted as a safe path.
4. Safe stop is configuration-specific. Braking behaviour must be designed and tested for the actual wheel/drive configuration, payload, floor and slope; software alone cannot guarantee a physical stop.
5. Independent protection: emergency stop, motor-current/thermal limits, battery protection and electrical isolation must not depend solely on AI or network connectivity.
6. No unsupported claims for autonomous following, obstacle avoidance, child/pet safety, public-space autonomy, payload, endurance, weatherproofing, water resistance, ingress rating or fire performance.
7. The suitcase-inspired appearance must not hide system identity where disclosure is required, safety status, sensing indicators or venue/accessibility rules.

## Hazard register and required controls

| Hazard area | Foreseeable failure or harm | Required design and validation controls |
|---|---|---|
| Stability and payload | Tip-over, load shift, unstable handling or uncontrolled movement on slope | Define mass, payload, centre of gravity, wheelbase/track, speed, slope and threshold envelope. Analyse worst-case payload placement and verify with an instrumented setup. |
| Wheels and locomotion | Wheel jam/slip, caster shimmy, unintended movement, poor stopping or floor damage | Select wheel/drive architecture through a documented trade study; guard pinch points; define current/speed limits and brake strategy; test slip, jam, stopping distance and floor conditions. |
| People and public spaces | Pedestrian collision, trip hazard, unexpected movement, accessibility conflict or venue-rule violation | Keep user control and supervision explicit; define exclusion/operating zones, approach speed and stop rules; conduct controlled human-factors evaluation before any public trial. |
| Telescopic handle and manual handling | Handle collapse, pinch, pull-over, lifting injury or poor ergonomics | Define load cases, locking mechanism, handle proof-test criteria, pinch protection, grip and lifting/rolling guidance. |
| Battery, charging and electrical | Cell damage, short circuit, overcurrent, overheating, charging fault or fire | Engineer a suitable battery/BMS, fuses, temperature monitoring, protected wiring/connectors and safe charging/storage. Test the exact pack, charger and assembled system using qualified methods. |
| Enclosure and environment | Water/dust ingress, impact damage, corrosion, condensation or loss of traction | Define exposure limits for rain, splash, puddles, humidity, dust and temperature; test components and complete assembly. No IP/weatherproof claim until verified. |
| Sensors and perception | Blind spots, occlusion by handle/load/body, dirty lens, stale or conflicting observations | Map sensor coverage with handle positions and carried loads; validate calibration, freshness and degraded modes; unknown coverage must not imply a safe path. |
| Communications/software/security | Lost link, stale command, compromised update, unsafe restart or unauthorised movement | Keep local safety behaviour independent of cloud; authenticate/expire commands; use least privilege and reviewed updates; inhibit movement proposals on critical faults. |
| Privacy and transparency | Unnecessary recording, hidden sensing or misleading bystanders/owners | Minimise capture; provide clear owner-facing sensing/status controls, retention/deletion policy and required disclosures. Design discretion must not become concealment. |
| Recovery and maintenance | Unsafe lifting/towing, restart after fall/impact/ingress or hidden damage | Document manual handling, isolation and inspection; require human inspection and deliberate reset after safety faults, impacts, ingress or battery abnormality. |

## Required operating states

The future software/hardware design must distinguish:
- **MANUAL_HANDLING:** conventional user-directed pull/roll handling; no powered autonomy implied.
- **SUPERVISED_READY:** only after required checks pass within a validated envelope and an accountable operator is supervising.
- **ADVISORY:** non-critical status or maintenance information.
- **RESTRICTED:** one or more functions unavailable; no proposal may exceed the remaining verified envelope.
- **SAFE_STOP_REQUESTED:** request the project-specific stop behaviour; this label does not prove physical motion has stopped.
- **UNKNOWN_DEGRADED:** required localisation, sensing, communication, battery or actuator evidence is missing, stale, invalid or conflicting.
- **EMERGENCY:** operator or independently validated protective system initiates the documented emergency procedure.
- **RECOVERY_REQUIRED:** movement remains inhibited pending human inspection and authorised reset.

## Validation gates

1. **G0 — Identity and intended use:** suitcase form, user journey, manual handling and supervised-use boundaries approved.
2. **G1 — Mechanical requirements:** dimensions, mass, payload, centre of gravity, wheel geometry, handle and enclosure specified.
3. **G2 — Hazard analysis:** hazards, controls, residual risks and reviewer recorded.
4. **G3 — Simulation:** wheel, payload, stability, sensor coverage and fault scenarios evaluated with assumptions recorded.
5. **G4 — Component/bench:** identified wheels, drive, handle, battery, sensors and stop hardware tested under controlled conditions.
6. **G5 — Integrated system:** interfaces, faults, emergency stop, loss-of-power response and restart inhibition tested.
7. **G6 — Supervised trial:** only after G0–G5 review, permissions and risk approval.
8. **G7 — Release/compliance:** destination-market obligations and independent assessments completed as applicable.

A software test cannot pass a physical-safety gate. Simulation, bench, field and certified evidence remain separate.

## Current conclusion

NOMAD remains an early software/design concept. The suitcase form is the current canonical design direction, but no physical prototype, integrated drive system, verified emergency stop, payload, stopping performance, battery protection hardware, ingress rating or field safety is established. All physical safeguards and mobility capabilities remain NOT VERIFIED / NOT VALIDATED.

_Last reviewed: 28 November 2026 (Asia/Bangkok)._