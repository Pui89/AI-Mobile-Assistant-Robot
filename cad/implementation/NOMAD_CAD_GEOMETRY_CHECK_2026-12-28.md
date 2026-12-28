# NOMAD Series 01 — CAD Geometry Check

**Date:** 2026-12-28. **Status:** LIMITED GEOMETRY CHECK PASS / NOT FOR MANUFACTURE.

OpenSCAD CLI 2021.01 exported an STL from a local geometry-equivalent working copy of the checked-in SCAD design. Trimesh loaded the STL and confirmed a watertight mesh. The measured overall bounds were **350 × 250 × 550 mm**, matching the stated outer envelope. Six disconnected mesh islands were detected; this is not a physical part count.

The checked-in source was not byte-for-byte checked out in the test container because outbound network access was unavailable. Exact-commit rerun remains open.

Not verified: cargo net usable volume, wheel clearance, wheel attachment, handle strength/fatigue, stability, mass, motor/drive topology, braking, sensor performance, RF, thermal, ingress, manufacturing tolerances or safety. The internal cargo volume is a gross placeholder and must be reduced by wheel/handle/drive/electronics intrusions before claiming 35–40 L usable capacity.

Disposition: concept only; no manufacturing release or supplier selection.