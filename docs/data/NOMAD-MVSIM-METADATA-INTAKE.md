# NOMAD MVSim metadata-only intake verifier

This utility moves the proposed five-sequence NOMAD pilot from a hand-maintained
placeholder list to a reproducible, checksum-backed file manifest.

## Scope

- Dataset: `MOLAorg/MVSim-SLAM-Bench`
- Pinned release: `v2.1`
- Carrier filter: UGV sequences only
- Variant: `os1_32-real-rolling`
- Five sequences: campus/long_tour, forest/crossing, office/spins,
  rough_terrain/hill_loop, warehouse/aisles
- Expected metadata rows: 35 (six per-sequence variant files plus one shared
  200 Hz ground-truth file for each sequence).

## Run

Python 3.10+; standard library only:

```bash
python scripts/data/verify_mvsim_manifest.py
```

Optional arguments:

```bash
python scripts/data/verify_mvsim_manifest.py --revision v2.1 --output build/mvsim-file-manifest.csv
```

The script fetches only the small upstream `MANIFEST.tsv` into memory, verifies
that all expected paths exist and that each row has a non-negative byte count
and a 64-character SHA-256, then writes the exact file-level CSV and total size.
It does not download any dataset payload.

## Stop conditions

The script stops if the upstream manifest schema differs, a requested path is
missing, a duplicate path is present, or a byte count/checksum is malformed.
Do not manually invent or fill missing sizes/checksums.

## Approval gate

A successful run produces **metadata verification only**. It does not authorize
rawlog or ground-truth downloads. Before data acquisition, review the generated
CSV, total bytes, decimal GB and GiB, attribution, exact revision, privacy and
provenance implications, then obtain explicit approval for this exact selection.

## Research limitations

This is synthetic simulation data, not real-world image/video evidence or
physical NOMAD validation. The publisher notes static scenes, no LiDAR intensity,
no glass/reflection model, and simplified IMU assumptions. Wheel odometry is
derived from ground truth; do not treat it as independent sensor ground truth.
