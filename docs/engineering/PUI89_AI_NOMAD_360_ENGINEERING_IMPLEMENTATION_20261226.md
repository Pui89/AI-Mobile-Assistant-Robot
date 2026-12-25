# PUI89 AI NOMAD — 360° Engineering Implementation Record

**Date:** 26 December 2026  
**Status:** DOCUMENTED / DESIGN BASELINE — component selection and physical implementation NOT YET VERIFIED  
**Product:** existing upright four-wheel smart-suitcase AI companion  
**Research alignment:** N01 and N02 only. N02 remains novelty HOLD.

## 1. Product architecture and constraints

Preserve the existing smart-suitcase form, exactly four integrated wheels, retractable telescopic handle, practical storage and user-directed assistance. Do not reinterpret NOMAD as a quadruped, bodyguard or a new “AI NOMAD 2027” product. No airline/cabin-baggage approval, autonomous following reliability or physical impact-damage diagnosis is implied.

Candidate sensing architecture:
- RGB camera: forward scene context and obstacle cues, subject to privacy.
- Depth camera: near-field geometry and obstacle distance.
- 2D LiDAR: optional indoor mapping/localization; validate size, power and airport/public-space suitability.
- ToF sensors: front/side/rear close-range coverage.
- Ultrasonic: optional complementary ranging with acoustic limitations.
- Wheel encoders: wheel speed/distance and slip cues.
- IMU: orientation, acceleration, handling events and motion.
- Handle force sensor: user pull/push intent and load cues.
- Load cells: luggage payload estimate, not airline compliance.
- Contact/bumper sensors: impact/contact event evidence.
- Temperature sensors and fan tachometer/current sensing: N02 thermal system only if an active cooling design is justified.
- BMS and motor current/temperature monitoring.
- User-authorized BLE/UWB tag only if privacy, security, RF legality and origin pass review.

## 2. Seven mandatory gates

### G1 — Component & datasheet verification
Record exact camera/depth/LiDAR/ToF/ultrasonic, encoders, IMU, handle-force, load-cell, bumper, temperature, fan, motor/driver, BMS, compute, wireless and connector part numbers. Verify FOV, ranging limits, material sensitivity, update rate, wheel speed, force/load range, sensor drift, fan curve/noise, thermal response, battery limits, operating temperature, ingress, impact/vibration, dimensions, interface and standby/peak power. Check luggage packaging constraints and replaceability.

### G2 — Origin & usage rights
Apply PUI89 non-China sourcing restrictions to wheels/motors, sensors, compute, batteries/electronics, components, models/weights, cloud, dependencies and platforms. Verify manufacturer and factory/country of origin, supplier evidence and subcomponent traceability; unknown origin is HOLD. Verify commercial rights for software, CAD, firmware, model weights, maps and test data. For any camera/audio or companion-link data, enforce privacy, consent, data minimization and security. Hash approved files and record licences.

### G3 — Circuit & PCB
Separate compute/sensors, motor drive, battery/BMS and optional thermal/fan circuits. Size simultaneous motor stall/startup and compute peaks, battery protection, fusing, thermal dissipation, ESD/EMI and charging interfaces. Define encoder, IMU, handle/load, camera, ranging, fan tachometer and temperature interfaces. Include emergency stop or accessible motor-disable, watchdog and safe power-down. Produce schematics, PCB, BOM, ERC/DRC and measured power budget.

### G4 — CAD integration
Preserve upright suitcase architecture, four wheels, retractable handle and storage volume. Place sensors without compromising handle travel, wheel envelopes, luggage access, impact protection or serviceability. Check camera/radar/ranging FOV, blind spots at corners, floor clearance, wheel occlusion, cable flex through moving handle, centre of gravity across empty/full payload, tipping, braking, thermal airflow and enclosure ingress. Confirm load-cell placement and calibration path. Do not infer final size or airline compliance without formal requirements.

### G5 — Firmware integration
Implement sensor drivers, timestamp synchronization, wheel odometry, IMU fusion, user-command handling, handle-force interpretation, payload estimation, motor current/thermal protection, watchdog, communications timeout, safe stop, manual push/pull mode and event logging. Ensure AI navigation remains user-directed and does not override user control. For N01 reconstruct handling events from time-aligned inertial/contact data. For N02 implement thermal-model residual monitoring only after the thermal plant, workload and fan assumptions are declared; provide fault-aware abstention and bounded energy-aware control.

### G6 — Simulation & testing
Simulate empty/full payload, orientation changes, handling, drops/impacts within safe test fixtures, wheel slip, slopes, thresholds, crowds as abstracted non-identifying agents and sensor faults. N01 GT must come from rigid-body state, contact events/impulses and sensor transforms; impact exposure is not proof of damage. N02 use deterministic thermal-network simulation, known heat inputs, boundary conditions and injected cooling faults. Compare against thermal observers/RC models and adjacent prior art; novelty clearance remains HOLD. Test latency, battery runtime, noise, fan failure, sensor dropout, timestamp skew and communication loss.

### G7 — Physical validation
Validate rolling stability, braking, turning, thresholds, wheel durability, handle forces, load estimate, impact/contact sensing and battery runtime on controlled fixtures. Perform drop/impact tests only under a documented safe protocol and do not infer luggage contents damage from an impact signal. For cooling, measure thermal response, airflow, fan failure, energy use and component temperature under safe workload profiles. Validate privacy, manual override and safe stop. No airline compliance or public-space autonomous operation claim without separate evidence.

## 3. Acceptance baseline

| Area | Required evidence |
|---|---|
| Mobility | stability, braking, turning and obstacle tests |
| User control | handle intent, manual override and safe stop |
| Payload | calibrated load measurement and structural review |
| Handling events | time-aligned IMU/contact reconstruction and uncertainty |
| Thermal system | declared thermal envelope, residual tests and fan fault tests |
| Privacy/security | minimized data, authenticated companion link and audit |
| Packaging | CAD volume, handle/wheel clearance and service access |

## 4. Current status

All seven gates: **NOT YET VERIFIED**. No exact component, origin, licence, PCB, CAD, firmware, simulation, training, test or physical validation is claimed.

## 5. Research scope lock

N01 remains luggage handling-event reconstruction from multimodal sensor data; impact is not proof of damage. N02 remains thermal-model residual-based detection of cooling degradation and energy-aware control in mobile edge-AI luggage. N02 novelty is HOLD pending claim-level literature/patent review; do not represent it as approved or cleared.
