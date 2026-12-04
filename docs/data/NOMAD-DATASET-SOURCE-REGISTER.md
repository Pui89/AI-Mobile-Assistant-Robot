# AI NOMAD — Dataset & Media Source Register

**Status:** Candidate screening only. No source below has been downloaded, approved for training, or admitted to a PUI89 pipeline.

## 1. Screening rules

- Assess the exact dataset release and every media/model/code component separately.
- Commercial use alone is not enough: verify the intended ML training, modification, derived-output, redistribution and product-deployment rights.
- Preserve attribution and any ShareAlike obligations. If obligations conflict with PUI89's intended product distribution, hold or exclude.
- Record publisher, source URL, release/version, retrieval date, licence text/version, rights-holder, origin, checksum, intended task, consent/privacy review and reviewer.
- Never treat a platform badge, mirror's metadata, aggregator licence or repository-level code licence as proof of rights for every underlying asset.
- No downloads, model pulls, account creation, paid access or compute are authorized by this register.

## 2. Initial candidate screening

| Source | Real / simulated | NOMAD relevance | Publicly stated rights | Screening decision | Important boundary |
|---|---|---|---|---|---|
| [TartanGround — official site](https://tartanair.org/tartanground/) | Simulated | Ground-robot navigation; stereo 360° imagery, depth, semantic labels, LiDAR, IMU, pose and occupancy | CC BY 4.0 dataset; MIT toolkit | **CANDIDATE — SIMULATION ONLY** | Useful for simulation baselines and pipeline testing, not evidence of real-world performance. Verify exact release files and attribution before use. |
| [TartanAir V2 — official docs](https://tartanair.org/) | Simulated | RGB/video, depth, segmentation, pose, LiDAR, IMU, fisheye/panorama and SLAM/navigation | CC BY 4.0 dataset; MIT toolkit | **CANDIDATE — SIMULATION ONLY** | Do not label rendered scenes as real footage. Verify the specific release and included assets. |
| [GrandTour — official dataset site](https://grand-tour.leggedrobotics.com/) | Real robot recordings (ANYmal quadruped) | Multimodal perception, sensor calibration, indoor/outdoor and environmental robustness | Website states CC BY-SA 4.0; ETH Research Collection metadata states “In Copyright — Non-Commercial Use Permitted” | **ON HOLD — RIGHTS CONFLICT** | Do not download or use for commercial training until the rights holder resolves the conflict in writing for the exact release. Also a legged robot dataset, not a four-wheel NOMAD dataset. |
| [Open Images — official dataset README](https://github.com/openimages/dataset/blob/main/READMEV2.md) | Real photographs | Generic object/scene detection pretraining or evaluation | Annotations CC BY 4.0; images listed as CC BY 2.0, but publisher says verify each image licence | **ON HOLD — ITEM-LEVEL REVIEW** | No blanket clearance. Every selected image needs its own source/licence verification; assess people/privacy and intended ML use. |
| [Berkeley GNM / RECON catalog](https://www.tensorflow.org/datasets/catalog/berkeley_gnm_recon) | Real wheeled-robot navigation recordings | Navigation imagery, trajectories and cross-robot generalization | Exact original dataset asset licence not established by the catalog page reviewed | **ON HOLD — LICENCE UNVERIFIED** | Do not infer licence from a TFDS wrapper or another repackaging. Obtain and verify original publisher terms and source asset rights first. |
| [Berkeley GNM / Cory Hall catalog](https://www.tensorflow.org/datasets/catalog/berkeley_gnm_cory_hall) | Real indoor hallway robot recordings | Indoor corridor navigation and perception | Exact original dataset asset licence not established by the catalog page reviewed | **ON HOLD — LICENCE UNVERIFIED** | Same rule: locate original rights statement for the exact assets before any download or use. |
| [Hugging Face mobile-robot-navigation-and-mobile-manipulation package](https://huggingface.co/datasets/williamTLmiller/mobile-robot-navigation-and-mobile-manipulation) | Mixed real datasets | Discovery index for wheeled and mobile-manipulation datasets | This packaged collection states CC BY-NC 4.0 | **EXCLUDED — THIS PACKAGE** | Non-commercial package licence conflicts with PUI89's commercial-use-only rule. Individual upstream datasets must be reviewed independently from their original publishers. |

## 3. First execution order

1. Start with TartanGround and TartanAir V2 as **simulation-only candidates**, after item/release checks. Use them to test loaders, annotations, split logic and metrics without confusing simulated and real evidence.
2. Resolve GrandTour's conflicting rights statement with its rights holder before any use. No workaround through a mirror.
3. Review original publisher terms for GNM/RECON and Cory Hall. Keep both on hold until explicit commercial ML rights are found.
4. If Open Images is considered, create an item-level manifest for each image and verify its own source and licence; otherwise do not intake it.
5. Prioritize collecting PUI89-owned NOMAD footage later under a written capture protocol, consent/privacy controls and a documented rights grant.

## 4. Required intake record

Use one row per exact asset or dataset release. Required fields:

- `asset_id`, `source_name`, `source_url`, `publisher`, `release_version`
- `real_or_simulated`, `modality`, `intended_task`, `capture_environment`
- `rights_holder`, `licence_name`, `licence_version`, `licence_url`
- `commercial_use`, `ml_training`, `modification`, `derived_outputs`, `redistribution`, `deployment`
- `attribution_requirements`, `sharealike_requirements`, `privacy_consent_review`
- `origin_review`, `retrieval_date`, `checksum`, `reviewer`, `decision`, `decision_rationale`

Allowed decisions: **APPROVED**, **ON HOLD**, **EXCLUDED**. A candidate is not approved merely because a licence appears permissive; the exact assets and all relevant rights must be checked.

## 5. Evidence separation

Maintain separate buckets:
- **REAL-WORLD** — recorded physical environments and robot/sensor runs.
- **SIMULATION** — rendered or synthetic environments, trajectories and sensor outputs.
- **PUI89-CAPTURED** — footage and sensor logs captured by PUI89 under documented permissions.
- **REFERENCE-ONLY** — literature figures, product photos or web media not cleared for training.

Never combine these buckets without explicit labels in metadata, experiment reports and publication figures.

## 6. Current status

This register records a desktop rights-screening pass only. No data have been downloaded or ingested. No dataset is yet approved for NOMAD training. The next gate is exact-release rights verification, followed by a small, controlled metadata/sample inspection only after approval.
