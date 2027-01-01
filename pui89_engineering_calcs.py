"""Preliminary mobility and stability calculators for a four-wheel smart-suitcase assistant.

All outputs are screening calculations only. They are not component selection,
safety limits, a validated dynamic model or authorization for powered testing.
"""
import math

G = 9.80665


def _positive(name, value, allow_zero=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite number")
    value = float(value)
    if not math.isfinite(value) or value < 0 or (value == 0 and not allow_zero):
        raise ValueError(f"{name} invalid")
    return value


def _slope(slope_deg):
    if isinstance(slope_deg, bool) or not isinstance(slope_deg, (int, float)):
        raise ValueError("slope_deg must be finite and between -90 and 90 degrees")
    slope_deg = float(slope_deg)
    if not math.isfinite(slope_deg) or not -90.0 < slope_deg < 90.0:
        raise ValueError("slope_deg must be finite and between -90 and 90 degrees")
    return slope_deg


def _driven_wheel_count(value):
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError("driven_wheels must be a positive integer")
    return value


def traction_force_n(total_mass_kg, slope_deg=0.0, rolling_resistance=0.04):
    """Signed steady traction force for grade plus rolling resistance."""
    mass = _positive("total_mass_kg", total_mass_kg)
    rr = _positive("rolling_resistance", rolling_resistance, allow_zero=True)
    angle = math.radians(_slope(slope_deg))
    return mass * G * (math.sin(angle) + rr * math.cos(angle))


def wheel_torque_nm(
    total_mass_kg,
    wheel_radius_m,
    driven_wheels,
    slope_deg=0.0,
    rolling_resistance=0.04,
    efficiency=0.8,
):
    """Ideal equal-share torque per driven wheel; excludes acceleration and losses beyond efficiency."""
    radius = _positive("wheel_radius_m", wheel_radius_m)
    count = _driven_wheel_count(driven_wheels)
    eta = _positive("efficiency", efficiency)
    if eta > 1.0:
        raise ValueError("efficiency must be <= 1")
    return traction_force_n(total_mass_kg, slope_deg, rolling_resistance) * radius / (count * eta)


def wheel_speed_rpm(vehicle_speed_m_s, wheel_radius_m):
    """No-slip wheel rotational speed for a given linear speed."""
    speed = _positive("vehicle_speed_m_s", vehicle_speed_m_s, allow_zero=True)
    radius = _positive("wheel_radius_m", wheel_radius_m)
    return speed / (2.0 * math.pi * radius) * 60.0


def traction_power_w(total_mass_kg, vehicle_speed_m_s, slope_deg=0.0, rolling_resistance=0.04):
    """Steady traction power at the wheel-ground interface; negative indicates downhill assistance."""
    speed = _positive("vehicle_speed_m_s", vehicle_speed_m_s, allow_zero=True)
    return traction_force_n(total_mass_kg, slope_deg, rolling_resistance) * speed


def static_tipping_factor(base_half_width_m, cg_height_m, lateral_accel_m_s2):
    """Rigid-body static lateral tipping factor; not a dynamic stability certification."""
    half_width = _positive("base_half_width_m", base_half_width_m)
    cg_height = _positive("cg_height_m", cg_height_m)
    acceleration = _positive("lateral_accel_m_s2", lateral_accel_m_s2, allow_zero=True)
    if acceleration == 0:
        return math.inf
    return G * half_width / (acceleration * cg_height)


def braking_distance_m(speed_m_s, deceleration_m_s2):
    """Ideal constant-deceleration distance; excludes sensing and human/system reaction time."""
    speed = _positive("speed_m_s", speed_m_s, allow_zero=True)
    deceleration = _positive("deceleration_m_s2", deceleration_m_s2)
    return speed * speed / (2.0 * deceleration)
