# AI NOMAD — Research & Validation Matrix

**Status:** Proposed planning document. No prototype, dataset, model, simulation result or performance claim is implied.

## 1. Purpose and evidence rules

Translate the AI NOMAD research direction into measurable, repeatable experiments. Freeze the test protocol, hardware configuration, software commit, dataset version, environmental conditions and pass/fail criteria before each formal run.

Use status labels consistently:
- **PROPOSED** — idea or target; not implemented.
- **SPECIFIED** — requirements and protocol documented.
- **IMPLEMENTED** — built or configured; not necessarily tested.
- **TESTED** — a recorded test was run; report the actual result.
- **VALIDATED** — predefined acceptance criteria were met across the required repeat runs and conditions.
- **NOT YET VERIFIED** — evidence is missing, incomplete or insufficient.

Never convert a simulation result, literature result, dataset benchmark or concept render into a claim about a physical NOMAD prototype.

## 2. Research work packages and measurable evidence

| Work package | Research question | Measurements to record | Minimum evidence package |
|---|---|---|---|
| Upright stability and load mechanics | How do payload position, handle forces and floor slope affect tipping margin? | Total mass, payload mass/position, centre-of-gravity estimate, support polygon, tilt angle, handle force, tip events | Dimensioned CAD, load cases, calculation assumptions, calibrated test setup, video and raw measurements |
| Four-wheel mobility | Which feasible drive/steer arrangement gives controllable motion without excessive wheel scrub or vibration? | Wheel geometry, turning radius, path error, wheel slip, current, vibration, threshold height, floor marks | Kinematic model, selected wheel specification, repeatable route, synchronized command/odometry/video logs |
| Human-aware assistance | Can the system maintain a safe, predictable relationship to an explicitly authorized user? | Following-distance error, lateral offset, speed, stop latency, missed detections, false follows, manual takeover events | Consent-based protocol, varied walking routes/speeds, annotated video, safety observer log |
| 360-degree perception and blind zones | Which parts of the environment are not observable from the chosen sensor positions? | Angular coverage, blind-zone area/volume, detection recall by sector, range error, occlusion rate | Sensor field-of-view map, calibration files, labelled multi-angle scenes and per-sector metrics |
| Dynamic obstacle prediction and uncertainty | Does prediction improve safe decisions compared with detection-only baselines? | Detection precision/recall, tracking continuity, prediction error by horizon, calibration error, abstention rate, unsafe intervention count | Frozen test split, baseline comparison, uncertainty calibration plots, failure-case catalogue |
| Resource-adaptive Hybrid Edge AI | Does selective specialist-model escalation improve task quality within fixed compute and energy budgets? | Task score, latency p50/p95, energy per task, peak RAM, CPU/GPU/NPU load, temperature, fallback/abstention rate | Same-device controlled comparison against fixed-model baselines, model hashes, configuration and raw logs |
| Simulation-to-real transfer | Which simulation assumptions fail to predict physical behaviour? | Sim-to-real error for path, speed, stopping, perception and contact; scenario coverage | Versioned simulator/world, scenario seeds, matching physical test protocol and discrepancy report |
| Power, vibration and lifecycle health | How do repeated tasks and surface variation affect energy, heat and wear? | Wh/task, runtime under declared workload, temperatures, vibration spectrum, fault events, wheel wear and maintenance time | Instrument calibration, workload definition, repeated-cycle logs, inspection records and service procedure |

## 3. Test design and reporting protocol

For every experiment, record:
1. **Test ID and hypothesis** — one primary question per experiment.
2. **Configuration** — hardware revision, sensor serial/model, firmware, software commit, model version/hash and parameters.
3. **Data provenance** — source URL, creator/provider, capture date, location/session identifiers where permitted, consent, exact licence/version, commercial-use decision and permitted transformations.
4. **Split integrity** — split by physical location, route, recording session, device and time where relevant; keep near-duplicates and adjacent video frames in one split. Do not split random frames from the same recording across train and test.
5. **Conditions** — floor/material, slope, threshold, lighting, weather, crowd density, payload, battery state and temperature.
6. **Instrumentation** — calibration, sampling rate, clock synchronization, units and known measurement uncertainty.
7. **Repetitions** — predefine the number of runs and report every run, not only the best result.
8. **Failures** — include collisions, near misses, loss of localization, emergency stops, sensor dropouts, thermal throttling and incomplete runs. Do not silently discard failures.
9. **Analysis** — report sample count, mean/median, spread or confidence intervals where appropriate, subgroup results and comparison baselines.
10. **Decision** — pass/fail against criteria frozen before the run; list limitations and unresolved risks.

## 4. Metrics definitions to standardize

- **Navigation path error:** lateral and longitudinal deviation from a defined reference path, with the coordinate frame and ground-truth method stated.
- **Stopping distance:** distance from a defined stop-trigger timestamp to complete measured rest; also report stop latency separately.
- **Following-distance error:** absolute difference between measured user distance and the declared target distance, summarized by condition.
- **Perception metrics:** precision, recall, F1 and range error, reported per class, distance band, lighting condition and sensor-occlusion group.
- **Prediction error:** displacement or trajectory error at each declared prediction horizon; compare with a constant-velocity or other stated baseline.
- **Uncertainty calibration:** reliability diagram and a suitable calibration metric; report risk/coverage when abstention is used.
- **Resource use:** latency p50/p95, energy per task, peak memory, processor utilization and thermal state on the exact target hardware.
- **Reliability:** task completion rate, intervention rate, fault rate and failure-free operating time, with denominator and test exposure stated.

Do not choose universal numeric pass thresholds in this document. Set product-specific thresholds after hazard analysis, intended-use definition, hardware selection and baseline characterization; freeze them in each test protocol before data collection.

## 5. Dataset and model intake gate

No data, model, code, video or image may enter a commercial product or training pipeline until its exact item-level rights are checked.

Required record:
- Exact asset/model/dataset name, version, source URL and retrieval date.
- Rights holder and exact licence text/version; separate dataset, code, model-weight and media licences.
- Explicit commercial-use permission and permission for the intended ML use, modification, redistribution and product deployment.
- Attribution, share-alike, non-derivative, field-of-use, access and redistribution obligations.
- Origin and supplier review against PUI89's non-China-origin/control restriction.
- Personal-data, consent, privacy and release checks for identifiable people or private spaces.
- Hash/checksum, provenance manifest and any preprocessing history.
- Decision: **APPROVED**, **ON HOLD** or **EXCLUDED**, with reviewer, date and rationale.

A platform's general terms or a repository's top-level licence is not sufficient evidence for every contained asset or dependency. When rights are ambiguous, keep the item out of the pipeline.

## 6. Q1 research focus

**Proposed primary study:** Resource-Adaptive Hybrid Edge Intelligence for Reliable Perception and Navigation in a Compact Four-Wheel Mobile Assistant.

Core experimental comparison:
- Fixed compact model baseline.
- Fixed higher-capacity model baseline, if deployable on the declared hardware.
- Resource-adaptive routing/escalation approach.
- Ablation without uncertainty gating.
- Ablation without specialist escalation.

Hold the device, input stream, test split, workload and compute/energy measurement method constant. Evaluate task quality, latency, energy, memory, thermal behaviour, calibration and safe abstention. Report trade-offs and negative results. Do not claim Q1 novelty or acceptance until a literature review and peer review support it.

Mechanical stability, four-wheel mobility, human-aware navigation, sensor placement and sim-to-real validation remain supporting engineering work packages. They should not be presented as completed research contributions without results.

## 7. Release and evidence checklist

- [ ] Requirements and hazard analysis reviewed.
- [ ] Test protocol and acceptance criteria frozen before execution.
- [ ] Hardware/software/model versions recorded.
- [ ] Dataset and model rights gate completed.
- [ ] Train/validation/test split leakage checks completed.
- [ ] Baselines and ablations run under comparable conditions.
- [ ] Raw logs, calibration, videos and analysis scripts retained.
- [ ] Failures and limitations reported.
- [ ] Results independently reproducible from documented instructions.
- [ ] README status updated only when evidence supports the change.

**Current state:** This matrix is documentation only. All physical tests, integrations, dataset approvals and performance results remain **NOT YET VERIFIED** until evidence is attached.
