# NOMAD MVSim v2.1 — execution and acceptance gate

## Completed automation design
The metadata-only verifier at `scripts/data/verify_mvsim_manifest.py` is the
single source of truth for generating the file-level intake CSV from the
publisher's pinned `MANIFEST.tsv`.

## Immediate execution sequence
1. Run the verifier in an approved network-enabled Python environment.
2. Review all 35 exact paths and verify their sizes/checksums against the
   upstream manifest.
3. Review the resulting total size and the publisher's CC BY 4.0 attribution.
4. Confirm the selected sequences are all UGV and the selected variant is
   `os1_32-real-rolling`.
5. Submit the exact manifest and total size for a separate download approval.
6. After approval only: retrieve exactly those files, verify SHA-256, and retain
   a provenance log. Do not fetch the full dataset.

## Technical evaluation after approved intake
- Baseline A: LiDAR-inertial odometry without wheel odometry.
- Baseline B: LiDAR-only odometry.
- Keep wheel odometry excluded from the primary comparisons because the
  publisher derives it from ground truth; use only in a clearly labelled
  auxiliary experiment.
- Split by complete sequence/world; never randomly split adjacent frames.
- Metrics: translational and rotational ATE/RPE, tracking failure rate,
  relocalization success, runtime and memory, and performance by scene.
- Report uncertainty and failure cases; do not convert simulator performance
  into claims about a physical NOMAD prototype.

## Current status
- Repository identity and v2.1 metadata instructions: DOCUMENTED.
- Five UGV sequence identities and variant: DOCUMENTED.
- Exact file sizes and SHA-256: pending execution of the verifier.
- Data download: NOT AUTHORIZED / NOT DONE.
- Extraction, annotation, training, benchmark execution: NOT DONE.
- Physical NOMAD validation: NOT DONE.
