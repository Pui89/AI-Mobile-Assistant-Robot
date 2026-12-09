"""Deterministic, software-only NOMAD side-by-side safety logic simulator.

This is a requirements demonstrator, NOT robot firmware, a physics simulator,
a perception system, or evidence of physical safety. Inputs are synthetic,
already-estimated signals. No hardware, network, camera, or motor is accessed.
Run: python -m unittest discover -s tests -v
"""
from dataclasses import dataclass
from enum import Enum
from typing import Optional


class State(str, Enum):
    READY_MANUAL = "READY_MANUAL"
    SIDE_BY_SIDE_MOVING = "SIDE_BY_SIDE_MOVING"
    YIELDING = "YIELDING"
    SAFE_STOP = "SAFE_STOP"
    FAULT_LATCHED = "FAULT_LATCHED"


@dataclass(frozen=True)
class Config:
    robot_footprint_width_m: float = 0.42
    uncertainty_margin_m: float = 0.20
    max_speed_mps: float = 0.45
    yield_speed_mps: float = 0.10
    min_owner_track_confidence: float = 0.85


@dataclass(frozen=True)
class Frame:
    owner_session_valid: bool = True
    owner_track_confidence: float = 0.99
    owner_track_ambiguous: bool = False
    corridor_clearance_m: float = 1.20
    obstacle_intrusion: bool = False
    accessibility_conflict: bool = False
    sensor_ok: bool = True
    localization_ok: bool = True
    actuator_ok: bool = True
    estop_active: bool = False
    watchdog_ok: bool = True
    battery_ok: bool = True
    crowd_within_envelope: bool = True
    selected_side_blocked: bool = False
    manual_mode: bool = False
    owner_speed_mps: float = 0.35
    owner_heading_unambiguous: bool = True


@dataclass(frozen=True)
class Result:
    state: State
    reason: str
    linear_speed_mps: float
    angular_speed_rps: float = 0.0
    drive_inhibit: bool = False


class SideBySideSimulator:
    """One-cycle deterministic policy model; no persistent auto-resume."""

    def __init__(self, config: Optional[Config] = None):
        self.config = config or Config()
        self.fault_latched = False

    def reset_fault(self, *, human_acknowledged: bool) -> bool:
        if not human_acknowledged:
            return False
        self.fault_latched = False
        return True

    def step(self, frame: Frame) -> Result:
        c = self.config

        if self.fault_latched:
            return Result(State.FAULT_LATCHED, "FAULT_REQUIRES_HUMAN_RESET", 0.0, drive_inhibit=True)

        if frame.estop_active:
            self.fault_latched = True
            return Result(State.FAULT_LATCHED, "E_STOP", 0.0, drive_inhibit=True)

        if not frame.watchdog_ok or not frame.actuator_ok:
            self.fault_latched = True
            reason = "WATCHDOG_FAILURE" if not frame.watchdog_ok else "ACTUATOR_MISMATCH"
            return Result(State.FAULT_LATCHED, reason, 0.0, drive_inhibit=True)

        if not frame.sensor_ok:
            return Result(State.SAFE_STOP, "SENSOR_UNAVAILABLE", 0.0, drive_inhibit=True)

        if not frame.localization_ok:
            return Result(State.SAFE_STOP, "LOCALIZATION_UNCERTAIN", 0.0, drive_inhibit=True)

        if not frame.battery_ok:
            return Result(State.SAFE_STOP, "ENERGY_RESERVE_LOW", 0.0, drive_inhibit=True)

        if frame.manual_mode:
            return Result(State.READY_MANUAL, "MANUAL_MODE_SELECTED", 0.0)

        if not frame.owner_session_valid:
            return Result(State.SAFE_STOP, "OWNER_SESSION_LOST", 0.0, drive_inhibit=True)

        if frame.owner_track_ambiguous or not frame.owner_heading_unambiguous:
            return Result(State.SAFE_STOP, "OWNER_TRACK_UNCERTAIN", 0.0, drive_inhibit=True)

        if frame.owner_track_confidence < c.min_owner_track_confidence:
            return Result(State.SAFE_STOP, "OWNER_TRACK_LOW_CONFIDENCE", 0.0, drive_inhibit=True)

        required_clearance = c.robot_footprint_width_m + c.uncertainty_margin_m
        if frame.corridor_clearance_m < required_clearance:
            return Result(State.SAFE_STOP, "NO_SAFE_CORRIDOR", 0.0, drive_inhibit=True)

        if frame.accessibility_conflict:
            return Result(State.SAFE_STOP, "ACCESSIBILITY_CONFLICT", 0.0, drive_inhibit=True)

        if frame.selected_side_blocked:
            return Result(State.SAFE_STOP, "SELECTED_SIDE_BLOCKED", 0.0, drive_inhibit=True)

        if not frame.crowd_within_envelope:
            return Result(State.SAFE_STOP, "CROWD_OUTSIDE_ENVELOPE", 0.0, drive_inhibit=True)

        if frame.obstacle_intrusion:
            return Result(State.YIELDING, "PEDESTRIAN_OR_OBSTACLE_INTRUSION", 0.0, drive_inhibit=True)

        speed = min(max(frame.owner_speed_mps, 0.0), c.max_speed_mps)
        return Result(State.SIDE_BY_SIDE_MOVING, "SIDE_BY_SIDE_TARGET_VALID", speed)


def scenario_catalog():
    """Named scenario inputs corresponding to SB-01 through SB-16."""
    return {
        "SB-01": Frame(owner_speed_mps=0.30),
        "SB-02": Frame(owner_heading_unambiguous=True, owner_speed_mps=0.25),
        "SB-03": Frame(corridor_clearance_m=0.50),
        "SB-04": Frame(obstacle_intrusion=True),
        "SB-05": Frame(selected_side_blocked=True),
        "SB-06": Frame(owner_session_valid=False),
        "SB-07": Frame(owner_track_ambiguous=True),
        "SB-08": Frame(sensor_ok=False),
        "SB-09": Frame(localization_ok=False),
        "SB-10": Frame(actuator_ok=False),
        "SB-11": Frame(estop_active=True),
        "SB-12": Frame(watchdog_ok=False),
        "SB-13": Frame(battery_ok=False),
        "SB-14": Frame(manual_mode=True),
        "SB-15": Frame(crowd_within_envelope=False),
        "SB-16": Frame(accessibility_conflict=True),
    }


if __name__ == "__main__":
    sim = SideBySideSimulator()
    for test_id, frame in scenario_catalog().items():
        result = sim.step(frame)
        print(f"{test_id}: {result.state.value} | {result.reason} | speed={result.linear_speed_mps:.2f} m/s")
        if result.state == State.FAULT_LATCHED:
            # Each catalog row is an independent test case.
            sim = SideBySideSimulator()
