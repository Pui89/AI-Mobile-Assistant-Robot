# AI NOMAD (existing luggage assistant) — Production CAD Engineering Baseline v1.1

**Configuration ID:** NOM-CAD-BASELINE-2026-12-26  
**Maturity:** Engineering baseline implemented; complete component geometry and production release NOT YET VERIFIED.

## 1. Product scope
Existing upright suitcase-form four-wheel mobile assistant with retractable handle. Not AI NOMAD 2027 and not a robot dog. Dimensions, mass, payload and drive topology remain TBD.

## 2. CAD authority
- FreeCAD native `.FCStd` is the mechanical master; linked dependencies and revision must be retained.
- STEP AP242 is an exchange derivative generated from the same reviewed revision, not the master.
- CadQuery supports repeatable parametric geometry, batch STEP checks and geometry validation.
- KiCad owns schematics/PCB where relevant; its BOM and harness IDs reconcile to the system BOM.
- ROS 2 / URDF / Xacro / Gazebo are used only where applicable and only after mass, inertia, joints, limits and contact parameters are evidenced.
- Blender is visualization only, not dimensional authority.

## 3. Product-specific subassembly architecture
| Subassembly ID | Subassembly | Geometry / dimension evidence | Status |
|---|---|---|---|
| NOM-100 | Upright luggage body and frame | TBD | HOLD |
| NOM-200 | Four-wheel base and wheel modules | TBD | HOLD |
| NOM-300 | Drive, steering and braking | TBD | HOLD |
| NOM-400 | Retractable handle and retention | TBD | HOLD |
| NOM-500 | Battery and power distribution | TBD | HOLD |
| NOM-600 | Compute, sensors and thermal | TBD | HOLD |
| NOM-700 | Storage, harness and service covers | TBD | HOLD |

## 4. Design-input closure register
| Input ID | Required input | Closure evidence | Status |
|---|---|---|---|
| NOM-IN-001 | Silhouette | Upright suitcase, four integrated wheels, retractable handle / Product definition | SPECIFIED |
| NOM-IN-002 | Dimensions | Body width, depth, height, handle extension / Approved drawing | OPEN |
| NOM-IN-003 | Mass/payload | Complete mass, luggage payload and CoG / Mass budget + stability analysis | OPEN |
| NOM-IN-004 | Mobility | Wheel arrangement, steering, drive and braking / Trade study + test | OPEN |
| NOM-IN-005 | Handling safety | Static/dynamic stability, handle loads, operating limits / Analysis + physical test | OPEN |
| NOM-IN-006 | Battery/thermal | Pack, BMS, charging, runtime, cooling / Datasheets + analysis | OPEN |
| NOM-IN-007 | Sensor coverage | Obstacle awareness, blind spots, calibration, privacy / Datasheets + coverage study | OPEN |

## 5. Part/BOM/assembly instance rules
Every unique physical part receives one permanent Part ID. Every installed occurrence receives a unique instance ID, parent assembly, quantity, orientation, installation location, fastener group, tool access and removal path. Include every fastener, washer, nut, insert, bearing, seal, adhesive, connector, wire, cable, fuse, label, cover and purchased module. Distinguish unique part definitions from repeated installed instances. Unknown part, quantity, MPN, material, tolerance, mass or geometry remains TBD / HOLD.

## 6. Manufacturing traceability
Each item requires material/grade, density source, manufacturing process, tolerance, finish, critical-to-quality features, inspection method, mass evidence, manufacturer and exact MPN for bought-out parts, country of origin, manufacturing site, ownership/control screening and evidence link. China-origin hardware, sensors, compute, components, equipment and manufacturing inputs are excluded under PUI89 policy; unknown origin remains HOLD.

## 7. Mandatory CAD release gates
| Gate | Evidence required | Status |
|---|---|---|
| G0 Scope and ODD | Product boundary, users, operating domain, exclusions | DOCUMENTED / verify |
| G1 Requirements | Unique IDs, measurable limits, units, acceptance criteria | HOLD |
| G2 Geometry | Approved datums, coordinate frames, dimensions, interfaces, tolerances | HOLD |
| G3 Complete BOM | Every CAD instance reconciled to part definition and BOM | HOLD |
| G4 Materials/process | Approved grades, processes, finishes, tolerances, inspection | HOLD |
| G5 Origin/rights | Origin, manufacturing site, ownership, licence/provenance | HOLD |
| G6 Analysis | Structural, fatigue, stability, thermal, electrical, kinematic analyses as applicable | HOLD |
| G7 Safety/security | Hazard analysis, safe states, guards, E-stop, cybersecurity | HOLD |
| G8 Simulation | Reproducible model, evidenced parameters, boundary conditions | HOLD |
| G9 Drawings/assembly | 2D drawings, exploded views, assembly/service/inspection instructions | HOLD |
| G10 Prototype | Controlled build record and as-built configuration | NOT YET VERIFIED |
| G11 Verification | Procedures, calibrated instruments, raw results, failures/CAPA | NOT YET VERIFIED |
| G12 Validation/compliance | Intended-use validation, regulatory review, independent sign-off | NOT YET VERIFIED |
| G13 Production release | Complete package, qualified suppliers, process controls, change control | NOT YET VERIFIED |

## 8. Required production handoff
Native CAD and linked files; STEP AP242; dimensioned PDF/DXF drawings; exploded assembly; complete BOM and instance register; schematics/PCB/harness/pinouts as applicable; material and process specs; inspection plan; analysis and safety reports; assembly, commissioning, maintenance and service instructions; test and validation records; deviations/CAPA; SHA-256 manifest. All must share a compatible approved configuration revision.

**Release decision: STOP / HOLD.** This baseline is an engineering control and architecture implementation, not a claim of complete CAD, validated product, qualified supplier, certified design or manufacturing readiness.