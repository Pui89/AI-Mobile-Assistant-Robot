# PUI89 NOMAD — Zero-Burden User Experience Policy v1.0

**Status:** APPROVED DESIGN DIRECTION / DOCUMENTED REQUIREMENT  
**Date:** 18 December 2026  
**Scope:** All NOMAD user-facing workflows, operating modes, security features and future modules.  
**Implementation status:** NOT IMPLEMENTED / NOT TESTED / NOT FIELD-VALIDATED.

## 1. Mandatory principle

**The suitcase should do the work. The owner should not have to manage the technology.**

NOMAD must minimize the owner's effort, attention, technical knowledge and repeated decisions. This is a mandatory product-wide design requirement, not an optional convenience feature.

## 2. Required experience

1. **One-touch operation:** Provide simple physical power and stop controls. Routine travel must not require navigating technical menus.
2. **Automatic protection:** Cybersecurity, sensor health checks, event monitoring and fault detection run automatically in the background.
3. **Automatic offline behaviour:** Detect loss of connectivity and continue supported local functions without asking the owner to change network settings or modes.
4. **No constant phone interaction:** Core validated functions must not require a phone to remain connected or repeated app confirmations.
5. **Important notifications only:** Interrupt the owner only for actionable events, safety conditions, security incidents requiring action, or meaningful system faults. Batch or suppress nonessential notifications.
6. **Automatic reconnection:** Restore permitted synchronization when connectivity returns, without unexpected movement, stale commands or repeated owner setup.
7. **Honest, simple status:** Use a small, consistent vocabulary: READY, OFFLINE, ATTENTION, STOP/HELP and UNKNOWN. Do not hide faults or imply safety when evidence is insufficient.
8. **Manual fallback:** Provide clear physical controls and owner-directed recovery when electronics, power, communications or software are unavailable.
9. **Low cognitive load:** Use plain language, clear visual/haptic/audible indications where appropriate, accessible controls and short instructions.
10. **No avoidable maintenance burden:** Design for infrequent charging, low-maintenance operation and clear maintenance prompts. Do not promise battery life or maintenance intervals without measured evidence.

## 3. Safety and security override convenience

- Simplicity must never conceal a safety-critical fault, disable a necessary warning or bypass authentication for sensitive actions.
- When critical evidence is missing, stale, inconsistent or unreliable, show UNKNOWN and restrict the affected function.
- When safe powered operation cannot be established, stop powered movement in a controlled manner and provide simple recovery instructions.
- Cybersecurity controls should be automatic and invisible during normal use, but meaningful security incidents must be communicated clearly.
- A remote command, AI recommendation or software workflow must never override a physical emergency stop.
- Do not require the owner to troubleshoot technical internals in the field. Provide a safe fallback and direct the owner to service/support when necessary.

## 4. Offline and remote-area expectation

NOMAD should remain useful without mobile signal for locally supported functions, subject to installed hardware and validated operating limits. Offline operation does not imply remote communication: live tracking alerts, SOS delivery or remote assistance require a functioning communications path and may require separate hardware and paid service.

The current compact suitcase-style mobility concept is not approved for mountain trails or all-terrain autonomous travel. When the environment is outside its validated operating envelope, powered movement must be inhibited and safe manual handling or assistance instructions shown.

## 5. Design and verification gates

Every new NOMAD feature, screen, alert, accessory and maintenance process must be reviewed against these questions:

- Does it add a repeated task, setup step, decision or technical burden for the owner?
- Can the device perform this automatically and safely?
- Can the owner understand the status without technical knowledge?
- Does it still behave safely without a phone, network or cloud service?
- Does it clearly communicate what is unavailable offline?
- Is there a safe physical/manual fallback?
- Have usability and failure-mode tests been run with evidence?

Reject or redesign features that add owner work without a clear safety or user benefit.

## 6. Required usability tests — NOT RUN

| Test | Acceptance target | Status |
|---|---|---|
| First power-on | Owner can power on and understand READY/NOT READY without technical setup | NOT RUN |
| Routine travel | No routine app interaction or manual mode switching required | NOT RUN |
| Offline transition | Device switches automatically; owner receives a clear OFFLINE status | NOT RUN |
| Critical alert | Owner understands the action required from one concise message | NOT RUN |
| Sensor fault | UNKNOWN or ATTENTION appears; no false READY claim | NOT RUN |
| Safe stop | Owner can identify and operate physical stop control | NOT RUN |
| Manual fallback | Owner can follow simple recovery instructions without diagnosing electronics | NOT RUN |
| Notification burden | No repeated non-actionable notifications during representative travel | NOT RUN |
| Accessibility | Controls and status are understandable under realistic lighting, noise and mobility conditions | NOT RUN |

## 7. Change control

This policy applies across the entire NOMAD product. New requirements or features must comply by default. Exceptions require explicit product-owner approval and documented safety justification. This policy does not imply that the described functions have been implemented or validated.

**Decision:** APPROVED as the NOMAD product-wide design direction; implementation and verification remain pending.
