# PUI89 AI NOMAD — Global Manufacturing Design Brief v1.0

**Document status:** Preliminary engineering design brief — requirements and candidate trade studies only  
**Revision date:** 22 November 2026  
**Manufacturing intent:** Transferable design for qualified manufacturing partners in multiple countries  
**Important:** This is not a released production specification, approved BOM, CAD drawing set, certification or proof of tested performance.

## 1. Product identity and scope

Premium upright suitcase-style AI companion and personal-safety assistant with a lockable belongings compartment, onboard cameras/AI and four powered wheels underneath. It is not a quadruped or physical-intervention device.

**Current evidence status:** Concept and early software foundations; no completed physical product, integrated sensor suite, validated rolling performance or weather protection is established; no airline/carry-on compliance is claimed.

## 2. Product envelope and dimensions

Proposed external envelope: height 45–50 cm, width 32–35 cm and depth 23–27 cm, wheels included and handle stowed. Proposed empty robot mass: 6 kg primary engineering target, 5 kg stretch target, with a preferred practical range of 6–7 kg. Recommended belongings load 3–4 kg (provisional); maximum belongings payload 5 kg (proposed); maximum operating mass 11 kg at the 6 kg primary empty target. All are proposed, unmeasured targets. Usable storage volume, wheelbase, wheel size, centre of gravity and rolling resistance remain TBD. These are targets only, not measured prototype data.

All released drawings shall use SI units (mm, kg, N, N·m, °C) and identify datums, tolerances, revision, material, finish, drawing scale and inspection method. Dimension values must be derived from approved requirements, CAD, human-factors data, structural analysis and verification—not copied from concept images.

## 3. Candidate materials — not an approved material list

Candidate study only: PC/ABS or impact-modified polycarbonate shell; aluminium alloy telescopic handle tubes; reinforced polymer or aluminium wheel carriers; replaceable PU/TPE caster treads; stainless fasteners; EPDM seals and abrasion-resistant textile/trim where required. Exact grade and wall thickness require impact, creep, UV, abrasion and chemical testing.

For every final material, the controlled manufacturing package must specify the exact standard and grade, temper/heat treatment where applicable, thickness/section, coating/finish, supplier traceability, certificate requirements, joining process and acceptance criteria. Candidate families above are for engineering trade studies only. No material grade is released for procurement.

## 4. Component architecture — no parts selected

Suitcase-style shell/frame; owner-controlled lock and positive compartment latch; four powered wheel modules; wheel bearings; onboard AI compute and cameras; battery+BMS; charging interface; physical power/stop controls; local status display/audio/haptic indicators if justified; cable harness and service panels. Exact propulsion architecture and all electronics remain TBD.

For each selected component, the BOM must include: PUI89 part number; description; function; quantity; approved manufacturer and exact model; revision; critical ratings; interface/connector; operating and storage limits; country of manufacture; origin evidence; licence/provenance where relevant; approved alternatives; lifecycle status; inspection criteria; and verification record. Do not substitute a component based on name or appearance alone.

## 5. Global human factors and usability

Must remain easy to lift, manoeuvre, store and service. Assess the compact user-handling interface, threshold handling, tip resistance, wheel durability, impact protection, pinch protection and safe manual recovery. Essential handling and stop functions must work without an app/cloud.

Use representative anthropometric datasets for intended markets and validate with users of different body sizes, ages, abilities, clothing and protective equipment. Provide clear physical controls, readable alerts, accessible service points and local-language/operator documentation where needed. Do not claim universal fit; document the tested user population and limitations.

### 5.1 Discreet public-space form and behaviour

- The canonical exterior is a premium upright suitcase-style companion with a lockable private storage compartment, four powered wheels and discreet onboard perception—not a quadruped, weapon or physical-confrontation bodyguard.
- Use exactly four small integrated wheels. Wheel geometry, drive architecture and the compact user-handling interface remain subject to engineering review.
- Deep Navy is the primary exterior direction, with restrained Electric Cyan accents. Avoid excessive glow, conspicuous light bars, exposed mechanical limbs, face-like displays or aggressive security styling.
- Use recessed, function-led sensor apertures within the compact upright enclosure; avoid paired eye-like lights or a face-like front panel. Preserve required fields of view, serviceability, owner awareness and safety visibility.
- Target smooth, quiet, predictable movement and unobtrusive owner accompaniment. These are human-factors objectives requiring acoustic, motion, stability and user studies; they are not current performance claims.
- An understated public-space appearance must not conceal safety-critical status, bypass venue/security rules or mislead the owner or bystanders where disclosure is required.
- Evaluate manual handling, wheel noise, turning behaviour, approach distance, stopping behaviour, visual salience and perceived comfort in representative user studies before making usability claims.

## 6. Extreme-environment design strategy

PUI89's programme-level study envelope is -50°C to +60°C. This is a design objective, not a blanket operating rating. Each subsystem must have separate operating, storage, transport, charging and survival limits.

Required design reviews:
- Cold start, cold soak, low-temperature seals, lubricants, cables, displays and connector behaviour.
- High-temperature heat soak, solar loading, electronics/actuator derating and thermal runaway prevention.
- Thermal cycling, condensation, humidity and freeze/thaw.
- Dust/sand ingress, abrasion and filter/service intervals.
- Rain/water exposure, drainage, pressure equalisation and corrosion.
- Salt/corrosion exposure where the mission warrants it.
- Vibration, shock, drop and transport loads appropriate to the product.
- Battery-specific charge/discharge limits, preconditioning/heating/cooling and safe shutdown.

Select IP ratings and environmental test severities per product risk and use case. An IP rating does not prove resistance to immersion, salt, chemicals, pressure washing or extreme temperature unless those conditions are separately covered.

## 7. Design for manufacturing, assembly and service

- Prefer common metric fasteners and documented torque/locking methods.
- Use datum-based drawings, GD&T where needed, and inspectable tolerances.
- Design modular subassemblies with replaceable wear parts and accessible connectors.
- Avoid single-source/custom components unless justified and approved.
- Define process capability, special processes, operator qualification and inspection points.
- Provide assembly sequence, fixtures, calibration, firmware loading and end-of-line tests.
- Provide repair instructions, diagnostic access, spare-parts list and safe battery/service procedures.
- Validate interchangeable parts and alternate suppliers before release; form/fit alone is insufficient.

## 8. Global manufacturing transfer package

A qualified manufacturing site must receive the controlled, revision-matched package:
1. Approved 3D CAD and neutral STEP export.
2. Dimensioned 2D PDF and DXF drawings.
3. Released BOM and approved-source/alternative register.
4. Exact material and process specifications.
5. Assembly work instructions and special-tool/fixture list.
6. Wiring diagrams, connector pinouts and software/firmware release identifiers.
7. Inspection plan, gauges, calibration and acceptance criteria.
8. End-of-line functional and safety test procedures.
9. Packaging, transport and storage requirements.
10. Maintenance, repair and spare-parts documentation.
11. Non-conformance, deviation and engineering-change process.
12. First-article inspection and manufacturing-site qualification records.

A second-country factory must complete first-article inspection and process validation before production approval. A transferred drawing set alone does not establish manufacturing equivalence.

## 9. Quality, safety and compliance

Create a product-specific compliance matrix for each destination country and exact product classification. Identify applicable legislation, standards, test laboratories, certification/approval route, importer/manufacturer obligations, language/label requirements and change-control duties. EU, US and Japan requirements are not interchangeable.

Quality records must be traceable by part, lot, serial number, software version, calibration status, inspection result and release approval. Do not publish or mark CE/FCC/PSE/UL/ISO/NASA compliance unless the relevant scope and evidence support the exact claim.

## 10. Required engineering release gates

| Gate | Required evidence |
|---|---|
| G1 Requirements | Approved users, mission, operating envelope, measurable requirements |
| G2 Preliminary design | Architecture, packaging, anthropometry, material/component trade studies |
| G3 Detailed design | Released CAD/drawings, calculations, interfaces, draft BOM and risk controls |
| G4 Prototype | Build record, configuration baseline, inspection and bench tests |
| G5 Verification | Requirements-linked test procedures, measured results and resolved failures |
| G6 Manufacturing validation | First-article inspection, process capability, supplier/site qualification |
| G7 Market release | Applicable conformity assessment, technical file, labels, manuals and release approval |

## 11. Open decisions register

Every unresolved dimension, tolerance, material grade, component model, supplier, power rating, battery limit, environmental rating, payload, performance value and acceptance threshold must remain **TBD / OPEN** with an owner and closure evidence. Do not fill gaps with invented values.

## 12. Evidence and configuration rules

Use four distinct labels: **Proposed**, **Specified**, **Tested**, and **Verified**. A design target is not a measured result. A simulation is not physical validation. A component datasheet is not system qualification. Preserve test failures and engineering evidence in controlled internal records; publish only approved summaries.

**PUI89 objective:** a competent engineer in another country can understand the product, identify every open decision, reproduce the approved configuration, build it using qualified processes, inspect it against explicit criteria and maintain it without relying on undocumented founder knowledge.


## Mandatory manufacturing handoff control

This brief must be used together with the [PUI89 Global Manufacturing Handoff System v1.0](PUI89_GLOBAL_MANUFACTURING_HANDOFF_SYSTEM_V1.0.md). That system defines the mandatory part/BOM fields, material and process definitions, interface controls, work instructions, inspection and acceptance records, stop-work/TQ/NCR rules, substitution approval, traceability, factory qualification and release authority. If a required value or acceptance criterion is missing, mark it **TBD / NOT RELEASED**; do not guess or procure/build against an assumption.


## Belongings payload, mass and load safety — proposed

- Empty complete robot target: **6 kg primary engineering target** (5 kg stretch target; preferred practical range 6–7 kg), including battery, four powered wheels, shell, compute, cameras, wiring and installed hardware. These are aggressive proposed targets, not measured assembly weights.
- Everyday belongings guidance: **3–4 kg**.
- Maximum belongings payload target: **5 kg**.
- Maximum operating mass target: **11 kg** at the 6 kg primary empty target plus 5 kg proposed payload; derived and not tested.
- External envelope target: **45–50 cm H × 32–35 cm W × 23–27 cm D**.
- Provide an owner-controlled lock, positive latch, retained organizer, secure pockets, load restraint and separation between the belongings compartment and battery/power electronics.
- Keep dense contents low and near the chassis centre; define a permitted centre-of-gravity envelope and reject unsafe load distributions.
- A load sensor and overload warning are proposed only. Calibrate against traceable test masses; if overload is detected or load sensing is unavailable, inhibit autonomous following pending owner inspection.
- No hazardous, illegal, leaking, flammable, pressurised or unrestrained sharp items. Venue and transport rules remain applicable; no airline carry-on compliance is claimed.
- Verify empty mass, 0–5 kg payload, uneven/shifted loads, static/dynamic stability, braking, turning, power loss, wheel traction, battery endurance and compartment retention before publishing capability claims.

All values are proposed design targets, not a measured BOM, prototype result or validated payload rating. The detailed acceptance sequence is in [NOMAD Compact Layout & Mass Budget](NOMAD_COMPACT_LAYOUT_AND_MASS_BUDGET.md).
