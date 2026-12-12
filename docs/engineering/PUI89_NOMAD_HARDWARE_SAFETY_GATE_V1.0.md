# PUI89 AI NOMAD — Hardware Safety Gate Addendum V1.0

**Status:** SPECIFIED — NOT IMPLEMENTED IN HARDWARE; NOT TESTED; NOT VALIDATED  
**Parent standard:** PUI89 Robotics & Mobile Systems Hardware Safety Gate V1.0

## Product-specific scope
Upright smart-suitcase AI companion with practical storage, four wheels and an integrated retractable handle for supervised, user-directed assistance. Overall preliminary envelope: 550 H × 350 W × 250 D mm (55 × 35 × 25 cm), including wheels; usable-storage target 35–40 L; empty-mass target 8–9 kg and preliminary 10 kg complete-mass ceiling. These are unvalidated design targets. Autonomous following is not validated and remains disabled until separately approved and verified. Local controls and safe behavior must remain available without a phone app, Wi-Fi, or cloud connection.

## Required mobility and structure checks
- Establish centre-of-gravity envelope for empty, nominal, and maximum payload; test tip stability during turning, stopping, threshold crossing, handle use, and foreseeable user-applied forces.
- Verify handle structural loads, attachment fatigue, grip ergonomics, and ensure pulling/pushing does not unintentionally command motion.
- Verify wheelbase, traction, braking, stopping distance, wheel guarding, pinch points, obstacle clearance, and threshold performance on specified surfaces.
- Set speed and acceleration limits for indoor/outdoor supervised use; validate slope/cross-slope and wet/low-friction exclusions.
- Define payload retention, compartment closure, battery restraint, thermal limits, and safe manual recovery.
- Prevent unexpected rolling when parked or powered off; provide a positive parking/brake state where required.

## Local control and sensing requirements
- Essential stop, status, and user-directed control must be available on-device. Loss of wireless/cloud must not remove local stop or cause motion.
- No autonomous following. No motion initiation from ambiguous voice/audio or inferred user intent; require deliberate local user command and visible mode indication.
- Verify obstacle/localization uncertainty, sensor blockage, stale readings, low battery, and compute overload lead to Safe Hold/Abstain.
- Document RGB/depth/LiDAR/IMU sensor limits and do not imply they certify environmental safety.

## Controlled-test prerequisites
Begin with a secured dummy payload on a level indoor test surface, low speed, tether/guarding as justified by risk assessment, and a trained operator holding the local stop control. Add thresholds, slopes, payload, and outdoor surfaces only in staged approved tests. No autonomous following or public-area trial.

## Product acceptance evidence
Loaded/unloaded tip stability; handle strength/fatigue; parking/rolling restraint; braking/stopping; wheel/obstacle guarding; local control during network loss; no-following behavior; Safe Hold/Abstain fault injection; battery/payload safety; signed controlled-test approval. All are currently NOT YET VERIFIED.
