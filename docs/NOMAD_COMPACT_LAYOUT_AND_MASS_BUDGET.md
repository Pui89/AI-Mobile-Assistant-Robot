# PUI89 AI NOMAD — Suitcase Layout, Belongings Capacity & Mass Budget

**Document status:** PROPOSED ENGINEERING TARGETS — NOT MEASURED / NOT VALIDATED  
**Product form:** Premium upright suitcase-style AI companion and personal-safety assistant with four powered wheels underneath, onboard AI/cameras and a lockable private belongings compartment.

## 1. Proposed external envelope

| Parameter | Proposed target | Measurement boundary |
|---|---:|---|
| Overall height | **45–50 cm** | Floor to top of shell; wheels included; handle stowed |
| Overall width | **32–35 cm** | Maximum external width including wheel modules |
| Overall depth | **23–27 cm** | Maximum external depth including guards and wheel modules |
| Empty robot mass | **13 kg target** | Complete robot including battery, four powered wheels, compute, cameras, wiring, shell and installed hardware |
| Recommended belongings load | **3–4 kg** | Everyday operating guidance |
| Maximum belongings payload | **5 kg** | Proposed rated payload; not yet tested |
| Maximum operating mass | **18 kg** | 13 kg empty + 5 kg belongings |

These are design targets only. The envelope is not a CAD release and does not establish usable internal storage volume. Internal volume, compartment opening, divider geometry, centre of gravity and load restraint must be determined in CAD and verified on a physical prototype.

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

This is a planning example, not a measured packing test. Actual item weights vary. The owner should weigh the loaded contents. Everyday target is 3–4 kg; never exceed the proposed 5 kg payload limit.

## 3. Preliminary empty-mass allocation

The following is a conceptual mass budget used to make the 13 kg empty-mass target explicit. It is not a selected BOM, supplier quote or measured assembly.

| Subsystem allowance | Preliminary mass |
|---|---:|
| Main shell, frame and structural reinforcement | 2.5 kg |
| Four powered wheel assemblies | 2.4 kg |
| Battery pack and BMS | 2.0 kg |
| AI computer and control electronics | 0.8 kg |
| Cameras and perception sensors | 0.6 kg |
| Power electronics, wiring and connectors | 0.7 kg |
| Private compartment, lock and organizer | 1.0 kg |
| Cooling and protective components | 0.5 kg |
| Handles and internal mounting | 0.7 kg |
| Engineering allowance / tolerance reserve | 1.8 kg |
| **Total proposed empty mass** | **13.0 kg** |

Every line is an allowance, not a selected part weight. Replace each allowance with verified datasheet mass and then actual scale measurements. Do not silently consume the engineering reserve.

## 4. Load-management and storage requirements

- Lockable owner-controlled private compartment; no remote unlock by default.
- Positive door/lid latch and retention features so contents cannot fall out during braking or turning.
- Removable organizer and restrained pockets; keep dense items low and close to the chassis centre.
- Physically segregate belongings from battery, BMS, motor drivers and power wiring.
- Protect electronics from spilled liquids; do not claim waterproofing without tests.
- Provide a clearly visible **5 kg maximum payload** label.
- Proposed load sensor / overload warning must be calibrated against known weights before it can be relied upon. Until then, treat it as NOT IMPLEMENTED.
- If overload is detected or load data are unavailable, warn and inhibit autonomous following until the owner checks the load.
- Define allowed load distribution and centre-of-gravity envelope; payload mass alone is not enough.

## 5. Follow-me and personal-safety design targets

| Parameter | Proposed study target | Evidence status |
|---|---:|---|
| Normal owner-follow speed | 0.5–1.2 m/s | Not measured |
| Maximum commanded speed | 1.5 m/s | Not measured |
| Owner separation | 0.8–1.5 m | Not measured |
| Runtime | 3–5 hours | Not measured |
| Belongings payload | 3–4 kg recommended; 5 kg maximum | Not tested |
| Maximum operating mass | 18 kg | Not tested |

These targets depend on battery capacity, motor torque, wheel diameter, floor/surface, gradient, stop frequency, thermal limits and load distribution. They are not performance claims. Suitable operation is limited to accessible indoor spaces and selected outdoor paths after validation. Stairs, large curbs, unsafe road crossings, crowds beyond validated capability and surfaces outside the tested envelope require a stop and manual handling.

The personal-safety role is non-confrontational: owner-directed following, environmental awareness, local owner alerts, SOS support and tamper alerts if implemented and validated. NOMAD is not designed to fight, restrain or physically confront people. Do not claim guaranteed crime prevention or reliable inference of hostile intent.

## 6. Required engineering and verification gates

1. **CAD / packaging:** verify envelope, usable compartment volume, opening size, wheel clearance, handle ergonomics, service access and battery/electronics separation.
2. **Mass audit:** weigh every component and fastener; verify 13 kg empty target and maintain reserve.
3. **Payload proof:** use calibrated test masses from 0 to 5 kg; check compartment retention and load-sensor accuracy if installed.
4. **Worst-case loading:** test uneven, high, forward, rearward and laterally shifted loads; define a permitted centre-of-gravity envelope.
5. **Static and dynamic stability:** test slopes and travel manoeuvres with the maximum specified payload; check wheel lift, tipping, load movement and rollover risk.
6. **Mobility:** test start, stop, straight travel, turning, reverse, threshold crossing and controlled slopes at empty, 3–4 kg and 5 kg payload.
7. **Braking and fault response:** verify loaded stopping distance, power-loss stop, sensor-loss response, motor fault, communications loss and safe hold.
8. **Following behaviour:** test one designated owner, target loss, crossing pedestrians, occlusion, false target association, minimum separation and manual takeover.
9. **Battery / endurance:** measure runtime at representative load and duty cycle; record temperature, voltage sag and remaining-energy uncertainty.
10. **Privacy / security:** verify physical camera privacy control, owner-controlled compartment access, local alerts and no unauthorised remote camera activation.

Test first in a controlled, unoccupied area with secured test masses and an independent emergency stop. Do not conduct public follow tests until the relevant safety review and controlled tests pass.

## 7. Evidence and release status

- Dimensions: **PROPOSED**.
- Empty mass and subsystem allocation: **PROPOSED / NOT WEIGHED**.
- Belongings payload: **PROPOSED / NOT TESTED**.
- 18 kg maximum operating mass: **DERIVED TARGET / NOT TESTED**.
- Load sensor, overload warning, lock, following, cameras and AI: **NOT YET VERIFIED** unless separately evidenced.
- CAD, BOM, prototype, mobility tests, stability tests, battery endurance, certification and field validation: **NOT CLAIMED**.

No hardware purchase, download, supplier approval, production release or deployment is authorised by this document.

## 8. Design references

The verification approach should account for mobile-robot stability with moving/shifted loads and braking/turning behaviour. ISO/TR 23482-1:2020 discusses dynamic stability and maximum-load testing for mobile personal-care robots; it is a reference for test planning, not a claim of compliance or certification. See [ISO/TR 23482-1:2020 search reference](https://previewnorm.com/iso/ISO%20TR%2023482-1-2020%20PDF.pdf#page=33).

---
**Owner:** PUI89 Founder  
**Revision:** 2.0 — 5 December 2026  
**Release status:** Draft engineering specification; founder review required.
