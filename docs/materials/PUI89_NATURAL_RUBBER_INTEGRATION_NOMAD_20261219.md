# PUI89 AI NOMAD — Natural Rubber Integration
**Status:** DOCUMENTED / PROPOSED. No material formulation, suitcase prototype or impact test is validated.

## Existing research-topic alignment
- **N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data:** layered cushioning changes transmitted IMU/contact signals and must be modelled.
- **N02:** status conflict exists between available repository documentation and the latest topic evidence. Do not create a replacement title, reactivate a retired topic or implement an N02-specific study until the canonical registry is reconciled.

## Candidate protection architecture
- Firmer outer natural-rubber protective layer.
- Softer natural-latex cushioning layer around a mechanically isolated electronics tray.
- Replaceable interfaces and controlled clearances.
This is a design candidate, not a validated formulation or fire-safe material system.

## Required experiments
- Instrumented luggage surrogate with known payload mass, centre of gravity, orientation and impact input.
- Compare no-pad, single-layer NR and multilayer NR/latex configurations at matched mass/geometry where possible.
- Measure input/transmitted acceleration, angular velocity, contact force where independently measured, enclosure deformation, temperature, sensor saturation and recovery.
- Vary payload, orientation, impact direction, layer thickness/stiffness, preload, temperature and ageing.
- Derive event labels from fixture/simulator state and deterministic event rules. Do not use model predictions as ground truth.

## AI boundaries
N01 reconstructs ordered handling events, not merely impact magnitude or payload mass. Do not interpret a damped sensor signal as proof that no impact occurred. Include material-state covariates, transfer response, asynchronous timestamps, sensor faults and calibrated abstention. Existing patent-overlap review remains a separate novelty gate.

## Metrics
Event macro-F1, sequence edit distance, event timing error, impact severity error, calibration, abstention, transmitted peak acceleration, transmissibility, mass and thermal response.

## Gates
Composition/provenance → specimen tests → instrumented luggage fixture → synthetic/physical separation → N01 baselines → claim-level patent chart → independent validation. No N02 scope is assumed.
