"""Mobile assistant/smart-suitcase preliminary mobility and stability calculators."""
import math
G=9.80665
def _p(n,x,z=False):
    if not isinstance(x,(int,float)) or not math.isfinite(x) or x<0 or (x==0 and not z): raise ValueError(f"{n} invalid")
    return float(x)
def traction_force_n(total_mass_kg, slope_deg=0.0, rolling_resistance=0.04):
    m=_p("total_mass_kg",total_mass_kg); mu=_p("rolling_resistance",rolling_resistance,True)
    if not isinstance(slope_deg,(int,float)) or not -90<slope_deg<90: raise ValueError("invalid slope")
    a=math.radians(slope_deg); return m*G*(math.sin(a)+mu*math.cos(a))
def wheel_torque_nm(total_mass_kg,wheel_radius_m,driven_wheels,slope_deg=0.0,rolling_resistance=0.04,efficiency=0.8):
    r=_p("wheel_radius_m",wheel_radius_m); n=_p("driven_wheels",driven_wheels); eta=_p("efficiency",efficiency)
    if eta>1: raise ValueError("efficiency must be <= 1")
    return traction_force_n(total_mass_kg,slope_deg,rolling_resistance)*r/(n*eta)
def static_tipping_factor(base_half_width_m,cg_height_m,lateral_accel_m_s2):
    b=_p("base_half_width_m",base_half_width_m); h=_p("cg_height_m",cg_height_m); a=_p("lateral_accel_m_s2",lateral_accel_m_s2,True)
    if a==0: return math.inf
    return G*b/(a*h)
def braking_distance_m(speed_m_s,deceleration_m_s2):
    v=_p("speed_m_s",speed_m_s,True); a=_p("deceleration_m_s2",deceleration_m_s2)
    return v*v/(2*a)
