#!/usr/bin/env python3
"""Verify selected MVSim-SLAM-Bench v2.1 file metadata; never download dataset payloads.

Only MANIFEST.tsv is fetched into memory. No rawlog, point cloud, ground-truth,
image, video, archive, model, or training data is downloaded.
"""
from __future__ import annotations

import argparse
import csv
import io
import re
import sys
import urllib.request
from pathlib import Path

REPOSITORY = "MOLAorg/MVSim-SLAM-Bench"
DEFAULT_REVISION = "v2.1"
VARIANT = "os1_32-real-rolling"
SEQUENCES = (
    "campus/long_tour",
    "forest/crossing",
    "office/spins",
    "rough_terrain/hill_loop",
    "warehouse/aisles",
)
SEQUENCE_FILES = (
    "{base}.rawlog",
    "{base}.gt.tum",
    "{base}.lidar1.gt.tum",
    "{base}.counts.json",
    "{base}.gen.log",
    "{base}.errors.json",
    "{sequence}/gt_200hz.tum",
)


def parse_manifest(payload: bytes) -> dict[str, tuple[int, str]]:
    text = payload.decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(text), delimiter="\t")
    if not reader.fieldnames:
        raise ValueError("MANIFEST.tsv has no header")
    fields = {name.strip().lower(): name for name in reader.fieldnames}
    required = {"path", "bytes", "sha256"}
    if not required.issubset(fields):
        raise ValueError(
            "Unexpected MANIFEST.tsv schema. Expected columns path, bytes, sha256; "
            f"received {reader.fieldnames!r}"
        )
    found: dict[str, tuple[int, str]] = {}
    for row in reader:
        path = (row.get(fields["path"]) or "").strip()
        if not path:
            continue
        try:
            size = int((row.get(fields["bytes"]) or "").strip())
        except ValueError as exc:
            raise ValueError(f"Invalid byte count for {path!r}") from exc
        digest = (row.get(fields["sha256"]) or "").strip().lower()
        if size < 0 or not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise ValueError(f"Invalid size or SHA-256 for {path!r}")
        if path in found:
            raise ValueError(f"Duplicate path in upstream manifest: {path}")
        found[path] = (size, digest)
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default=DEFAULT_REVISION)
    parser.add_argument(
        "--output",
        default="MVSIM-V2.1-VERIFIED-FILE-MANIFEST.csv",
        help="Output CSV path (metadata only)",
    )
    args = parser.parse_args()

    url = (
        f"https://huggingface.co/datasets/{REPOSITORY}/resolve/"
        f"{args.revision}/MANIFEST.tsv"
    )
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "PUI89-Metadata-Intake-Verifier/1.0"},
    )
    print(f"Fetching metadata only: {url}", file=sys.stderr)
    with urllib.request.urlopen(request, timeout=60) as response:
        payload = response.read()

    upstream = parse_manifest(payload)
    expected: list[tuple[str, str, str]] = []
    for sequence in SEQUENCES:
        base = f"{sequence}/{VARIANT}"
        for pattern in SEQUENCE_FILES:
            path = pattern.format(base=base, sequence=sequence)
            role_by_pattern = {
                "{base}.rawlog": "MRPT sensor record: LiDAR, IMU, odometry",
                "{base}.gt.tum": "base_link ground truth at LiDAR sweep times",
                "{base}.lidar1.gt.tum": "LiDAR-frame ground truth at sweep times",
                "{base}.counts.json": "sequence sample and message counts",
                "{base}.gen.log": "dataset generation command and log",
                "{base}.errors.json": "realistic LiDAR error-model parameters",
                "{sequence}/gt_200hz.tum": "shared 200 Hz base_link ground truth",
            }
            expected.append((sequence, path, role_by_pattern[pattern]))

    missing = [path for _, path, _ in expected if path not in upstream]
    if missing:
        raise SystemExit(
            "STOP: selected paths are absent from the pinned upstream manifest:\n"
            + "\n".join(missing)
        )

    rows = []
    total_bytes = 0
    for sequence, path, role in expected:
        size, digest = upstream[path]
        total_bytes += size
        rows.append({
            "repository": REPOSITORY,
            "revision": args.revision,
            "sequence": sequence,
            "variant": VARIANT,
            "path": path,
            "bytes": size,
            "sha256": digest,
            "role": role,
            "licence": "CC BY 4.0 — attribution required",
            "decision": "METADATA VERIFIED — DOWNLOAD NOT APPROVED",
        })

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Verified metadata rows: {len(rows)}")
    print(f"Total bytes: {total_bytes}")
    print(f"Total decimal GB: {total_bytes / 1_000_000_000:.6f}")
    print(f"Total GiB: {total_bytes / (1024 ** 3):.6f}")
    print(f"Output: {output}")
    print("No dataset payloads downloaded. No extraction, labeling, or training performed.")
    print("Next gate: human approval of this exact file list, total size, and intended use.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
