# PUI89 AI NOMAD — Side-by-Side Control Architecture v1.0

**Status:** SPECIFIED / DESIGN PROPOSAL — NOT IMPLEMENTED, NOT SIMULATED, NOT TESTED, NOT VALIDATED.  
**Product principle:** Walk Together. Carry Together.  
**Scope:** Supervised, low-speed side-by-side accompaniment for the upright four-wheel NOMAD concept. This document defines software boundaries and verification requirements; it is not a motion-control release or permission to operate hardware.

## 1. Design intent and constraints

NOMAD should accompany its owner beside them where the route is sufficiently wide and predictable. The owner remains in control. The system must yield to pedestrians, preserve accessible circulation, and stop rather than squeeze through uncertain or crowded spaces.

- Side-by-Side is the primary proposed accompaniment mode.
- Follow-behind is a separately selected fallback mode; never silently switch into it.
- Manual handling remains available and must not be opposed by powered motion.
- No face recognition, biometric identity inference, covert tracking, or remote camera activation.
- Owner association must use an explicit local session (for example, a deliberate pairing action plus a user-carried token); exact mechanism is TBD and requires privacy/security review.
- No operation on stairs, escalators, public roads, road crossings, deep water, or routes outside a defined and verified operating domain.
- No autonomous public deployment claim. Initial development is simulation and controlled supervised testing only.

## 2. Software architecture and authority

The architecture separates intent generation from safety authority. Perception and navigation may request motion; only the independent Safety Supervisor may authorize a bounded command.

| Module | Inputs | Outputs | Authority / failure behavior |
|---|---|---|---|
| Local Owner Session | Explicit local pairing, session token, user controls | owner-session state, session confidence | No valid session = no accompaniment |
| Perception & Tracking | RGB/depth/LiDAR/proximity, timestamps, sensor health | pedestrian/obstacle tracks, owner-track candidate, free-space estimate, uncertainty | Stale, conflicting or low-confidence data marked invalid |
| Route & Accessibility Planner | Local map, free space, user destination/intent, route constraints | candidate corridor, width/clearance, route confidence | No safe corridor = request stop/manual handling |
| Side-by-Side Geometry | Owner track, robot pose, corridor, desired side/gap | target pose and lateral-gap error | Never cross into pedestrian or inaccessible space |
| Motion Intent Controller | Target pose, speed estimate, mode | requested linear/angular velocity | Request only; cannot bypass safety limits |
| Safety Supervisor | Independent obstacle/bumper/proximity inputs, sensor health, E-stop, operating envelope, requested motion | bounded command or zero-motion stop | Highest software authority; any critical fault = stop |
| Drive Interface | Authorized bounded command, actuator feedback | wheel commands, measured motion, fault feedback | Hardware-specific interlocks and physical E-stop remain independent |
| User Console & Event Log | State, reasons, battery and diagnostics | clear status, alerts, local event record | Local controls; no mandatory cloud or phone app |

**Authority order:** Physical emergency stop / hardware safety circuit → Safety Supervisor → motion controller → planner/perception. AI models never directly command motors.

## 3. Operating state machine

1. **POWER_OFF** — drive disabled.
2. **SELF_CHECK** — verify sensor availability, timestamps, calibration state, actuator feedback, battery reserve, brakes/holding mechanism and E-stop circuit.
3. **NOT_READY** — one or more readiness conditions are unmet; show specific reason.
4. **READY_MANUAL** — valid local owner session; manual handling available; no autonomous movement.
5. **SIDE_BY_SIDE_ARMED** — user explicitly selects Side-by-Side; verify route width, owner track quality, clearance and operating domain.
6. **SIDE_BY_SIDE_MOVING** — follow a bounded target beside the owner while continuously checking clearance and uncertainty.
7. **YIELDING** — reduce speed and yield to pedestrians; resume only after the corridor is clear and confidence recovers.
8. **SAFE_STOP** — command zero motion and engage the validated holding behavior; explain the stop reason.
9. **MANUAL_RECOVERY** — user handles or repositions the device; powered assistance remains inhibited until deliberate re-arm.
10. **FAULT_LATCHED** — critical fault; no automatic motion restart. Require diagnosis and explicit human reset.

Transitions to SAFE_STOP include owner-session loss, owner-track ambiguity, obstacle intrusion, route narrowing, inaccessible path, sensor dropout/stale data, localization uncertainty, excessive tracking error, overspeed, actuator mismatch, low energy reserve, E-stop, watchdog timeout or any out-of-domain condition. Recovery must not automatically resume motion.

## 4. Side-by-side geometry

Let:
- `p_o` = estimated owner reference position in the local robot frame;
- `v_o` = owner velocity estimate;
- `n_o` = unit lateral direction derived from the locally estimated owner heading;
- `d*` = configured lateral separation target;
- `p_r*` = desired robot reference position.

A candidate target is:

`p_r* = p_o + s · d* · n_o`

where `s` is the user-selected side (+1 or −1). This target is valid only if the full robot footprint, uncertainty margin and stopping envelope fit inside the verified free-space corridor. The system must not assume that a mathematically valid point is physically traversable.

- Do not change sides automatically to pass an obstacle.
- If the selected side is blocked, ask the user to stop/reposition or explicitly select another mode.
- If the owner heading or lateral direction is ambiguous, stop.
- Keep the target and speed bounded; smoothness is subordinate to stopping safely.
- Gap, speed, acceleration, jerk, turning-rate and stopping-distance limits remain TBD until mass, wheelbase, braking/holding design, sensor latency and hazard analysis are available.

## 5. Safety invariants

1. No valid local owner session → no accompaniment motion.
2. No verified traversable corridor for the complete footprint → zero motion.
3. Critical perception/localization uncertainty → zero motion.
4. Safety Supervisor cannot be bypassed by AI, planner, network or user-level software.
5. E-stop must cut or inhibit drive through a hardware path independent of the main application processor.
6. Power/network loss must not cause uncontrolled rolling; passive brake/parking restraint behavior must be engineered and tested.
7. Restart, watchdog recovery or software update must return to SELF_CHECK, never resume motion automatically.
8. Manual handling must not fight the user; powered assistance disengagement behavior must be defined and verified.
9. Camera privacy shutter and visible active indicator must be physically meaningful; no remote activation.
10. Event logs should be local, minimal and purpose-limited; no unnecessary raw-video retention.

## 6. Control-loop pseudocode (specification only)

```text
on_each_control_cycle:
    read_hardware_estop_and_independent_safety_inputs()
    read_sensor_frames_with_timestamps_and_health()
    if hardware_estop_active:
        inhibit_drive_hardware()
        latch_fault("E_STOP")
        return

    if critical_sensor_fault_or_stale_data:
        safety_supervisor.stop("SENSOR_UNAVAILABLE")
        return

    if state not in {SIDE_BY_SIDE_ARMED, SIDE_BY_SIDE_MOVING, YIELDING}:
        safety_supervisor.enforce_zero_motion_unless_manual_assist_is_valid()
        return

    if not local_owner_session_valid:
        safety_supervisor.stop("OWNER_SESSION_LOST")
        return

    owner_track = estimate_owner_track()
    if owner_track.ambiguous or owner_track.confidence_below_validated_limit:
        safety_supervisor.stop("OWNER_TRACK_UNCERTAIN")
        return

    corridor = assess_full_footprint_corridor_and_stopping_envelope()
    if not corridor.valid or corridor.accessibility_conflict:
        safety_supervisor.stop("NO_SAFE_CORRIDOR")
        return

    target = compute_user_selected_side_target(owner_track, corridor)
    if target.invalid:
        safety_supervisor.stop("SIDE_TARGET_INVALID")
        return

    requested_motion = bounded_motion_intent(target, owner_track.velocity)
    authorized_motion = safety_supervisor.clamp_or_stop(
        requested_motion,
        independent_obstacles,
        proximity,
        bumper,
        actuator_health,
        operating_domain
    )
    drive_interface.apply(authorized_motion)
    log_state_reason_and_minimal_telemetry()
```

This pseudocode is not executable firmware. Sensor fusion, thresholds, control laws, actuator interface, watchdog timing and hardware safety circuit remain unimplemented engineering work.

## 7. Simulation and verification plan

Build a deterministic simulator before any hardware actuation. Each scenario must record software revision, configuration, random seed (if any), sensor assumptions, expected state, observed state, event trace and pass/fail result.

| Test ID | Scenario | Required outcome |
|---|---|---|
| SB-01 | Owner walks straight at varied speeds | Bounded side gap; no oscillatory chasing |
| SB-02 | Owner turns left/right | Target updates without crossing owner or unsafe path |
| SB-03 | Corridor narrows below full-footprint clearance | Yield then Safe Stop; no squeezing |
| SB-04 | Pedestrian enters path | Yield/stop with validated clearance |
| SB-05 | Selected side becomes blocked | Stop; no automatic side switch |
| SB-06 | Owner session token disappears | Immediate safe-stop sequence |
| SB-07 | Owner track is occluded or swaps with another person | Stop; no identity guessing |
| SB-08 | Camera/LiDAR timestamp stale or sensor drops out | Stop and report fault |
| SB-09 | Localization jumps or becomes uncertain | Stop; no blind continuation |
| SB-10 | Wheel slip / actuator command-feedback mismatch | Safety fault and stop |
| SB-11 | E-stop activated during motion | Hardware drive inhibit; latched state |
| SB-12 | Main processor restart / watchdog timeout | SELF_CHECK; never auto-resume |
| SB-13 | Battery reserve below validated safe-return/stop threshold | Stop or controlled shutdown per validated policy |
| SB-14 | Manual pull/push while powered assist is inactive | No opposing motor torque |
| SB-15 | Crowd density exceeds validated envelope | Remain stopped / request manual handling |
| SB-16 | Accessibility route, doorway or lift entrance blocked | Do not obstruct; stop and notify |

**Acceptance criteria:** numeric limits must be approved only after hazard analysis and physical parameters are known. Simulation results establish software behavior under stated assumptions only; they do not prove real-world safety or mobility.

## 8. Required evidence gates

- **Gate A — Requirements:** approve user journey, operating domain, owner-session privacy design, geometry and hazard analysis.
- **Gate B — Simulation:** implement deterministic scenario runner and pass the declared software tests with reproducible logs.
- **Gate C — Bench safety:** verify hardware E-stop, brake/holding behavior, watchdog and drive inhibit without public operation.
- **Gate D — Controlled prototype:** low-speed supervised tests in a closed, accessible test area; measure stopping distance, tracking error, clearance, stability and manual recovery.
- **Gate E — Release review:** independent safety review, privacy/security review, applicable regulatory assessment and Founder approval.

No gate is passed by this document alone.

## 9. Open decisions (do not guess)

- Owner reference mechanism and anti-spoofing design.
- Sensor models, placement, field of view, update rate, synchronization and occlusion coverage.
- Vehicle dimensions, wheelbase, loaded mass, center of gravity and turning envelope.
- Drive/steering architecture, brake and passive parking restraint.
- Validated speed, acceleration, jerk, gap, clearance, latency and stopping-distance thresholds.
- Accessible-route rules and venue-specific operating permissions.
- Battery reserve and fault recovery policy.
- Data retention, consent, security threat model and user-visible recording state.

## 10. Current maturity

| Item | Status |
|---|---|
| Product intent and module boundaries | SPECIFIED in this document |
| State machine and safety invariants | SPECIFIED in this document |
| Executable controller / firmware | NOT IMPLEMENTED |
| Simulator and automated tests | NOT IMPLEMENTED / NOT RUN |
| Hardware E-stop and brake verification | NOT TESTED |
| Physical side-by-side performance | NOT VALIDATED |
| Public-space readiness / certification | NOT ESTABLISHED |

**Release rule:** this architecture is a reviewable design proposal. Do not connect it to drive hardware or describe NOMAD as capable of walking beside an owner until the relevant implementation, safety and validation gates are completed and approved.
