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


## 7. Rights-review update — real-world mobile-robot sources

This section records a later review of publisher pages and dataset cards. **CANDIDATE** means the public metadata indicates a potentially compatible licence; it is not final PUI89 approval to ingest, train or deploy. Verify the exact release files, licence notice, upstream provenance, third-party rights and origin before any intake.

| Source | Public evidence reviewed | NOMAD relevance | Current decision | Remaining gate |
|---|---|---|---|---|
| [Husky UAL LiDAR-Inertial Dataset](https://w3.ual.es/~jlblanco/datasets/husky-ual-lidar-inertial-dataset/) / [Hugging Face release](https://huggingface.co/datasets/jlblancoc/ual-husky-campus) | Publisher states CC BY 4.0 for all sequences; exact release lists ROS 2 MCAP, Ouster OS0-32, Velodyne VLP-16 (first two sequences), Point Grey Bumblebee2 stereo, Ouster IMU, HandsFree 9-axis IMU by Taobotics, wheel odometry, u-blox GNSS and NovAtel in calibration. Latest HF release says faces and plates blurred. Sequence archives range 9.0–69.1 GB; the MOLA tutorial subset is 74 MB in tutorial docs (69 MB on publisher page). | **High** — real wheeled navigation, campus paths, pedestrians, sensor fusion and ground-truth evaluation. | **ON HOLD — CHINA-ORIGIN SENSOR CHANNEL** | Taobotics is a Shenzhen, China supplier; dataset includes its HandsFree IMU topic (/a200_0812/taobotics/imu). Not eligible as-published under PUI89's China-origin supplier restriction. Consider only a topic-filtered subset excluding Taobotics data and all dependent calibration/derived outputs, if the policy permits; verify exact file manifest, other supplier origins, attribution and privacy first. No download authorized. |
| [Berkeley GNM RECON — LeRobot dataset card](https://huggingface.co/datasets/lerobot/berkeley_gnm_recon) | LeRobot card displays Apache-2.0 metadata; 11,834 episodes, 3 fps, 160×120 video, state/action records. The original RECON publisher page describes the dataset but the reviewed page does not establish a licence for the underlying recordings. | **High** — real wheeled robot navigation trajectories and low-resolution video. | **ON HOLD — UPSTREAM RIGHTS UNVERIFIED** | Apache-2.0 on a converted/repackaged card is not proof that the original recordings were relicensed. Obtain explicit rights evidence covering the underlying data and ML/commercial use. |
| [Berkeley GNM Cory Hall — LeRobot dataset card](https://huggingface.co/datasets/lerobot/berkeley_gnm_cory_hall) | LeRobot card displays Apache-2.0 metadata; 7,331 episodes, 5 fps, 86×64 video, state/action records. The reviewed upstream GNM materials identify Cory Hall as a constituent dataset but do not establish a separate licence for those underlying recordings. | **Medium–High** — real wheeled navigation in an indoor hall, but low image resolution and RC-car platform differ from NOMAD. | **ON HOLD — UPSTREAM RIGHTS UNVERIFIED** | Apache-2.0 on a converted/repackaged card is not proof that the original recordings were relicensed. Obtain explicit rights evidence covering the underlying data and ML/commercial use. |
| [Málaga Urban Dataset](https://w3.ual.es/~jlblanco/datasets/malaga-urban-dataset/) | Publisher states CC BY 4.0; real urban vehicle data, stereo at 20 fps, five laser scanners and GPS/IMU; 36.8 km. Raw stereo image package is listed at 47.7 GB. | **Medium** — outdoor perception, visual odometry, dynamic urban scenes; not a mobile-assistant robot dataset. | **ON HOLD — PRIVACY / SCOPE REVIEW** | Confirm privacy and third-party image rights for exact image subsets, attribution, origin and intended ML use. Do not download the 47.7 GB package as part of this review. |
| [Omnidirectional Mobile Robot Dataset — DaRUS](https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/darus-1845) | Dataset metadata states CC BY 4.0 and describes real experimental input/output data for an omnidirectional mobile robot; core MAT files are marked restricted / request access. | **Medium–High** — useful for mobile-base dynamics and regression, but not image/video perception. | **ON HOLD — ACCESS RESTRICTED** | Request and review the actual file access terms and rights-holder confirmation before obtaining restricted files. Public metadata alone is not the training data. |
| [GrandTour](https://grand-tour.leggedrobotics.com/) / [ETH Research Collection record](https://www.research-collection.ethz.ch/items/a4bf4f1b-e536-483e-9396-f8aee248bcee) | Official dataset site states CC BY-SA 4.0 with commercial reuse; ETH catalogue record states “In Copyright — Non-Commercial Use Permitted” and is marked in review state. | **Medium** — rich real-world quadruped sensing, but not a wheeled platform. | **ON HOLD — RIGHTS CONFLICT** | Obtain written clarification from the rights holder / repository for the exact release. No use until resolved. |

### Correct interpretation of the Hugging Face aggregate package

The [mobile-robot-navigation-and-mobile-manipulation aggregate](https://huggingface.co/datasets/williamTLmiller/mobile-robot-navigation-and-mobile-manipulation) displays **CC BY-NC 4.0 for that package**. Its source table separately lists Apache-2.0 for the LeRobot GNM RECON and Cory Hall source datasets. Therefore:
- **EXCLUDED:** use or redistribution of the aggregate package under its CC BY-NC terms for PUI89 commercial work.
- **ON HOLD:** the individual LeRobot cards display Apache-2.0, but that metadata alone does not establish rights to the underlying Berkeley recordings. Keep both datasets out of PUI89 commercial training until the original rights holder or authoritative release terms confirm the data licence and ML/commercial scope.
- Do not copy aggregate-package files or metadata into a commercial pipeline merely because an upstream source is permissively licensed. Confirm file provenance and the scope of each licence.

## 8. Metadata-only intake status

Public metadata has been recorded for the candidates above. This is not a raw-data intake:
- No image, video, ROS bag, MAT file, model or dataset archive has been downloaded.
- No sample frames have been extracted or labelled.
- No dataset has been approved for model training or product deployment.
- No paid access, compute, account or purchase has been used.
- Origin review remains pending for every candidate; do not infer supplier or hardware origin from the publisher's country.

**Next gate:** complete exact-release provenance, licence-file and origin checks. Only then prepare a small sample-inspection plan specifying files, size, permitted processing, privacy controls and checksums before any download.


## 9. Provenance audit correction — Berkeley GNM derivatives

A stricter source-level review changes the screening decision for both LeRobot derivatives:

- [RECON original publisher page](https://rail.eecs.berkeley.edu/datasets/recon-navigation/) describes the original real-world trajectories and links to a large download, but the page reviewed does not state a dataset licence or grant commercial ML-training rights.
- The [Berkeley GNM technical report](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2024/Archive/EECS-2024-166.pdf) identifies RECON and Cory Hall as constituent navigation datasets. This establishes research provenance, not a licence grant for each underlying recording.
- The LeRobot cards for [GNM RECON](https://huggingface.co/datasets/lerobot/berkeley_gnm_recon) and [Cory Hall](https://huggingface.co/datasets/lerobot/berkeley_gnm_cory_hall) display Apache-2.0 metadata. A card-level licence on a converted dataset is insufficient by itself to prove that the original video/trajectory assets were relicensed by their rights holders.
- Therefore both records are **ON HOLD — UPSTREAM RIGHTS UNVERIFIED**. Do not download, ingest, train on, or redistribute them for PUI89 until written permission or authoritative original-release terms cover the exact recordings and intended commercial ML use.
- The separate CC BY-NC aggregate package remains **EXCLUDED**.

### Husky UAL provenance boundary

The Husky UAL publisher identifies the dataset author and University of Almería context, describes six real Clearpath Husky sequences and the sensor/ROS 2 recording setup, and states CC BY 4.0 for all sequences. This is a stronger, source-level rights signal than a converted-card badge. However, it does not by itself establish the country of origin of every sensor/component or clear any third-party rights beyond the publisher's stated dataset licence. Keep **CANDIDATE — RIGHTS INDICATED** until the exact release files, notices, hardware/supplier origins and residual privacy are checked. No raw data download is authorized.

**No-change evidence boundary:** this audit used public pages and metadata only. No raw dataset, image, video, ROS bag, model or archive was downloaded. No sample was inspected and no source is approved for training or deployment.


## 10. Husky UAL — exact-release and supplier-origin audit (2026-12-05)

### Exact release and data-size inventory

The publisher's current page links to the Hugging Face dataset jlblancoc/ual-husky-campus. The release includes six campus sequences, a calibration sequence, calibration files, RTK antenna ground truth, an evaluation script and a MOLA tutorial subset. Published archive sizes are substantial: sequence 00 9.0 GB; 01 23.4 GB; 02 14.2 GB; 03 57.0 GB; 04 69.1 GB; 05 38.4 GB; calibration 12.9 GB. The tutorial subset is stated as 74 MB by the MOLA tutorial (the publisher lists a 69 MB download for the related wheels/IMUs/GNSS subset). These are published sizes, not downloads performed by PUI89.

The 74 MB tutorial subset contains at least wheel odometry, a HandsFree/Taobotics IMU topic and the Ouster LiDAR's embedded IMU topic. The Taobotics topic is /a200_0812/taobotics/imu; the Ouster topic is /a200_0812/ouster/imu. A filtered size cannot be estimated reliably without inspecting the archive, which is not authorized yet.

### Hardware/supplier origin findings

| Component | Publicly identified supplier / corporate location | Origin-screen result |
|---|---|---|
| Husky A200 platform | Clearpath Robotics, Ontario, Canada; acquired by Rockwell Automation (US) in 2023 | No China origin indicated for platform supplier; actual manufacturing origin of this specific unit not published |
| Ouster OS0-32 / OS1-128 | Ouster, headquartered San Francisco, US | Supplier headquarters US; manufacturing origin of this exact unit not established |
| Velodyne VLP-16 | Velodyne (US; later combined with Ouster) | Supplier origin US; exact unit manufacturing origin not established |
| Bumblebee2 stereo camera | Point Grey Research, Canada (Bumblebee2 product family) | Supplier origin Canada; exact unit manufacturing origin not established |
| HandsFree 9-axis IMU | Taobotics / Shenzhen Taobotics company, Shenzhen, China | **China-origin supplier confirmed**; exact IMU model in the recording is not specified on the dataset page |
| u-blox ZED-F9P / u-blox 7 GNSS | u-blox, Switzerland | Supplier headquarters Switzerland; exact unit manufacturing origin not established |
| NovAtel SPAN-IGM-A1 calibration receiver | NovAtel, Canada; part of Hexagon (Sweden) | Supplier origin Canada/Sweden corporate group; exact unit manufacturing origin not established |
| Robot PC and some auxiliary components | Model/vendor not specified by dataset publisher | **Origin unresolved** |

Supplier headquarters/corporate origin is not proof of country of manufacture for a particular serial-numbered component. Record this as an origin screen, not a full bill-of-materials certification.

### Decision and permitted next step

**Decision: ON HOLD — CHINA-ORIGIN SENSOR CHANNEL.** The full published dataset must not be treated as cleared for PUI89 intake because it includes data from a China-origin Taobotics IMU. The dataset itself was recorded in Spain and has a publisher-stated CC BY 4.0 licence; the concern is the known hardware/supplier channel and the still-unverified origins of some components, not the dataset's country of recording.

A possible restricted path is to evaluate only non-Taobotics topics (for example, wheel odometry and Ouster IMU), and remove the Taobotics IMU stream plus any calibration, fused estimates or labels dependent on it. This path remains **NOT APPROVED** until the PUI89 origin policy permits channel-level exclusion and the exact file contents are reviewed. The small tutorial subset is not authorized for download by this register.

### Privacy and evaluation caveats

The current Hugging Face release says faces and licence plates are blurred and the result was manually reviewed. The publisher notes that earlier server-hosted bags had faces blurred only; use the current release only if later authorized. Ground-truth RTK coverage varies by sequence (reported 19–92% while moving), so missing RTK epochs must not be treated as valid ground truth. The autonomous navigation sequence reached 8 of 15 operator-issued goals; this is a recorded experiment, not a validated NOMAD performance claim.

## 11. Alternative real-world AMR source — SEW Multimodal AMR

[SEW-Eurodrive documentation repository](https://github.com/SEW-Eurodrive-Open-Source/Multimodal_AMR_dataset) describes an EFEU campus/urban logistics AMR dataset with RGB, thermal, ToF, 2D laser scanners, radar, ultrasonic and 2D/3D labels. The source README states the dataset licence is **CC BY-SA 4.0** (documentation CC BY 4.0; demo scripts MIT). The converted [Voxel51 Hugging Face test-set release](https://huggingface.co/datasets/Voxel51/SEW-Multimodal-AMR) is about 3.97 GB and also states CC BY-SA 4.0. The source repository currently says the dataset is temporarily unavailable while an updated version is uploaded.

Known sensor brands in the documentation include SICK, ESPROS, Baumer, FLIR, Texas Instruments and an Intel PC; no China-origin supplier is identified in the reviewed sensor list, but the four ultrasonic sensor models and complete supplier/manufacturing origins remain unverified. It is a labeled multimodal object-detection/safety dataset, not a continuous NOMAD navigation-trajectory dataset.

**Decision: ON HOLD — SHAREALIKE / AVAILABILITY / ORIGIN REVIEW.** CC BY-SA 4.0 may impose obligations incompatible with proprietary product/data distribution; obtain a legal compatibility review and exact rights-holder terms before considering commercial ML use. Do not download the 3.97 GB conversion or request/obtain the source data without a separate explicit approval.

No raw dataset, image, video, ROS bag or archive was downloaded during this audit. No sample was extracted, labelled or trained on. No paid access, account or compute was used.

## 12. Priority simulation baseline — MVSim-LIO v2.1

Official page: https://w3.ual.es/~jlblanco/datasets/mvsim-lio-benchmark/

The publisher describes 15 simulated worlds and 30 trajectories (20.1 km / 148 minutes) across five virtual carriers, including a ground robot. Data includes ray-traced LiDAR with per-point timestamps and semantic labels, 200 Hz IMU, wheel odometry, and exact-by-construction trajectory/map ground truth. Worlds include campus, streets, tunnel, forest, orchard, greenhouse, warehouse, office, stairs, ramps and apartment settings.

Generated data is explicitly CC BY 4.0; the publisher explicitly permits commercial use and model training with attribution. Generator/code/worlds/trajectories/sensor definitions are BSD 3-Clause. Pin Hugging Face release v2.1. A recommended all-sequence subset is 26 GB; the full corpus is 272 GB rawlogs plus 101 GB plain text.

**Decision: CANDIDATE — PRIORITY SIMULATION BASELINE.** This is the strongest rights-indicated source found for NOMAD simulated LiDAR/IMU/odometry, uncertainty, localization and sim-to-real evaluation. It is simulation only and must not be counted as real-world image/video or physical-product validation. No raw data has been downloaded and no compute has been run.

## 13. Other UAL datasets — exclusions and task-limited candidates

- **GREENBOT Greenhouse Dataset — EXCLUDED:** the official UAL index states CC BY-NC-SA 3.0. NonCommercial conflicts with PUI89's commercial-use-only rule. Do not use for training, evaluation or product work.
- **Málaga Urban Dataset — ON HOLD / task-limited:** publisher states CC BY 4.0 and describes real urban-traffic stereo, five LiDARs, GPS and IMU (36.8 km). It is instrumented road-vehicle data, not a NOMAD mobile-base dataset. Consider only as an external road-scene/SLAM robustness reference after exact-file, privacy, third-party rights and sensor-origin review.
- **Málaga 2009 Dataset — ON HOLD / task-limited:** publisher index states CC BY 4.0 and six outdoor sequences with RTK ground truth, lasers, cameras and IMU. Platform/sensor origins, exact asset rights and privacy remain unverified; it is not a direct NOMAD base-navigation dataset.

## 14. SEW Multimodal AMR — correction to 2026 release status

The current official repository documents Version 1.3 (2026): 15,921 synchronized key frames, approximately 10k train / 2.7k validation / 3.2k test, with RGB, thermal, NIR, depth/ToF, radar, laser and ultrasonic modalities. Current publisher downloads are available: 20 GB preview (39 GB unpacked), 78 GB main archive (162 GB unpacked), and 97 GB additional preceding-frame archive (194 GB unpacked). This corrects the older note that the dataset was temporarily unavailable and the stale 3.97 GB converted-test-set size.

The dataset itself is CC BY-SA 4.0; documentation is CC BY 4.0; demo code is MIT. Sensor suppliers identified in the current documentation include SICK, ESPROS, Baumer, FLIR and Texas Instruments, with an Intel UP Xtreme PC. Exact models/origins for the four ultrasonic sensors and manufacturing origins of all physical units remain incomplete. CC BY-SA is not automatically excluded, but legal compatibility must be reviewed for commercial ML training, model outputs, dataset derivatives and proprietary product distribution. Public-footage privacy and staged-scene limitations also require review.

**Decision: ON HOLD — SHAREALIKE / ORIGIN / PRIVACY REVIEW.** No download authorized. Even the preview archive is 20 GB / 39 GB unpacked; no data has been downloaded.

## 15. Current dataset decision summary

| Source | Status | Reason |
|---|---|---|
| MVSim-LIO v2.1 | **CANDIDATE — PRIORITY SIMULATION** | Explicit CC BY 4.0 commercial ML permission; simulation only |
| Husky UAL | **ON HOLD** | Taobotics China-origin IMU channel present; filtered path not approved |
| SEW Multimodal AMR 2026 v1.3 | **ON HOLD** | CC BY-SA legal compatibility, sensor origin and privacy review |
| GREENBOT | **EXCLUDED** | CC BY-NC-SA 3.0 |
| Málaga Urban / Málaga 2009 | **ON HOLD — TASK LIMITED** | Road-vehicle data, not direct NOMAD base data; privacy/origin review pending |

No raw dataset, image, video, ROS bag, archive or model was downloaded during this audit. No sample was extracted, labelled or trained on. No paid access, account or compute was used.
