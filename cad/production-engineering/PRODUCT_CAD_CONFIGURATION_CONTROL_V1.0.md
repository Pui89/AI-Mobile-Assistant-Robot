# AI NOMAD (existing luggage assistant) — Product CAD Configuration Control v1.0

**Configuration:** NOM-CAD-BASELINE-2026-12-26  
**Status:** IMPLEMENTATION BASELINE; component geometry and production release NOT YET VERIFIED.

## Product boundary
Existing upright suitcase-form four-wheel mobile assistant with retractable handle. Not AI NOMAD 2027; not a robot dog. Dimensions, mass, payload and drive topology remain TBD.

## CAD authority and file structure
- Native FreeCAD `.FCStd` is the mechanical master when a native model is available and validated.
- STEP AP242 is a controlled exchange derivative, never the sole design authority.
- CadQuery is used for scripted parametric geometry, repeatable STEP import/export and geometry checks.
- KiCad is the electrical/PCB authority where circuits exist; its BOM and harness IDs must reconcile with the mechanical system BOM.
- ROS 2 / URDF / Xacro / Gazebo are used only where relevant and only after mass, inertia, joints, limits and contact parameters have evidence.
- Blender is visualization only, not dimensional authority.

## Configuration identity
Every released file must identify product code, configuration, revision, units, coordinate system, author, reviewer, source requirements, and SHA-256. CAD, STEP, drawing, BOM, assembly register, harness and test procedure must refer to one compatible revision.

## Part and instance rules
- Every unique manufactured or purchased part has one permanent Part ID.
- Every installed occurrence has a unique instance ID and parent assembly.
- Repeated parts have one part definition but an explicit quantity and one register row per instance.
- Fasteners, washers, nuts, inserts, bearings, seals, adhesives, connectors, wires, cables, fuses, labels, covers and purchased modules are included.
- No guessed dimensions, MPNs, materials, tolerances, torque values, masses or quantities.
- Unknown data is TBD / HOLD, not silently omitted.

## Manufacturing traceability
For each part capture material/grade, process, tolerance, finish, critical-to-quality features, inspection method, mass source, manufacturer and exact MPN (if bought), country of origin, manufacturing site, ownership/control screening and evidence link. PUI89 excludes China-origin hardware, components, equipment and manufacturing inputs; unknown origin remains HOLD.

## Release authority
No manufacturing release until requirements are frozen, CAD is reviewed, interference/clearance/tolerance analysis is complete, structural and safety analyses are reviewed, supplier data and origin pass, drawings and BOM reconcile, assembly/service review passes, inspection plans exist, and prototype tests validate the intended operating envelope.

A CAD baseline is not a manufactured product. A successful geometry check is not proof of fit, strength, safety, compliance or production readiness.
