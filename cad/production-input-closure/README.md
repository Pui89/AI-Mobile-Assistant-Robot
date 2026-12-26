# AI NOMAD — CAD input closure v0.1

**Architecture:** Existing upright four-wheel luggage assistant with retractable handle; not a quadruped or bodyguard.

## Controlled subsystem breakdown
- NOM-100 Upright frame and luggage enclosure
- NOM-200 Four-wheel layout, steering and drive interfaces
- NOM-300 Retractable handle and user interface
- NOM-400 Battery, BMS and power protection
- NOM-500 Compute, thermal and sensing
- NOM-600 Luggage volume, access panels and load restraint
- NOM-700 Harness, brakes, guards and service access

## Input closure
See `CAD_INPUT_CLOSURE_REGISTER.csv`. Each row remains HOLD until approved requirements, source datasheets, controlled drawings, calculations or test evidence are attached and reviewed. Run `python validate_cad_inputs.py` to audit closure status.

## Mandatory CAD authority and release controls
- Native FreeCAD `.FCStd` master; STEP AP242 is a derivative from the same approved revision.
- CadQuery may support repeatable parametric parts and geometry checks; KiCad owns PCB/schematic outputs where relevant; ROS 2/URDF/Gazebo only where supported by evidenced mass, inertia, joints and limits. Blender is visualization only.
- Every unique part definition has a stable Part ID; every installed occurrence has a unique instance ID. Reconcile CAD, BOM, assembly register, drawings, wiring and work instructions.
- Record exact manufacturer/MPN, material grade, process, tolerance, finish, mass source, country of origin, manufacturing site, ownership/control screen and evidence for every purchased/manufactured item.
- Exclude China-origin hardware, sensors, compute, components, equipment and manufacturing inputs under PUI89 policy. Unknown origin or ownership = HOLD.
- No dimensions, loads, part quantities, ratings, supplier origins or compliance claims may be invented. Missing values stay TBD/HOLD.
- Gate sequence: requirements/ODD → interfaces/datums → part geometry → assembly/BOM → materials/origin → analysis/safety → drawings/work instructions → prototype → verification/validation → production release.

## Product-specific guardrail
Do not substitute AI NOMAD 2027 or redesign it as a quadruped. Product dimensions, wheel topology and payload remain TBD unless controlled source evidence exists.

## Status
This increment adds a structured input-closure register and a deterministic gate script only. It does not create or validate product geometry, component selection, a complete BOM, manufacturing drawings, physical prototype or production readiness. Current release decision: **STOP / HOLD**.
