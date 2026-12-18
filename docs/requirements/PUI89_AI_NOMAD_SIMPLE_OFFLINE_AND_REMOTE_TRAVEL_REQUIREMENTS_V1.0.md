# PUI89 AI NOMAD — Simple Offline & Remote-Travel Requirements v1.0

**Status:** DOCUMENTED / PROPOSED PRODUCT REQUIREMENTS  
**Revision date:** 18 December 2026  
**Implementation:** NOT IMPLEMENTED / NOT TESTED / NOT FIELD-VALIDATED

## 1. User requirement

NOMAD must remain simple to operate and must not become dependent on a phone application, mobile network, internet connection or cloud service for essential local functions. The owner should not need to understand cybersecurity, networking or robot diagnostics during normal travel.

This document extends the existing local-first and cybersecurity requirements. It does not approve a new chassis, wheel design, terrain rating, satellite service or hardware purchase.

## 2. One-time setup, automatic operation

### Owner experience
1. Owner powers NOMAD on using a physical control.
2. NOMAD performs an automatic self-check and shows READY or NOT READY.
3. During use, NOMAD automatically selects CONNECTED or OFFLINE operation.
4. The owner sees only a small set of clear status messages and is asked to act only when necessary.
5. A physical stop/power control and manual handling/recovery remain available without an app.

No routine app login, network selection, pairing workflow, cybersecurity configuration or manual mode switching should be required during a trip. Initial owner enrollment and sensitive security changes may require deliberate authentication.

### Minimal owner-facing status
- **READY** — required local checks pass; operation is within the validated envelope.
- **OFFLINE** — network unavailable; local functions continue where supported. Remote notifications/location sharing are unavailable.
- **ATTENTION** — owner action is needed, such as charging, clearing an obstruction or checking a fault.
- **STOP / HELP** — stop powered movement and follow the recovery instructions.
- **UNKNOWN** — required evidence or a sensor is missing, stale or unreliable; NOMAD must not claim normal or safe operation.

Do not use green/READY when critical self-checks have failed or are unknown.

## 3. Automatic operating modes

| Mode | Entry condition | Required behaviour |
|---|---|---|
| CONNECTED | A configured, authenticated network is available | Optional sync and remote notifications; local safety and control remain independent |
| OFFLINE | Network unavailable or untrusted | Continue only validated local functions; buffer minimal events securely; show OFFLINE locally |
| LOW-POWER | Battery reaches a threshold established by measured power testing | Shed nonessential compute/radios first; preserve control, fault indication and safe-stop energy |
| DEGRADED | Optional sensor, localisation, communication or compute component fails | Disable only the affected capability; restrict motion if safety evidence is insufficient |
| SAFE STOP | Critical fault, unsafe route confidence, insufficient energy reserve or safety-supervisor command | Stop powered movement in a controlled manner; retain physical stop and manual recovery |
| RECOVERY REQUIRED | Restart, security fault, firmware recovery or unresolved critical fault | Run self-check; require local owner confirmation; never resume movement automatically |

Mode transitions should be automatic and visible. A network reconnection must not trigger unexpected motion or restore stale commands.

## 4. Offline capability boundary

Functions that may be designed to work locally, subject to installed hardware and validation:
- Physical power and emergency stop.
- Local self-check, status and fault indication.
- Local obstacle/sensor processing where the required sensors and compute are installed.
- Local event logging with bounded storage and privacy retention.
- Local battery monitoring and conservative low-power response.
- Manual handling and recovery.

Functions that cannot be promised without connectivity or additional hardware:
- Live remote tracking or remote alerts.
- Sending an SOS to family, emergency services or a monitoring centre.
- Cloud map updates, remote assistance or live sharing.
- Remote access to current location.

A GNSS/GPS receiver can calculate a position without cellular internet if it has adequate satellite visibility and power. A receiver alone cannot transmit that position to another person. GNSS can also be unavailable or inaccurate under dense canopy, steep-sided valleys, indoors or where the sky is obstructed.

## 5. Remote-area and terrain safety boundary

The current product concept specifies a compact upright four-wheel suitcase-style mobile assistant with small integrated wheels. It is **not an approved mountain rover or all-terrain rescue robot**.

Until a different mobility system is explicitly approved and physically validated:
- Do not claim operation on mountain trails, loose gravel, mud, sand, rocks, steep slopes, stairs, deep water or remote wilderness routes.
- Do not command powered movement when surface, slope, traction, obstacle clearance or localisation is outside the tested operating envelope.
- On rough or uncertain ground, stop powered movement and use owner-directed manual handling only if the device can be handled safely.
- If manual recovery is unsafe or the device is damaged, leave it stopped and seek human assistance.
- No autonomous return-to-owner, self-rescue or guaranteed route completion is claimed.

A ruggedness target requires separate mechanical, ingress, thermal, vibration, traction, braking, stability and battery tests.

## 6. Battery and energy reserve

- Define battery capacity and runtime only after a measured hardware power budget and representative duty-cycle tests.
- Use battery state-of-charge and health estimates with uncertainty; do not display false precision.
- Provide an early LOW BATTERY warning and a critical reserve warning with clear instructions.
- Shed nonessential radios, displays, high-rate sensing and AI workloads before safety-critical control and fault indication.
- Reserve enough measured energy for a controlled stop and local fault indication; do not promise a fixed reserve until tested.
- If energy is insufficient for safe powered operation, stop and request manual recovery.
- No self-charging, unlimited runtime or battery endurance is implied.

## 7. Optional emergency communication

An emergency communication accessory may be evaluated as a separate, owner-carried device. Satellite messengers or satellite SOS devices require compatible hardware, service availability, subscription/fees in many cases, regional regulatory review, and clear operating instructions.

Do not describe NOMAD itself as satellite-connected or SOS-capable until a specific compliant module and service have been selected, integrated and tested. A satellite communicator may also fail where sky visibility is obstructed. It is not a substitute for trip planning or emergency preparedness.

## 8. Cybersecurity must remain invisible during normal use

- Secure boot, encryption, authenticated pairing, key protection and integrity checks operate automatically.
- Do not expose technical security settings in the normal travel interface.
- Reject unauthenticated commands silently or with a simple owner-facing notice; rate-limit abuse without permanently locking out the owner.
- Isolate the affected optional radio/session if suspicious activity is detected while preserving independent physical stop and manual handling.
- If device integrity is uncertain, show ATTENTION or UNKNOWN; do not claim SECURE/READY.
- After security recovery or restart, require local self-check and owner confirmation before powered movement.
- Never let remote commands or AI override the physical stop or physical camera privacy control.

## 9. Verification plan — all NOT RUN

| ID | Test | Acceptance evidence | Status |
|---|---|---|---|
| OFF-16 | Network removed during operation | Local status and validated local functions remain available; no stale remote command executes | NOT RUN |
| OFF-17 | Network restored | Sync resumes safely; no unexpected motion or duplicate action | NOT RUN |
| OFF-18 | No phone/app present | Physical power, stop, status and manual recovery remain usable | NOT RUN |
| OFF-19 | GNSS without cellular service | Position fix behaviour and uncertainty recorded; no claim of remote transmission | NOT RUN |
| OFF-20 | GNSS degraded/blocked | Position becomes stale/UNKNOWN; navigation does not rely on false location | NOT RUN |
| OFF-21 | Low battery | Nonessential loads shed in priority order; safe-stop reserve verified | NOT RUN |
| OFF-22 | Critical battery | Controlled stop and owner instruction verified | NOT RUN |
| OFF-23 | Sensor/localisation loss | Affected powered function restricted; safe-stop behaviour verified | NOT RUN |
| OFF-24 | Out-of-envelope terrain | Powered movement inhibited; manual recovery instructions clear | NOT RUN |
| OFF-25 | Restart after fault | NOT READY until checks pass and owner confirms; no auto-resume | NOT RUN |
| OFF-26 | Owner usability | Representative users complete start, status check, stop and recovery without technical setup | NOT RUN |

## 10. Decision

**ADD** the simple-use and offline-first requirements to the NOMAD design baseline.

Priority order:
1. Simple physical controls and automatic self-check.
2. Reliable local status, stop and manual recovery.
3. Offline operation for validated local functions.
4. Battery-aware graceful degradation.
5. Honest location/connectivity status and no false remote-tracking promise.
6. Optional owner-carried emergency communicator, subject to separate review.

**Evidence boundary:** This is a requirements document only. No feature in this document is represented as implemented, tested, field-proven, mountain-capable, satellite-connected or certified.
