# PUI89 Global Real-Media Intake & Training Gate Addendum v1.0

**Status:** Proposed in existing Wave 36 Draft PR; documentation change only.  
**Scope:** Six products, 12 research topics, real still images, original video, synchronized sensor streams, and lawful derived frames.  
**Operating rule:** Maximize lawful zero-cost acquisition globally, excluding China-origin and China-controlled resources. No paid datasets, subscriptions, APIs, cloud GPU, purchases, Kaggle, or bulk media in GitHub.

## 1. Correct separation of gates

**Gate A — lawful acquisition and quarantine.** This gate decides whether PUI89 may obtain and store a copy. It does NOT decide whether PUI89 may train on it.

- **A-PASS / QUARANTINE:** A public or otherwise authorized download/copy is clearly permitted; no known prohibited origin/control; source terms and access conditions are recorded. Download original files to restricted Quarantine, inventory and hash them.
- **A-HOLD / RESTRICTED QUARANTINE:** Copying appears lawful, but AI-training rights, exact provenance, capture-device origin, privacy, third-party rights, or license interpretation is unresolved. A copy may be retained only if the copying itself is permitted. No training, evaluation, inference benchmark, redistribution, or public release.
- **A-METADATA-ONLY:** Download/copy permission is unclear, access requires uncompleted approval, or the site terms do not clearly authorize copying. Record URL and evidence only; do not fetch the binary.
- **A-REJECT:** Known prohibited China-origin/control; copying/access is unlawful or expressly prohibited; source is malicious/unsafe; or the source's terms clearly prohibit acquisition. Do not acquire.

**Gate B — commercial AI use approval.** A batch may enter training/evaluation only after all checks below pass:
1. A-PASS acquisition record and verified source/rightsholder chain.
2. Explicit permission compatible with commercial ML training, evaluation, adaptation and intended model/product use. “Free download” or “commercial use” alone is insufficient if ML, text/data mining, adaptation or downstream model use is restricted.
3. Non-China origin/control confirmed for publisher, dataset, capture platform, robot/vehicle, sensors, hosting/control plane and material upstream dependencies. Unknown material origin = HOLD, not assumed safe.
4. Privacy, consent, publicity, biometric, location and third-party-content review completed; minimize/redact where required and lawful.
5. License obligations documented: attribution, notices, ShareAlike/copy-left propagation, database rights, no-derivatives limits, redistribution restrictions and model/output implications.
6. Data quality, task relevance, annotation quality, provenance and leakage-safe split plan reviewed.
7. Founder approval recorded once per homogeneous dataset batch and named experiment.

**Gate C — experiment release.** Confirm model/tool/code licenses, approved compute (local/free only), reproducible config, dataset version/hash, train/validation/test separation, safety limits and rollback. No training run until Gate B and C are recorded as PASS.

## 2. License decision rules

- **Usually eligible for Gate B review:** CC0 and CC BY 4.0, subject to underlying rights, privacy, provenance and attribution checks.
- **Conditional:** CC BY-SA / ODbL / other ShareAlike or database licenses. Legal review must determine whether obligations affect transformed datasets, annotations, weights, model distribution or product delivery. Do not assume the model is automatically or never covered.
- **HOLD / generally unsuitable for training:** CC BY-ND, unclear/custom terms, “research use”, click-through terms not reviewed, or missing underlying image rights. No-derivatives restrictions are incompatible with ordinary image transformation/annotation unless the exact planned use is confirmed permitted.
- **REJECT for commercial PUI89 training:** CC BY-NC, CC BY-NC-SA, CC BY-NC-ND, research-only/non-commercial licenses, or paid commercial licenses without approved purchase.
- A repository's code license does not license the underlying media. A paper's open-access license does not automatically license its dataset.

## 3. Intake efficiency rules

- Screen at dataset/batch level; sample-check files and metadata. Do not demand per-image manual review when one clear license and consistent provenance covers the whole batch.
- Run products and topics independently. Do not wait for all 6 products or all 12 topics.
- Download lawful, manageable batches in priority order; partial dataset selection is allowed when the repository permits it.
- Preserve originals. Every extracted frame, resized image, crop, annotation or augmentation gets a parent-file link and derived-file hash.
- Do not infer video rights from still-image rights or vice versa.
- No bypassing login, access-request, rate-limit, robots, DRM, paywall or click-through restrictions.
- GitHub stores policy, metadata, manifests and code only—not bulk image/video binaries.
- Record UNKNOWN honestly. Unknown rights/provenance blocks Gate B but does not block a lawful A-HOLD quarantine copy.

## 4. Minimum batch manifest

Product/topic IDs; dataset title; canonical URL; publisher/rightsholder; country; acquisition timestamp; exact license/version and archived terms evidence; download/copy basis; source version; capture device/robot/vehicle/sensor and origin/control; file names/types/sizes; SHA-256; privacy/security review; annotation schema; A decision; B decision; C approval; storage locator; reviewer; notes and exclusions.

## 5. Status vocabulary

DISCOVERED → ACCESS-CHECKED → A-PASS or A-HOLD or A-METADATA-ONLY or A-REJECT → QUARANTINED → HASHED → RIGHTS-REVIEW → GATE-B-PASS → GATE-C-PASS → TRAIN-APPROVED → TRAINED → TESTED → VALIDATED.

No status may be skipped or inferred. Documentation-only work is not intake. A source link is not a downloaded file. A hash must be computed from the actual bytes.

## 6. Operational blocker

A permitted binary download/transfer route and a persistent restricted Quarantine destination are required for actual media intake. If unavailable, continue discovery and gate screening, but report **0 binary files imported**. Do not represent GitHub PRs or source registers as completed media intake.

## 7. Global-source screening rule

Search worldwide across universities, public research repositories, government portals, manufacturer datasets, standards bodies and open-data platforms. Exclude China-origin or China-controlled resources. Screen source owner, capture platform, sensors, hosting and upstream dependencies—not merely the country where a dataset was uploaded.

**This addendum supersedes any wording that requires full Gate B clearance before a lawfully copied file can enter restricted Quarantine. It does not relax the requirement for Gate B and Gate C before training.**


---

# AI NOMAD — Global Media Intake Register v1.0

**Topic scope:** P07 wheel-ground interaction and mobility perception; P08 traversability, obstacle and mobility-failure prediction for a compact four-wheel suitcase robot.

## Candidate sources and decisions

| Source | Evidence / fit | Gate A | Gate B / training |
|---|---|---|---|
| Verti-Wheelers, George Mason University Dataverse — https://dataverse.orc.gmu.edu/dataset.xhtml?persistentId=doi:10.13021/ORC2020/QSN50Q | Real teleoperated wheeled-robot demonstrations on vertically challenging terrain; dataset marked CC0 1.0; individual ROS bag files are publicly listed. Strong auxiliary terrain/mobility fit. | A-HOLD until bag contents, capture platform/sensor origin and file-level access terms are inspected. Public file listing does not mean downloaded. | Potential Gate B candidate after hardware provenance and content/privacy checks. |
| DROID — https://droid-dataset.github.io/ | Real camera robot manipulation trajectories, CC BY 4.0 as stated by project; not a suitcase mobility dataset. | A-HOLD pending robot/camera provenance. | Auxiliary visual perception only after Gate B. |
| INS indoor SLAM — https://ins-dataset.github.io/ | RGB-D/LiDAR indoor robot sequences, but non-commercial license. | A-METADATA-ONLY. | REJECT for commercial training. |

## Required acquisition profile

Prioritize real four-wheel platform data: tile joints, thresholds, ramps, curbs, rough pavement, carpet, wet floors, wheel slip, caster vibration, obstacle contact and safe stopping. NOMAD is a suitcase companion, not a stair-climbing robot; do not use unrelated quadruped locomotion as product proof. Separate transferable perception from platform-specific dynamics.

Split by route, surface, session and platform. Record wheel configuration, payload and camera pose if the source supplies them.

**Current evidence:** candidates only. No binary import, SHA-256, training or validation is claimed.
