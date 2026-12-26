# AI NOMAD — CAD Implementation Track

**Status:** ARCHITECTURE BASELINE DOCUMENTED; component geometry and manufacturing release NOT YET VERIFIED.

AI NOMAD here means the existing four-wheel luggage assistant. “AI NOMAD 2027” is not a PUI89 product or project and is excluded.

## CAD toolchain
- FreeCAD: master parametric mechanical assembly and drawings.
- KiCad: electrical/PCB design when circuits are defined.
- CadQuery: scripted geometry checks and STEP exchange validation.
- ROS 2 + URDF/Xacro + Gazebo: mobility simulation after dimensions, mass and inertia are approved.
- Blender: visualization only.

## Product-specific CAD breakdown
1. Luggage-compatible structural base and load-bearing frame.
2. Four-wheel mobility architecture, wheel modules and ground clearance.
3. Drive motors, transmission, braking and steering arrangement — topology TBD.
4. Thermal-management subsystem for mobile compute and battery.
5. Battery enclosure, BMS, power distribution and charging interface.
6. Compute, sensors and user-interface mounting architecture.
7. Harnesses, connectors, strain relief and protective routing.
8. Luggage attachment/retention interfaces, guards, covers and service access.

## Mandatory CAD/BOM linkage
Every physical instance must map to one unique Part ID, one BOM line and one assembly-register row. Record material/grade, process, tolerances, finish, mass source, exact manufacturer/MPN for bought-out parts, origin, manufacturing site, and evidence. Repeated instances must be counted separately from unique part definitions.

## Release gates
- No invented luggage dimensions, load rating, speed, range, turning radius, thermal limits or autonomy claims.
- Unknown component, quantity, material, tolerance, origin or supplier = HOLD.
- China-origin hardware, sensors, compute, components and manufacturing inputs are prohibited under PUI89 policy; unknown origin = HOLD.
- Require tip/stability, braking, obstacle, pinch/crush, battery, thermal and cybersecurity reviews.
- Export native FreeCAD, STEP AP242 where supported, 2D PDF/DXF, BOM, assembly register, electrical package and SHA-256 manifest from one controlled revision.

## Current implementation boundary
This track concerns the existing luggage assistant only. It does not establish complete mechanical geometry, selected hardware, verified load capacity, physical prototype or manufacturing-ready drawings. Geometry starts only from approved dimensions and evidence.
