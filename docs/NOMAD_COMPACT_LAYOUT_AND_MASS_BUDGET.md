# PUI89 AI NOMAD — Compact Layout & Mass Budget
Revision: 2026-12-05
Status: **PROPOSED DESIGN TARGETS — NOT MEASURED / NOT VALIDATED**

## 1. Canonical product form
PUI89 AI NOMAD is a compact upright / vertical four-wheel mobile assistant. It has exactly four small integrated wheels and a compact user-handling interface. It is not a suitcase, bulky luggage/carry-on product, horizontal rover, quadruped or legged robot. Retain Deep Navy with restrained Electric Cyan details.

## 2. Proposed external size envelope

| Dimension | Proposed target | Measurement convention |
|---|---:|---|
| Overall height | **35–40 cm** | Floor to highest fixed enclosure point, with handle stowed; integrated wheels included |
| Overall width | **30–33 cm** | Maximum left-to-right external envelope, including wheel modules |
| Overall depth | **35–40 cm** | Maximum front-to-back external envelope, including wheel modules |

These are the founder-approved preliminary design targets recorded for the compact vertical concept. They are not measured dimensions, completed CAD, manufacturing tolerances or validated ergonomic limits. The ranges are an envelope for design exploration, not permission to select a single value without analysis.

### Measurement and drawing rules
- Use width × depth × height as the published axis order: **30–33 × 35–40 × 35–40 cm**.
- The dimensioned SVG is an explanatory concept diagram, not a scale drawing; do not derive dimensions from its pixels.
- State whether any removable handle, accessory, cable, bumper or optional sensor changes the external envelope.
- If the handling interface extends above the stowed envelope, report stowed and deployed handle heights separately after its design is defined.
- CAD drawings must define datums, wheel contact plane, maximum envelope, tolerances, units (mm), revision, material, finish and inspection method.
- Verify clearances, centre of mass, tip stability, wheel loading, turning, handle ergonomics, lift/recovery and service access before design freeze.

## 3. Complete mass target

| Measure | Target | Boundary |
|---|---:|---|
| Complete robot mass target | **7 kg** | Includes battery, handle, wiring, wheels, sensors, compute, enclosure and all installed hardware |
| Maximum complete design mass | **10 kg** | Hard preliminary design ceiling for the complete robot, not payload capacity |

A component-level mass budget is not yet allocated because the exact architecture and parts are not selected. Do not invent per-component mass allocations. Record measured mass for every subsystem when real parts are selected. The complete assembly must remain within the 10 kg ceiling after cables, fasteners, covers, guards and production tolerances are included. Payload capacity is **TBD** and must not be added above the complete robot mass ceiling without an explicit product decision and a revised mass requirement.

## 4. Physical architecture constraints
- Compact upright / vertical body, not a wide horizontal rover.
- Exactly four small integrated wheels; wheel diameter, tread, steering/drive topology, track, wheelbase and suspension remain TBD.
- User-handling interface must be compact and ergonomically assessed; no assumption of a suitcase telescopic pull handle.
- Deep Navy exterior with restrained Electric Cyan details.
- Battery, power electronics, compute and sensors require serviceable, protected compartments after architecture and hazard review.
- No mobility, stability, payload, runtime, obstacle, slope, ingress or outdoor capability claim without repeatable test evidence.

## 5. Required design and validation work
1. Define primary user journey, handling tasks, storage and service constraints.
2. Develop CAD alternatives within the proposed envelope; assess internal packaging and service clearances.
3. Analyse centre of mass, tip stability, wheel loads, floor contact and manual handling.
4. Define wheel architecture, braking, stopping distance, ground clearance, turning radius and safe-stop behaviour.
5. Build a complete mass and power budget from exact, provenance-cleared component data.
6. Conduct controlled bench and physical tests only after risk review and explicit approval.
7. Update the envelope only through a documented engineering change with revised drawings and founder approval.

## 6. Evidence and release gates
- Current dimensions: **PROPOSED**.
- Current mass values: **PROPOSED**.
- CAD/dimensioned production drawings: **NOT RELEASED**.
- Component-level mass budget: **NOT ESTABLISHED**.
- Physical prototype and weighing: **NOT VERIFIED**.
- Stability, handling and mobility tests: **NOT EXECUTED / NOT VALIDATED**.
- Production BOM, supplier and manufacturing release: **NOT APPROVED**.

The SVG concept diagram may be used in the README and public website only with the caption “proposed design envelope — not to scale; not measured prototype data.” It must not be used as a production drawing or evidence of a built product.
