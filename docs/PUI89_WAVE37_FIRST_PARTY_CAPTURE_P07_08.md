# Wave 37 — NOMAD first-party capture shot list (P07/P08)

**Four-wheel mobile assistant. Planned only; no prototype test is claimed.**

## P07 route perception
- If a working unit is available, capture forward and wheel views on safe indoor/outdoor routes: smooth floor, textured floor, gentle ramp, threshold and curb-like obstacle only within safe capability.
- Annotate obstacle boxes/masks, free-space, route geometry, clearance and operator interventions.
- Record wheel odometry and depth only if already supported.

## P08 wheel-terrain interaction
- Capture wheel-ground contact with synchronized wheel speed, body speed, IMU and odometry.
- Label surface type, contact state and slip ratio from measured signals; do not infer numeric slip from video alone.
- Group by unit/surface/run; adjacent frames remain in one split.
