# AI NOMAD (existing luggage assistant) — CAD Release Gate Checklist

All gates are mandatory. A missing record is **NOT VERIFIED** and blocks release.

| Gate | Required evidence | Current status |
|---|---|---|
| G0 Product scope | Approved product boundary, intended users, operating domain and exclusions | DOCUMENTED / verify approval |
| G1 Requirements | Unique IDs, measurable limits, units, acceptance criteria and source | HOLD |
| G2 Geometry | Dimensioned datums, coordinate frames, interfaces, tolerances and controlled CAD | HOLD |
| G3 Parts and BOM | Complete part definitions, instance quantities, exact MPNs and BOM reconciliation | HOLD |
| G4 Materials/process | Material grades, process, finish, tolerances and inspection characteristics | HOLD |
| G5 Origin and rights | Country of origin, manufacturing site, ownership/control, licence and provenance evidence | HOLD |
| G6 Engineering analysis | Loads, strength, fatigue, stability, thermal, electrical, kinematic and uncertainty analyses as applicable | HOLD |
| G7 Safety/security | Hazard analysis, safe states, guards, emergency stop, cybersecurity and misuse review | HOLD |
| G8 Simulation | Reproducible model, validated parameters, boundary conditions and limitations | HOLD |
| G9 Drawings and assembly | 2D drawings, exploded views, work instructions, tool access, service and inspection plans | HOLD |
| G10 Prototype | Controlled build record, serial/configuration identity and as-built deviations | NOT YET VERIFIED |
| G11 Verification | Test procedures, calibrated instruments, raw results, failures and corrective actions | NOT YET VERIFIED |
| G12 Validation/compliance | Intended-use validation, applicable regulatory assessment and independent sign-off | NOT YET VERIFIED |
| G13 Production release | Complete controlled package, supplier qualification, process controls and change control | NOT YET VERIFIED |

## Mandatory release package
- Native FreeCAD master and linked dependencies (where mechanical CAD applies).
- STEP AP242 exports from the same approved revision.
- 2D PDF and editable DXF drawings with datums, dimensions, tolerances and revision.
- Exploded assembly with balloon IDs and complete assembly instance register.
- Master BOM reconciled to every CAD instance and electrical/harness item.
- Schematics, PCB, wiring/harness drawings and pinouts where applicable.
- Material/process specifications, inspection plan and acceptance criteria.
- Structural, thermal, electrical, stability, kinematic and safety reports as applicable.
- Assembly, commissioning, maintenance and service instructions.
- Test/validation evidence, deviation register and SHA-256 manifest.

**Release decision:** STOP / HOLD until every applicable gate is closed by evidence and approved review. No manufacturing or purchasing instruction is created by this checklist.
