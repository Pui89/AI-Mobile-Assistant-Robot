# PUI89 AI NOMAD — Walk-Together Product Requirements v1.1

**Status:** SPECIFIED — requirements and proposed behaviour only; not a built or validated capability.
**Product identity:** Premium upright smart luggage with useful cargo storage and a discreet four-wheel mobile companion platform.
**Design principle:** Walk Together. Carry Together.

## 1. Approved design direction
NOMAD must be a product its owner feels comfortable taking into airports, hotels, malls, offices and everyday public spaces. It should look like refined premium luggage, not an exposed robot, industrial cart or experimental machine.

- Upright hard-shell suitcase silhouette; rounded, calm proportions.
- Deep Navy finish with restrained Electric Cyan accents.
- Integrated telescopic handle; four compact, low-profile wheels under the base.
- Practical, accessible cargo compartment; electronics and battery physically separated from user belongings.
- Sensors integrated flush into the shell, not mounted as protruding robot features.
- Visible camera-active indicator and physical privacy shutter; discreet must never mean covert.
- Preserve manual roll/pull operation when powered off or autonomy is unavailable.

Earlier descriptions that NOMAD is not luggage or that storage is secondary are superseded by this approved direction. The luggage identity and practical storage are core product requirements.

## 2. Companion movement modes
1. **Side-by-Side Mode — primary experience:** accompany the owner beside them at a conservative walking pace, maintaining a configurable lateral gap and safe clearance. Do not squeeze through narrow spaces; transition to Follow or Safe Stop.
2. **Follow Mode:** move behind the owner only when side-by-side travel is unsuitable and the user has explicitly selected/allowed it.
3. **Crowd Mode:** reduce speed, increase clearance, yield, avoid weaving and stop when a safe path cannot be established.
4. **Manual Mode:** user pulls or pushes NOMAD using its handle; powered assistance must not fight the user.
5. **Safe Stop:** stop and hold position on lost owner track, uncertain perception/localization, sensor faults, blocked path, emergency-stop input or operating-envelope violation.

Mode changes must be explicit or transparently signalled. NOMAD must not silently switch into an unexpected autonomous movement mode.

## 3. Interaction and social comfort
- Simple physical controls for power, mode selection and emergency stop.
- Clear status cues for following, side-by-side, manual, privacy and fault states.
- Smooth starts/stops, predictable turns and no sudden acceleration.
- Respect pedestrian priority, accessible routes, doorways, lifts and queue space.
- Never block wheelchair access, emergency exits or circulation paths.
- No voice, light or movement behaviour designed to attract attention unnecessarily.
- If the owner is not confidently identified through a consent-based local session, stop and request user action; do not use face recognition.

## 4. Physical Intelligence and safety architecture
Perception may estimate and propose motion; a separate safety supervisor constrains wheel commands. The safety layer must enforce speed/acceleration limits, stopping distance, geofenced operating envelope, obstacle clearance, sensor-health checks, emergency stop and deliberate human recovery. Loss of power or compute must not cause uncontrolled rolling; evaluate a passive brake/parking restraint.

No stairs, escalators, road crossings, public-road travel, steep ramps, deep water or unsupervised operation are included in the initial operating domain. Detect these boundaries and stop/request manual handling. No autonomous public-space deployment claim until risk assessment, controlled tests and applicable regulatory review are complete.

## 5. Verification plan — acceptance criteria to be defined and measured
- Owner-accompaniment: track continuity, lateral-gap error, speed matching, turn response and recovery from temporary occlusion.
- Pedestrian safety: minimum clearance, stopping distance at each tested speed/load/surface, emergency-stop response and no-contact test scenarios.
- Crowd behaviour: no weaving, tailgating, blocking or unsafe passing; stop when path confidence is insufficient.
- Environment: test floor transitions, door thresholds, ramps within a defined limit, lifts, reflective/glass surfaces, low light and sensor occlusion.
- Manual usability: pull force, handle strength, caster behaviour, parking restraint, powered-off rolling and safe recovery.
- Stability: tipping margin with empty/full cargo, battery states, turning and uneven floors.
- Privacy: shutter physically blocks optics; active indicator corresponds to camera power; no remote camera activation; local data retention and deletion tests.
- Reliability: fault injection for camera/LiDAR/IMU/encoder loss, localization loss, network loss, low battery and compute restart.

Set numeric thresholds only after dimensions, mass, wheelbase, braking design, sensor selection and hazard analysis are available. Record test setup, software version, load, surface, speed, measurements, failures and reviewer. A passed simulation is not a passed physical test.

## 6. Evidence and release gates
- **Specified:** requirements in this document.
- **Implemented:** code or hardware exists and is traceably identified.
- **Simulated/Tested:** repeatable report and test evidence attached.
- **Validated:** acceptance criteria met across representative conditions and reviewed.
- **Released:** safety, privacy, regulatory and product approval completed.

Current evidence status: design direction and requirements specified; mobility capability, sensors, side-by-side behaviour, stability, runtime and public-space safety are NOT YET VERIFIED.
