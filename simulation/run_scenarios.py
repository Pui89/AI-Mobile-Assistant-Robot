"""Run the NOMAD side-by-side synthetic scenario catalogue and emit JSON.

Software-only policy checks. This is not a physics simulator, robot firmware,
perception stack, or evidence of physical safety.

From repository root:
    python simulation/run_scenarios.py
    python simulation/run_scenarios.py --output reports/nomad_side_by_side_scenarios.json
"""
from __future__ import annotations

import argparse
from dataclasses import asdict
import json
from pathlib import Path
import sys

from nomad_side_by_side_sim import SideBySideSimulator, State, scenario_catalog


EXPECTED = {
    "SB-01": (State.SIDE_BY_SIDE_MOVING, "SIDE_BY_SIDE_TARGET_VALID"),
    "SB-02": (State.SIDE_BY_SIDE_MOVING, "SIDE_BY_SIDE_TARGET_VALID"),
    "SB-03": (State.SAFE_STOP, "NO_SAFE_CORRIDOR"),
    "SB-04": (State.YIELDING, "PEDESTRIAN_OR_OBSTACLE_INTRUSION"),
    "SB-05": (State.SAFE_STOP, "SELECTED_SIDE_BLOCKED"),
    "SB-06": (State.SAFE_STOP, "OWNER_SESSION_LOST"),
    "SB-07": (State.SAFE_STOP, "OWNER_TRACK_UNCERTAIN"),
    "SB-08": (State.SAFE_STOP, "SENSOR_UNAVAILABLE"),
    "SB-09": (State.SAFE_STOP, "LOCALIZATION_UNCERTAIN"),
    "SB-10": (State.FAULT_LATCHED, "ACTUATOR_MISMATCH"),
    "SB-11": (State.FAULT_LATCHED, "E_STOP"),
    "SB-12": (State.FAULT_LATCHED, "WATCHDOG_FAILURE"),
    "SB-13": (State.SAFE_STOP, "ENERGY_RESERVE_LOW"),
    "SB-14": (State.READY_MANUAL, "MANUAL_MODE_SELECTED"),
    "SB-15": (State.SAFE_STOP, "CROWD_OUTSIDE_ENVELOPE"),
    "SB-16": (State.SAFE_STOP, "ACCESSIBILITY_CONFLICT"),
}


def build_report() -> dict:
    catalogue = scenario_catalog()
    results = []
    for scenario_id, frame in catalogue.items():
        expected_state, expected_reason = EXPECTED[scenario_id]
        # Each scenario gets a fresh instance: latched faults must not leak
        # from one independent test case into another.
        actual = SideBySideSimulator().step(frame)
        passed = actual.state == expected_state and actual.reason == expected_reason
        results.append({
            "scenario_id": scenario_id,
            "status": "PASS" if passed else "FAIL",
            "expected": {
                "state": expected_state.value,
                "reason": expected_reason,
            },
            "actual": {
                "state": actual.state.value,
                "reason": actual.reason,
                "linear_speed_mps": actual.linear_speed_mps,
                "angular_speed_rps": actual.angular_speed_rps,
                "drive_inhibit": actual.drive_inhibit,
            },
            "input": asdict(frame),
        })

    passed_count = sum(item["status"] == "PASS" for item in results)
    failed_count = len(results) - passed_count
    return {
        "report_schema": "pui89.nomad.side_by_side.scenario_report.v1",
        "maturity": "SOFTWARE_SCENARIO_RUN_ONLY",
        "scope": "synthetic deterministic policy logic; no physical robot or sensors",
        "limitations": [
            "Not a physics or dynamics simulation.",
            "Does not test perception, owner identification, localization, mapping, or route planning.",
            "Does not access hardware, motors, cameras, networks, or cloud services.",
            "Passing results do not establish physical safety or regulatory compliance.",
            "Fixture thresholds are illustrative and are not approved operating limits.",
        ],
        "summary": {
            "total": len(results),
            "passed": passed_count,
            "failed": failed_count,
            "overall": "PASS" if failed_count == 0 and len(results) == len(EXPECTED) else "FAIL",
        },
        "scenarios": results,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        help="write JSON to this path; omit to print the report to stdout",
    )
    args = parser.parse_args(argv)

    report = build_report()
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(rendered, encoding="utf-8")
        print(f"Report written: {output_path}")
        print(
            f"Overall: {report['summary']['overall']} "
            f"({report['summary']['passed']}/{report['summary']['total']} passed)"
        )
    else:
        sys.stdout.write(rendered)

    return 0 if report["summary"]["overall"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
