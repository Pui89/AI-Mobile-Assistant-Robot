# PUI89 AI NOMAD — Cybersecurity & Anti-Tampering Architecture v1.0

**Status:** DOCUMENTED / PROPOSED ENGINEERING REQUIREMENTS  
**Product:** PUI89 AI NOMAD, upright smart-suitcase AI companion  
**Revision date:** 18 December 2026  
**Implementation status:** No cybersecurity hardware integration, firmware controls, penetration test, or security validation is claimed by this document.

## 1. Purpose and security objectives

Define a defence-in-depth cybersecurity baseline for NOMAD covering the device, owner interface, wireless links, firmware, sensors, local data, updates, service access and recovery.

Security objectives, in priority order:

1. Preserve owner control and prevent unauthorised control of movement, settings, sensors or data.
2. Protect location, travel history, images, credentials and other personal information.
3. Prevent unauthorised firmware, configuration and software changes.
4. Detect suspicious access and preserve useful, privacy-minimised evidence.
5. Contain compromise so one subsystem does not automatically expose the whole device.
6. Recover to a known-good state without unsafe movement or loss of essential local controls.

Security controls must not disable the physical emergency stop, manual handling, owner-operated camera privacy shutters or other independently defined safety functions.

## 2. Threat model and protected assets

### 2.1 Assets

- Owner identity, account credentials, passkeys and device-pairing keys.
- Current and historical location, route and travel-event data.
- Camera images, sensor recordings and derived personal data.
- Firmware, bootloader, model files, configuration and update metadata.
- Movement proposals, navigation state, wheel/motor commands and safety limits.
- Device identity, diagnostic logs, cryptographic keys and recovery material.
- Supplier, build, software dependency and update provenance.

### 2.2 Threat actors and attack surfaces

Consider opportunistic thieves, nearby unauthorised wireless users, malicious or compromised mobile applications, malicious accessories, compromised update infrastructure, supply-chain compromise, and a person with temporary physical access to the enclosure.

Attack surfaces include BLE, Wi-Fi and any future cellular interface; owner application/account; USB or service/debug ports; charging/data interfaces; removable storage; OTA update path; sensors and peripheral buses; local console; cloud relays if ever introduced; and physical access to the electronics enclosure.

### 2.3 Security assumptions

- Network connectivity is untrusted, including familiar Wi-Fi networks.
- A paired phone or account may be compromised; pairing alone is not permanent proof of owner intent.
- Sensors can be disconnected, spoofed, delayed or faulty.
- Physical tamper detection can be bypassed and is not a substitute for cryptographic protection.
- AI anomaly detection can miss attacks and produce false alarms; it is supplementary, never the sole security boundary.

## 3. Defence-in-depth architecture

### Layer A — Hardware root of trust

**Requirements**
- Select a dedicated secure element or equivalent hardware-backed key store from a supplier that passes PUI89 origin, ownership/control, provenance and commercial-use review.
- Generate device private keys inside the secure boundary where supported; prohibit exporting private keys in plaintext.
- Bind device identity and firmware verification to hardware-backed trust anchors.
- Protect debug/test interfaces; disable production debug access or require authenticated, logged, time-limited service authorisation.
- Keep security-critical electronics physically separated from user storage and protect service access against casual probing.
- Evaluate enclosure tamper switches or conductive tamper loops only as detection inputs; do not claim tamper-proof construction.

**Acceptance evidence**
- Component datasheet and supplier/provenance record.
- Key-generation and key-export test.
- Debug-lock verification on production-equivalent hardware.
- Tamper-input fault-injection results and documented limitations.

**Status:** Proposed; component not selected or integrated.

### Layer B — Secure boot and firmware integrity

**Requirements**
- Establish a verified boot chain from immutable or hardware-protected root of trust through bootloader to operating system and security-relevant applications.
- Verify cryptographic signatures before executing firmware, configuration bundles and model packages that can affect security or movement.
- Enforce anti-rollback for security-sensitive firmware versions.
- Reject unsigned, altered, expired or incorrectly targeted update packages.
- Use an A/B or equivalent recoverable update design where feasible; never resume motion automatically after update or recovery.
- Keep development signing keys separate from release keys; protect release keys in controlled hardware-backed storage.
- Provide a documented, authenticated recovery procedure and record firmware version and integrity state.

**Acceptance evidence**
- Positive and negative signature-verification tests.
- Modified-image rejection test.
- Downgrade/rollback rejection test.
- Interrupted-update recovery test.
- Boot-chain and key-management design review.

**Status:** Proposed; no secure boot or OTA implementation is claimed.

### Layer C — Communications and pairing

**Requirements**
- Use modern authenticated encrypted transport (TLS 1.3 or an equivalent reviewed protocol) for IP connections.
- For BLE, require LE Secure Connections with authenticated pairing where the user experience and hardware support it; avoid legacy Just Works pairing for privileged operations.
- Do not expose unauthenticated control, diagnostic or update services.
- Use unique per-device credentials; no shared fleet-wide default passwords or embedded universal secrets.
- Require explicit owner approval and clear local indication when enrolling a new controller.
- Bind privileged commands to an authenticated, authorised session and fresh anti-replay protection.
- Rate-limit pairing, login and sensitive command attempts; use temporary lockout with safe recovery rather than permanent denial of service.
- Disable unused radios and services; provide a user-visible way to disable optional connectivity without disabling essential local safety controls.
- Treat network loss as an expected condition; retain safe local operation and manual control.

**Acceptance evidence**
- Pairing and re-pairing tests.
- Unauthenticated command rejection.
- Replay, session-expiry and rate-limit tests.
- Radio/service inventory and disabled-port scan.
- Network-loss behaviour test.

**Status:** Proposed; wireless hardware and protocol stack not selected.

### Layer D — Identity, authorisation and owner control

**Requirements**
- Prefer passkeys/WebAuthn or equivalent phishing-resistant authentication for owner accounts where supported.
- Require step-up authentication for ownership transfer, adding administrators, changing privacy/security settings, exporting sensitive history, and authorising firmware/service actions.
- Apply least privilege: owner, temporary service technician and read-only support roles must be distinct.
- Make ownership transfer revoke previous owner credentials and pairing relationships.
- Provide a lost-phone procedure to revoke sessions and rotate/re-establish device credentials.
- Require local physical confirmation for high-impact operations when practical.
- Never allow remote users, AI agents or voice commands to open a physical camera privacy shutter.

**Acceptance evidence**
- Role/permission matrix.
- Lost-device and ownership-transfer exercises.
- Session revocation and credential rotation tests.
- Verification that remote commands cannot override physical privacy controls.

**Status:** Proposed; account and app integration not verified.

### Layer E — Data protection and privacy

**Requirements**
- Encrypt sensitive data at rest using authenticated encryption and keys protected by the hardware root of trust where available.
- Encrypt data in transit; authenticate both endpoints.
- Minimise collection and retention. Do not retain raw images, audio or precise location longer than the owner-selected purpose requires.
- Keep security logs free of passwords, tokens, private keys, unnecessary images and full location histories.
- Separate security/diagnostic records from personal travel content and apply access controls to both.
- Provide owner-visible data export and deletion controls, subject to clearly disclosed recovery and legal constraints.
- Keep essential device functions local-first; no mandatory cloud dependency.
- Enforce the existing physical camera privacy-shutter requirement: CLOSED means the image stream is unavailable to perception, recording, storage, transmission and remote viewing. AI or remote services must never open it.

**Acceptance evidence**
- Data-flow and retention inventory.
- Encryption-at-rest and in-transit verification.
- Log inspection for secret/personal-data leakage.
- Camera shutter closed-state negative tests.
- Owner deletion/export tests.

**Status:** Requirements documented; implementation not verified.

### Layer F — Intrusion detection, tamper response and audit

**Requirements**
- Start with deterministic security controls: allowlisted services, authenticated commands, signed software, access-control checks, rate limits and integrity monitoring.
- Add anomaly detection only as a supplementary layer for unusual pairing, repeated authentication failures, unexpected configuration changes, abnormal service activity, firmware integrity alerts and sensor/network inconsistencies.
- Treat AI-generated security scores as advisory evidence, not proof of compromise or proof of safety.
- Record timestamped, integrity-protected, privacy-minimised security events.
- Notify the owner through a trusted local channel where possible; do not rely only on cloud push notifications.
- On suspected compromise, isolate the affected optional interface or service, revoke the relevant session, preserve essential local controls, and request owner review.
- Never automatically disable the physical emergency stop, manual handling, or independent safety supervisor.
- Do not claim that a tamper switch, alarm or AI detector prevents all physical or cyber attacks.

**Minimum event classes**
- Unknown pairing/enrolment attempt.
- Authentication failure threshold reached.
- Privileged command denied.
- Firmware signature or integrity failure.
- Secure boot or anti-rollback failure.
- Debug/service interface access.
- Enclosure tamper input change.
- Unexpected radio/service activation.
- Security log integrity failure.
- Repeated sensor or communication fault relevant to security.

**Acceptance evidence**
- Defined event catalogue and severity mapping.
- False-positive/false-negative evaluation using controlled test cases.
- Log integrity and privacy review.
- Alert delivery and offline fallback tests.
- Compromise-containment tabletop and technical exercises.

**Status:** Proposed; no intrusion detector or tamper sensor implemented.

### Layer G — Recovery and resilience

**Requirements**
- Provide a documented recovery-to-known-good process using authenticated, signed firmware.
- Revoke compromised sessions and rotate credentials after a confirmed incident.
- Preserve a minimal, safe local mode when optional connectivity or AI services are unavailable.
- After reset, update, crash or suspected compromise, run self-checks and enter NOT READY until critical checks pass.
- Never automatically resume movement after a security fault, firmware recovery or unexpected restart.
- Require owner/local confirmation before leaving a security-related safe state.
- Keep a versioned incident and recovery record without retaining unnecessary personal data.

**Acceptance evidence**
- Recovery from corrupted firmware/configuration.
- Credential revocation and re-enrolment exercise.
- Offline and network-loss test.
- Restart-to-safe-state test.
- Recovery record and rollback review.

**Status:** Proposed; recovery implementation not verified.

## 4. Security state machine

| State | Meaning | Required behaviour |
|---|---|---|
| SECURE_READY | Integrity and required controls pass | Permit only authenticated, authorised functions |
| DEGRADED | Optional security component or network unavailable | Disable affected optional function; preserve local safety controls |
| SUSPECTED_INTRUSION | Suspicious activity detected, not yet confirmed | Restrict affected interface/session, log evidence, notify owner |
| COMPROMISE_CONFIRMED | Integrity/authentication failure confirmed | Isolate affected subsystem; prohibit privileged/movement commands pending recovery |
| RECOVERY_REQUIRED | Known-good state must be restored | Authenticated recovery; no automatic motion |
| UNKNOWN | Evidence insufficient or security monitor unavailable | Do not report secure; disable affected high-risk function and request inspection |

A green/secure indicator must never be shown when required integrity checks are missing, stale or failed. UNKNOWN is distinct from SECURE_READY.

## 5. Safe response rules

- Cybersecurity response must not create a physical hazard. A suspected attack must not cause abrupt uncontrolled movement.
- If a privileged movement command is unauthenticated or fails integrity checks, reject that command.
- If the motion-control subsystem may be compromised, inhibit powered movement through an independent safety supervisor and require local/manual recovery.
- Keep the physical emergency stop effective regardless of software, network or account state.
- Maintain manual handling and safe power-off procedures.
- Do not erase logs or personal data automatically as an incident response; preserve minimal security evidence and follow owner-controlled retention rules.

## 6. Secure development and supply-chain requirements

- Maintain a Software Bill of Materials (SBOM) for firmware, operating system, libraries, models and build tools.
- Record component name, version, source, licence, supplier, provenance, update channel and known vulnerability status.
- Review vulnerability advisories before each release and define remediation deadlines by severity.
- Pin dependencies and verify integrity; prohibit unreviewed binaries and opaque remote update dependencies.
- Require code review, reproducible build evidence where feasible, signed release artifacts and a rollback plan.
- Keep secrets out of source control, issue reports, logs and public documentation.
- Review hardware, sensor, secure-element, compute and infrastructure origin/control under PUI89's current supplier restrictions; unresolved provenance is HOLD.
- Open-source or free availability does not itself establish commercial-use rights, security or suitability.

## 7. Minimum verification plan

| ID | Test | Pass condition | Status |
|---|---|---|---|
| CY-01 | Unsigned firmware | Rejected before execution | NOT RUN |
| CY-02 | Modified firmware | Integrity/signature check fails closed | NOT RUN |
| CY-03 | Downgrade attempt | Prohibited security rollback rejected | NOT RUN |
| CY-04 | Unauthenticated wireless command | No privileged action occurs | NOT RUN |
| CY-05 | Pairing abuse/rate limit | Attempts constrained; owner recovery remains possible | NOT RUN |
| CY-06 | Replayed privileged command | Rejected as stale/replayed | NOT RUN |
| CY-07 | Lost phone/session revocation | Old session can no longer control or read protected data | NOT RUN |
| CY-08 | Data-at-rest inspection | Sensitive records encrypted; keys not exposed | NOT RUN |
| CY-09 | Camera shutter CLOSED | No image capture, inference, storage or transmission | NOT RUN |
| CY-10 | Debug interface | Production access disabled or authenticated and logged | NOT RUN |
| CY-11 | Tamper input | Event recorded; no unsafe motion response | NOT RUN |
| CY-12 | Network loss | Local essential controls and safe state remain available | NOT RUN |
| CY-13 | Security fault/restart | Returns to NOT READY/SAFE state; no automatic movement | NOT RUN |
| CY-14 | Recovery package | Only authenticated known-good recovery accepted | NOT RUN |
| CY-15 | SBOM and vulnerability review | Release dependencies inventoried and reviewed | NOT RUN |

No test in this table is represented as executed or passed.

## 8. Implementation sequence

1. **P0 — Requirements and threat model:** approve assets, trust boundaries, owner roles, safety interactions and privacy data flows.
2. **P1 — Hardware/boot foundation:** shortlist compliant secure element and MCU/SoC; design secure boot, protected key storage and debug policy.
3. **P2 — Communications and identity:** select authenticated BLE/IP profiles, pairing flow, owner roles, session revocation and rate limits.
4. **P3 — Data and privacy:** define encryption, retention, deletion, logging and shutter-state enforcement.
5. **P4 — Detection and recovery:** deterministic intrusion controls, event logging, optional anomaly detection, safe isolation and signed recovery.
6. **P5 — Verification:** threat-led test plan, negative tests, fault injection, independent review and controlled prototype testing.

**Resource constraint:** This document authorises no purchase, paid service, cloud subscription, hosted GPU or hardware order. Component selection remains subject to PUI89's zero-cost research constraint and explicit approval.

## 9. Standards and reference baselines

Use the current applicable editions and verify applicability before claiming compliance:

- NISTIR 8259A, IoT Device Cybersecurity Capability Core Baseline.
- NIST SP 800-193, Platform Firmware Resiliency Guidelines.
- NIST SP 800-218, Secure Software Development Framework (SSDF).
- ETSI EN 303 645, Cyber Security for Consumer Internet of Things.
- Bluetooth Core Specification security provisions for LE Secure Connections.
- IETF TLS 1.3 (RFC 8446) for authenticated encrypted IP transport.
- OWASP Internet of Things (IoT) guidance and OWASP MASVS for any companion mobile application.

Listing a standard is not a certification or compliance claim. A compliance assessment requires a scoped product configuration, evidence and competent review.

## 10. Decision and evidence boundary

**Decision:** ADD this cybersecurity architecture to the NOMAD engineering requirements baseline, subject to product-owner review.

**Document status:** DOCUMENTED.  
**Hardware implementation:** NOT YET IMPLEMENTED.  
**Firmware/app integration:** NOT YET IMPLEMENTED.  
**Security testing:** NOT RUN.  
**Independent security review:** NOT RUN.  
**Certification/compliance:** NOT CLAIMED.

The architecture is a design baseline and verification plan. It does not guarantee that NOMAD is unhackable or secure against every attacker.
