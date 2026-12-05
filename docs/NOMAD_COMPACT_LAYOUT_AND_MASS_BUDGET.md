# PUI89 AI NOMAD — Suitcase Layout, Belongings Capacity & Lightweight Mass Budget

**Document status:** PROPOSED ENGINEERING TARGETS — NOT MEASURED / NOT VALIDATED  
**Product form:** Premium upright suitcase-style AI companion and personal-safety assistant with four powered wheels underneath, onboard AI/cameras and a lockable private belongings compartment.

## 1. Proposed external envelope and weight baseline

| Parameter | Proposed target | Measurement boundary |
|---|---:|---|
| Overall height | **45–50 cm** | Floor to top of shell; wheels included; handle stowed |
| Overall width | **32–35 cm** | Maximum external width including wheel modules |
| Overall depth | **23–27 cm** | Maximum external depth including guards and wheel modules |
| Empty robot mass — primary | **6.0 kg** | Complete robot including battery, four powered wheels, compute, cameras, wiring, shell and installed hardware |
| Empty robot mass — stretch | **5.0 kg** | Ambitious lower-bound design objective; feasibility not established |
| Preferred practical design range | **6–7 kg** | Target range for engineering trade-off studies |
| Previous 13 kg concept | **SUPERSEDED** | Retained only as historical preliminary estimate; not the current target |
| Recommended belongings load | **3–4 kg** | Provisional everyday guidance; must be rechecked against stability and mobility |
| Maximum belongings payload | **5 kg** | Proposed limit retained from prior concept; not tested |
| Maximum operating mass at primary target | **11 kg** | 6 kg empty + 5 kg belongings; derived, not tested |

These are design targets only. The envelope is not a CAD release and does not establish usable internal storage volume. The 6 kg target is an aggressive system-level constraint, not evidence that a complete safe robot can already be built at this mass. The 5 kg stretch target is not a guaranteed achievable minimum. Internal volume, compartment opening, divider geometry, centre of gravity, wheelbase, load restraint, motor sizing and battery capacity must be determined in CAD and verified on a physical prototype.

## 2. What can be put inside?

The compartment is intended for ordinary personal belongings such as clothing, a small laptop/tablet, phone, wallet, keys, documents, chargers, toiletries in sealed containers and a water bottle secured against movement.

**Do not carry:** weapons, illegal items, hazardous chemicals, flammable or pressurised containers, leaking liquids, unrestrained sharp objects, live animals, or items that can damage the battery/electronics or create a safety hazard. Venue, transport and aviation rules may impose additional restrictions; no airline carry-on compliance is claimed.

### Illustrative packing plan

| Example item | Planning allowance |
|---|---:|
| Small laptop or tablet | 1.5 kg |
| Clothing | 1.0 kg |
| Water bottle | 1.0 kg |
| Wallet, phone and keys | 0.5 kg |
| Small accessories / charger | 0.5 kg |
| **Illustrative total** | **4.5 kg** |

This is a planning example, not a measured packing test. Actual item weights vary. The owner should weigh the loaded contents. Everyday 3–4 kg use is provisional and must be revalidated against the lightweight chassis. Never exceed the proposed 5 kg payload limit.

## 3. Preliminary 6 kg empty-mass allocation — conceptual only

This is a reverse-design allocation to expose the challenge of a 6 kg complete robot. It is **not** a selected BOM, supplier quote, proven component combination or measured assembly. The mass limits may prove infeasible after motor torque, battery endurance, thermal, structural, stability and safety requirements are calculated.

| Subsystem allowance | Conceptual mass ceiling |
|---|---:|
| Lightweight shell, frame and structural reinforcement | 1.10 kg |
| Four powered wheel/motor/gear assemblies | 1.50 kg |
| Battery pack and BMS | 1.00 kg |
| AI computer and control electronics | 0.35 kg |
| Cameras and perception sensors | 0.25 kg |
| Power electronics, wiring and connectors | 0.45 kg |
| Private compartment, lock and organizer | 0.55 kg |
| Cooling, mounting and protective components | 0.35 kg |
| Integration/tolerance allowance | 0.45 kg |
| **Total primary empty-mass target** | **6.00 kg** |

Every line is a mass ceiling, not a selected part weight. The budget must be reconciled against a real component list with exact manufacturer, model, datasheet, origin, commercial-use rights where relevant, and verified mass. Do not reduce battery, braking, structural safety, electrical protection, sensor coverage or wheel control merely to force the total under 6 kg. If the verified BOM exceeds 6 kg, report the variance and revise the design honestly; do not conceal it in an allowance.

The **5 kg empty-mass stretch target** may require a smaller payload, shorter runtime, lower speed, reduced terrain envelope or a different mechanical configuration. Any such trade-off must be documented and must not undermine safe stopping, stability, privacy or reliable following. Do not claim the 5 kg target until a complete prototype is weighed and passes its required tests.

## 4. Load-management and storage requirements

- Lockable owner-controlled private compartment; no remote unlock by default.
- Positive door/lid latch and retention features so contents cannot fall out during braking or turning.
- Removable organizer and restrained pockets; keep dense items low and close to the chassis centre.
- Physically segregate belongings from battery, BMS, motor drivers and power wiring.
- Protect electronics from spilled liquids; do not claim waterproofing without tests.
- Provide a clearly visible **5 kg maximum payload** label only after the payload limit is validated; until then mark it as a proposed limit.
- Proposed load sensor / overload warning must be calibrated against known weights before it can be relied upon. Until then, treat it as NOT IMPLEMENTED.
- If overload is detected or load data are unavailable, warn and inhibit autonomous following until the owner checks the load.
- Define allowed load distribution and centre-of-gravity envelope; payload mass alone is not enough.

## 5. Follow-me and personal-safety design targets

| Parameter | Proposed study target | Evidence status |
|---|---:|---|
| Normal owner-follow speed | 0.5–1.2 m/s | Not measured |
| Maximum commanded speed | 1.5 m/s | Not measured |
| Owner separation | 0.8–1.5 m | Not measured |
| Runtime | 3–5 hours | Not measured; re-budget for 6 kg mass target |
| Belongings payload | 3–4 kg recommended; 5 kg maximum | Not tested |
| Maximum operating mass at primary target | 11 kg | Derived target; not tested |

These targets depend on battery capacity, motor torque, wheel diameter, floor/surface, gradient, stop frequency, thermal limits and load distribution. The 6 kg empty target may require trade-offs in runtime, speed, payload or terrain capability. They are not performance claims. Suitable operation is limited to accessible indoor spaces and selected outdoor paths after validation. Stairs, large curbs, unsafe road crossings, crowds beyond validated capability and surfaces outside the tested envelope require a stop and manual handling.

The personal-safety role is non-confrontational: owner-directed following, environmental awareness, local owner alerts, SOS support and tamper alerts if implemented and validated. NOMAD is not designed to fight, restrain or physically confront people. Do not claim guaranteed crime prevention or reliable inference of hostile intent.

## 6. Required engineering and verification gates

1. **CAD / packaging:** verify envelope, usable compartment volume, opening size, wheel clearance, handle ergonomics, service access and battery/electronics separation.
2. **Mass audit:** build a traceable component-level BOM; verify each component against an exact datasheet and then weigh every component, fastener and complete assembly. Compare actual total against the 6 kg primary target and report any variance.
3. **Power and drive sizing:** calculate rolling resistance, acceleration, gradients, wheel torque, motor/driver thermal limits, braking energy and battery capacity before selecting hardware.
4. **Payload proof:** use calibrated test masses from 0 to 5 kg; check compartment retention and load-sensor accuracy if installed.
5. **Worst-case loading:** test uneven, high, forward, rearward and laterally shifted loads; define a permitted centre-of-gravity envelope.
6. **Static and dynamic stability:** test slopes and travel manoeuvres with the maximum specified payload; check wheel lift, tipping, load movement and rollover risk.
7. **Mobility:** test start, stop, straight travel, turning, reverse, threshold crossing and controlled slopes at empty, 3–4 kg and 5 kg payload.
8. **Braking and fault response:** verify loaded stopping distance, power-loss stop, sensor-loss response, motor fault, communications loss and safe hold.
9. **Following behaviour:** test one designated owner, target loss, crossing pedestrians, occlusion, false target association, minimum separation and manual takeover.
10. **Battery / endurance:** measure runtime at representative load and duty cycle; record temperature, voltage sag and remaining-energy uncertainty.
11. **Privacy / security:** verify physical camera privacy control, owner-controlled compartment access, local alerts and no unauthorised remote camera activation.

Test first in a controlled, unoccupied area with secured test masses and an independent emergency stop. Do not conduct public follow tests until the relevant safety review and controlled tests pass.

## 7. Evidence and release status

- Dimensions: **PROPOSED**.
- 6 kg primary empty mass target: **PROPOSED / NOT WEIGHED**.
- 5 kg empty-mass stretch target: **PROPOSED / FEASIBILITY NOT ESTABLISHED**.
- 6–7 kg preferred practical range: **PROPOSED / NOT WEIGHED**.
- 5 kg subsystem allocation: **SUPERSEDED**; do not treat as the current target.
- Belongings payload: **PROPOSED / NOT TESTED**.
- 11 kg maximum operating mass at 6 kg empty + 5 kg payload: **DERIVED TARGET / NOT TESTED**.
- Load sensor, overload warning, lock, following, cameras and AI: **NOT YET VERIFIED** unless separately evidenced.
- CAD, BOM, prototype, mobility tests, stability tests, battery endurance, certification and field validation: **NOT CLAIMED**.

No hardware purchase, download, supplier approval, production release or deployment is authorised by this document. Candidate hardware and suppliers must separately satisfy PUI89's commercial-use-only and non-China-origin/control requirements.

## 8. Design references

The verification approach should account for mobile-robot stability with moving/shifted loads and braking/turning behaviour. ISO/TR 23482-1:2020 discusses dynamic stability and maximum-load testing for mobile personal-care robots; it is a reference for test planning, not a claim of compliance or certification. See [ISO/TR 23482-1:2020 search reference](https://previewnorm.com/iso/ISO%20TR%2023482-1-2020%20PDF.pdf#page=33).

---
**Owner:** PUI89 Founder  
**Revision:** 3.1 — 5 December 2026  
**Release status:** Draft engineering specification; founder review required.
