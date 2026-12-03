# PUI89 AI Factory Integration — AI NOMAD

**Integration state:** Proposed integration contract; no dataset/model is approved by this file.

## Product workcell
Compact four-wheel mobile assistant. Preserve the four-wheel, suitcase-like outdoor platform concept; do not substitute a quadruped, bodyguard or carry-on product.

## Required data contract
- RGB and metric depth; odometry/IMU where available; record sensor calibration and synchronization.
- Scenes: sidewalks, curbs, ramps, steps, uneven ground, wet surfaces, gravel, obstacles and pedestrian shared spaces.
- Record camera height, wheel height/geometry, obstacle dimensions, slope, surface type, wetness, speed and traversability label.
- Mark platform identity and domain gap; indoor handheld RGB-D or simulation is not outdoor NOMAD validation.

## AI Factory intake
Use PUI89-MOS factory/schemas/resource_manifest.schema.json and the central register at research/resource-acquisition/pui89-huggingface-resource-acquisition-register-2026-12-03.md.

Pipeline: origin/rights gate → pinned local acquisition → hashes → RGB-D/odometry QA → geometry-aware labels → site/route/session grouped split → baseline → intended-platform tests.

## Candidate model roles
Obstacle detection, semantic segmentation, metric depth, traversability estimation and localization. Any route-planning/control integration requires separate safety and hardware review.

## Acceptance evidence
Per-class obstacle metrics; curb/ramp/step detection by size and distance; depth MAE; traversability confusion matrix; localization error; false stops/hour; uncertainty and sensor-dropout behavior; latency, power and offline operation.

## PUI89 gates
Non-Chinese origin/control and commercial rights; free local data; immutable revisions and hashes; source-group split isolation. HOLD/REJECT cannot train. No paid services, Actions, deployment or autonomous capability claims without evidence.
