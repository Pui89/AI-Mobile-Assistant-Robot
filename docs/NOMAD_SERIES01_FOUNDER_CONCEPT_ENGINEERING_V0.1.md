# PUI89 AI NOMAD Series 01 — Founder Concept and Engineering Workstream v0.1

**Status:** CONCEPT PACKAGING STUDY / NOT FOR MANUFACTURE.  
**Identity:** upright smart-suitcase AI companion; not a separate “AI NOMAD 2027” product.

## Locked family targets
- Outer envelope: 550 H × 350 W × 250 D mm, wheels included, handle retracted.
- Four small integrated wheels and retractable telescopic pull handle.
- Usable storage target: 35–40 L; external geometric envelope about 48 L.
- Empty-mass target: 8–9 kg; preliminary complete-mass ceiling 10 kg.
- Deep Navy with restrained Electric Cyan details.
- Side-by-side is primary intended mode; follow is secondary; manual handling and safe-stop/recovery remain mandatory.
- No airline/cabin-baggage compliance, autonomous following, payload or weather rating is claimed.

## Concept architecture
1. Suitcase shell and protected cargo compartment.
2. Four-wheel integrated mobility package; wheel drive/braking topology TBD.
3. Retractable telescopic handle and manual recovery path.
4. Sensor package for owner-relative positioning and obstacle awareness; exact modalities and camera privacy controls TBD.
5. Local compute/control and independent safety supervisor.
6. Battery, BMS, power distribution and charging.
7. Local radio/antenna subsystem; no essential cloud dependency.
8. Human interface, physical stop, status indicators and manual takeover.

AI remains advisory. No AI model directly commands steering, braking or propulsion without an independently engineered safety/control architecture. Stop on owner-tracking uncertainty, localization loss, blocked path, sensor fault or communication failure.

## CAD concept v0.1
- 3D: `cad/implementation/NOMAD_SERIES01_PACKAGING_CONCEPT_V0_1.scad`
- 2D: `cad/implementation/NOMAD_SERIES01_PACKAGING_CONCEPT_V0_1.svg`
- Envelope 350 × 250 × 550 mm. Shell, wheels, handle and cargo-volume blocks are provisional packaging geometry.
- The gross cargo cavity shown is not net usable storage. Wheel housings, structure, drive, handle, electronics and battery must be deducted and measured.
- No native FreeCAD master, STEP AP242, toleranced drawings or part geometry is released.

## Engineering closure
- Stability/tip-over: centre of gravity, handle pull forces, braking, slope, turns, uneven floors, wheelbase and cargo loading.
- Mobility: wheel diameter/width, drive topology, steering, torque-speed, braking, stopping distance, noise, floor transitions and manual roll.
- Cargo: net usable volume measured with all internal structures, load restraint, access and impact protection.
- Handle: extension/retraction, locking, fatigue, pull/push loads, pinch points and emergency manual handling.
- Sensors: coverage/occlusion, pedestrian interaction, owner tracking uncertainty, calibration, lighting/environment limits and privacy.
- Power: battery energy, peak/continuous current, charger, BMS, thermal limits and safe low-energy stop.
- Safety: physical stop, motor disable, watchdog, loss-of-link behaviour, safe-stop and manual recovery.
- Manufacturing: materials, thickness, seams, fasteners, water ingress, impact, wear, service access and inspection.

## BOM policy
Exact manufacturer/MPN, datasheet, price/date, unit mass, material, lifecycle, origin, manufacturing site, beneficial ownership/control, certifications and commercial rights are required for every line. ZCOR-6 applies. All candidates remain HOLD until evidence is reviewed. No purchase or supplier outreach is authorized.

## Founder workstream
| Responsibility | Assistant output | Status |
|---|---|---|
| Product concept / architecture | Product-family and subsystem concept | DOCUMENTED |
| CAD 3D / 2D | Parametric packaging model and 2D concept views | CREATED / CAD-kernel validation pending |
| Engineering specifications | Requirements and calculation closure list | PARTIAL |
| BOM / component selection | Evidence-led selection register to follow | NOT_STARTED |

**Release boundary:** This is a packaging concept, not a prototype, validated mobility system, approved BOM or manufacturing release.
