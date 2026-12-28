# PUI89 SHIELD — Six Active Product Implementation Matrix

**Portfolio scope:** Exactly six active PUI89 products. Shared AI Core is a cross-product infrastructure layer, not a seventh product. Flood Rescue AI, Multimodal Screening AI, and generic AI Robot Car / AI Robot Motorcycle entries are not active products and must not appear as product rows.

**Status legend:** `POLICY_DEFINED` means requirements are documented; `SOFTWARE_REFERENCE` means dependency-free reference logic and tests exist; `NOT_VERIFIED` means the implementation or evidence has not been verified. None of these statuses establishes physical validation.

## Shared requirements

- Reuse the governed `Observation`, `WorldState`, `ActionProposal`, and `FailureReport` contracts from PUI89 Shared AI Core only after version and compatibility checks.
- Preserve source provenance, timestamps, uncertainty, conflicting/missing input, calibration and sensor-health status.
- Keep AI/model outputs advisory; no direct actuator command or autonomous safety override.
- Missing, stale, invalid or conflicting evidence must degrade to a product-defined safe/hold state.
- Require human approval for consequential physical actions and explicit human reset after latched safety faults.
- Define product-specific operating domains, hazard limits, safe states, emergency stops, recovery and maintenance.
- Software tests, synthetic simulations, component tests and physical validation are separate evidence classes.

## Product-by-product hazard and response matrix

| Active product | Principal hazard focus | Required safe-state / test focus | Current evidence interpretation |
|---|---|---|---|
| **AI HOME** — `AI-Home-Safety-Robot` | Indoor collision, stairs/edges, children/pets, wheel pinch, battery/thermal/electrical faults, sensor uncertainty, privacy and network loss | Four-wheel indoor stop/hold behaviour; independent physical E-stop and motor inhibit; edge protection not solely software; physical camera shutter/capture inhibit; no face identification; no control of locks, breakers, valves, appliances or certified alarms | Software reference tests exist; full suite and physical hardware validation not established |
| **AI NOMAD** — `AI-Mobile-Assistant-Robot` | Pedestrian/obstacle intrusion, corridor clearance, owner-session/track uncertainty, localization/sensor loss, actuator mismatch, watchdog, E-stop and low battery | Stop/yield on uncertainty; latch critical faults; human-acknowledged reset; manual mode has no assist command; test side-by-side and luggage handling as separate capabilities | 81 tests + 13 subtests and deterministic side-by-side simulation reported passing; physics, perception and physical tests not established |
| **Sentinel** — `PUI89-All-Terrain-Inspection-Robot` | Terrain/traction, slope and rollover, water ingress, obstacle and human proximity, sensor disagreement, localization, communications, battery and thermal faults | Terrain-specific mobility limits; conservative stop/hold; water/ingress and recovery constraints; evidence-backed sensor health; no field capability claim without tests | 453 Python tests passed in inspected CI job; three-version matrix reported successful; package metadata identity correction is on a separate unverified branch |
| **PUI89 AI Global SUV** — `PUI89-AI-Global-SUV` | HEV energy and thermal management, braking/vehicle control boundary, flood/water exposure, traction, driver override, sensor uncertainty and battery faults | Petrol-primary Full HEV remains driver-controlled; AI advisory only; unknown water means do not enter; no wading/passability certificate from simulation; preserve independent vehicle safety systems | 78 software tests and synthetic engineering checks reported passing; no vehicle/road/flood validation |
| **AI Step-Through Scooter** — `AI-Step-Through-Scooter` | Road-surface uncertainty, traction, visibility, obstacles, rider stability, braking, weather, battery and sensor faults | Unknown surface never normal; advisory-only output; no throttle/brake/steering/ignition commands; rider control and independent safety systems remain authoritative | 17 software tests reported passing; no physical scooter, road or rider validation |
| **Coconut Harvest AI** — `Coconut-Harvest-AI` | Boom/reach stability, falling fruit/load, cutter and pinch/jam, worker/animal exclusion zone, collision, force/speed/height, terrain, wind/rain, power and thermal faults | Inhibit hazardous action on uncertainty; physical E-stop and independent load/boom restraint; collision/exclusion-zone evidence; safe manual recovery; reach claims must be validated at the actual configuration | Latest full test workflow blocked at dependency installation; G1 safety and dataset-gate test sources exist but no current full-suite pass verified |

## Cross-product validation layers

1. **Contract and unit tests:** schema, invalid inputs, missing/stale/conflicting evidence, fail-closed state, authority and reset rules.
2. **Integration tests:** each product's adapters, model/sensor interfaces, Shared AI Core mapping, offline mode, privacy and update/recovery boundaries.
3. **Synthetic simulation:** product-specific hazard scenarios, fixed seeds where applicable, expected outputs, deterministic replay and evidence manifests.
4. **Component bench tests:** calibrated instruments, approved procedures and recorded limits; no hazardous test without an approved safe facility.
5. **Assembled prototype / vehicle / field validation:** separately authorised, supervised, risk-assessed and independently reviewed where required.

For every scenario record scenario ID, active product, hazard, initial state, injected fault, expected result, actual result, evidence refs, software/configuration version, seed, limitations, reviewer and retest disposition.

## Prohibited portfolio drift

The following are not active product rows and must not be reintroduced into six-product coverage:
- Extreme Flood Rescue AI / Flood Rescue AI
- Multimodal Narcotics Screening AI
- Generic AI Robot Car
- Generic AI Robot Motorcycle
- “AI NOMAD 2027” as a product name

The active vehicle product is **PUI89 AI Global SUV**; the active two-wheel product is **AI Step-Through Scooter**. The active mobile assistant is **AI NOMAD** within the AI-Mobile-Assistant-Robot repository.

## Release interpretation

Passing a software test suite does not establish model accuracy, mechanical integrity, electrical safety, functional safety, environmental resistance, regulatory conformity, commercial readiness or safe unattended operation. Missing evidence remains `NOT_VERIFIED` / `HOLD`.
