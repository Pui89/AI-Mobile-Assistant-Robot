# MVSim-SLAM-Bench v2.1 — File-Level Intake Plan

**Status: METADATA PLAN ONLY — NOT APPROVED FOR DOWNLOAD OR TRAINING**

## Identity and pinned source
- Current dataset repository: https://huggingface.co/datasets/MOLAorg/MVSim-SLAM-Bench
- Historical name: MVSim-LIO (the publisher says old links redirect to the current repository).
- Revision: `v2.1` (pin this exact revision; do not use the moving default branch).
- Publisher dataset licence: CC BY 4.0. The publisher explicitly permits commercial use and model training with attribution. Dataset licence does not automatically license unrelated tools or dependencies.
- Generator, worlds, trajectories, ground-truth tools and evaluation code: separate BSD 3-Clause source repository, https://github.com/MOLAorg/mvsim_lio_benchmark.
- Publisher says to read `MANIFEST.tsv` first. It contains each file's `path`, `bytes`, and `sha256`; `SHA256SUMS` is the download integrity check.

## Important correction
The repository now identifies itself as **MVSim-SLAM-Bench**. The publisher describes 15 worlds, 30 trajectories, 270 sequences/variants and approximately 272 GB of rawlog data. The earlier 26 GB estimate is not used as a verified size for the proposed NOMAD subset. Exact bytes and checksums must be copied from the pinned v2.1 `MANIFEST.tsv`; this PR deliberately does not invent them.

## Proposed NOMAD-relevant subset — still unapproved
Proposed first-pass UGV-only sequences:
1. `campus/long_tour` — general campus navigation
2. `forest/crossing` — outdoor uneven terrain
3. `office/spins` — high-yaw / rotational stress
4. `rough_terrain/hill_loop` — slope and rough-terrain simulation
5. `warehouse/aisles` — indoor aisle navigation

Proposed sensor variant: `os1_32-real-rolling` only. It is the publisher's realistic LiDAR error model with rolling-shutter timing; this is a simulation variant, not a physical OS1 sensor capture. Do not include dog, legged, handheld or car carriers in the NOMAD base-navigation subset. Do not treat simulated wheel odometry as physically meaningful for non-wheeled carriers.

For each proposed sequence, the companion files are:
- `<variant>.rawlog`
- `<variant>.gt.tum`
- `<variant>.lidar1.gt.tum`
- `<variant>.counts.json`
- `<variant>.gen.log`
- `<variant>.errors.json` (for `real` variants)
- `gt_200hz.tum` (shared within each sequence directory)

The accompanying CSV is a **file-level request manifest**. Its byte counts and SHA-256 fields intentionally remain blank until checked against upstream `MANIFEST.tsv`. A blank is not zero and is not permission to retrieve the file.

## Mandatory pre-intake gate
Before any file download:
1. Read only the metadata manifest at the pinned revision `v2.1`.
2. Match every proposed path exactly; record byte count and SHA-256 verbatim.
3. Check all paths exist at the pinned revision and are covered by the publisher's CC BY 4.0 statement.
4. Calculate total proposed bytes from the verified rows; report decimal GB and GiB separately.
5. Check attribution text and paper citation; preserve upstream `SHA256SUMS`.
6. Review software/toolchain dependencies separately under PUI89's commercial-use and non-China-origin policies.
7. Present the exact file list, total size, purpose and risk notes for explicit user approval.
8. Only after approval may data files be downloaded. Verify each file against the upstream SHA-256 before extraction or inspection.

## Processing and evaluation safeguards
- Treat this as synthetic/simulated data only; never count it as real-world image/video evidence or physical prototype validation.
- Keep train/validation/test splits grouped by trajectory/world to prevent near-duplicate leakage. Freeze split manifests before training.
- Retain sequence, variant, source revision, checksum, transform history and label provenance for every derived artifact.
- Use wheel odometry only for UGV sequences where the publisher says it is meaningful; independently test whether it is derived from ground truth and avoid treating it as independent sensor truth.
- Record simulation-to-real limitations: static scenes, simulator geometry/material limitations, no intensity, and no claim of transfer to a physical NOMAD prototype.
- No training, annotation, extraction, compute run, purchase or deployment is authorized by this documentation.

## Evidence status
- Source/release identity: DOCUMENTED from publisher metadata.
- Dataset licence: publisher-stated CC BY 4.0; attribution required.
- Exact file bytes/checksums: NOT YET VERIFIED in PUI89's intake register.
- Downloaded/inspected/labelled: NO.
- Model training/evaluation: NOT RUN.
- NOMAD physical validation: NOT PERFORMED.

## Sources
- Dataset card and file-manifest instructions: https://huggingface.co/datasets/MOLAorg/MVSim-SLAM-Bench
- Publisher dataset index: https://w3.ual.es/~jlblanco/datasets/
- Paper: https://arxiv.org/abs/2611.35334
- Separate BSD-3-Clause tooling: https://github.com/MOLAorg/mvsim_lio_benchmark
