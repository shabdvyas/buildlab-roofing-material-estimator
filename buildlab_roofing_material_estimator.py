"""Roofing material estimator. Stdlib only."""
import math
from dataclasses import dataclass

@dataclass
class Roof:
    footprint_m2: float
    sloped_area_m2: float
    slope_factor: float
    rafter_m: float
    sheets: int
    bundles: int
    gutter_m: float
    cost: float

def slope_factor(pitch_deg):
    if not 0 <= pitch_deg < 80:
        raise ValueError("pitch must be 0-80 degrees")
    return 1.0 / math.cos(math.radians(pitch_deg))

def pitch_from_rise_run(rise, run):
    if run <= 0 or rise < 0:
        raise ValueError("run positive, rise non-negative")
    return math.degrees(math.atan2(rise, run))

def estimate(length, width, pitch_deg, overhang=0.45, wastage=0.10,
             sheet_cover_m2=2.6, bundle_cover_m2=3.0,
             sheet_price=1450, bundle_price=2600):
    """Gable roof: ridge along length, slopes on both width sides."""
    if min(length, width) <= 0:
        raise ValueError("dimensions must be positive")
    sf = slope_factor(pitch_deg)
    footprint = length * width
    # Overhang extends footprint on all sides before sloping.
    eff_length = length + 2 * overhang
    eff_width = width + 2 * overhang
    sloped = eff_length * eff_width * sf
    rafter = (width / 2 + overhang) * sf
    usable = sloped * (1 + wastage)
    sheets = math.ceil(usable / sheet_cover_m2)
    bundles = math.ceil(usable / bundle_cover_m2)
    gutter = 2 * eff_length
    cost = sheets * sheet_price
    return Roof(footprint, sloped, sf, rafter, sheets, bundles, gutter, cost)

def ridge_height(width, pitch_deg):
    return (width / 2) * math.tan(math.radians(pitch_deg))

def main():
    print("=== BuildLab Roofing Material Estimator ===")
    houses = [("Small house 10x8 m", 10, 8, 25),
              ("Villa 14x11 m", 14, 11, 35),
              ("Shed 6x4 m", 6, 4, 15),
              ("Farmhouse 12x9 m", 12, 9, 30)]
    for label, l, w, pitch in houses:
        r = estimate(l, w, pitch)
        print(f"\n{label}, pitch {pitch} deg")
        print(f"  Footprint {r.footprint_m2:.1f} m2 -> sloped roof "
              f"{r.sloped_area_m2:.1f} m2 (factor {r.slope_factor:.3f})")
        print(f"  Ridge height {ridge_height(w, pitch):.2f} m, "
              f"rafter length {r.rafter_m:.2f} m")
        print(f"  Metal sheets: {r.sheets}  |  Shingle bundles: {r.bundles}")
        print(f"  Gutter needed: {r.gutter_m:.1f} m")
        print(f"  Sheet cost (indicative): Rs {r.cost:,.0f}")
    print(f"\nPitch check: rise 1.8 m over run 4 m = "
          f"{pitch_from_rise_run(1.8, 4):.1f} degrees")

if __name__ == "__main__":
    main()
