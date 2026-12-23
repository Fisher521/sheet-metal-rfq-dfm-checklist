#!/usr/bin/env python3
"""Open-source air-bending flat pattern & DFM orientation calculator.

Standard CAD air-bending convention:
- angle_deg: bend rotation angle from flat (included opening = 180 - angle_deg)
- leg_a_mm, leg_b_mm: outside legs measured to the virtual sharp intersection

Interactive browser version (no login):
https://steadfab.com/tools/sheet-metal-bend-calculator
"""

from __future__ import annotations

import argparse
import math
from dataclasses import dataclass

MATERIALS = {
    "ss304": {"label": "304 / 316 Stainless Steel", "k": 0.42, "min_r_factor": 1.5, "v_die_factor": 10.0},
    "carbon": {"label": "SPCC / Q235 Carbon Steel", "k": 0.38, "min_r_factor": 1.0, "v_die_factor": 8.0},
    "al5052": {"label": "5052 Aluminum", "k": 0.35, "min_r_factor": 1.0, "v_die_factor": 8.0},
}

MIN_STRAIGHT_LEG_MM = 0.01


@dataclass(frozen=True)
class BendResult:
    material: str
    k_factor: float
    included_angle_deg: float
    bend_allowance_mm: float
    outside_setback_mm: float
    bend_deduction_mm: float
    straight_leg_a_mm: float
    straight_leg_b_mm: float
    flat_blank_mm: float
    est_v_die_mm: float
    est_min_flange_mm: float
    est_min_hole_to_bend_mm: float
    est_min_radius_mm: float
    short_flange_warning: bool
    tight_radius_warning: bool


def calculate_bend(
    material: str,
    thickness_mm: float,
    inside_radius_mm: float,
    angle_deg: float,
    leg_a_mm: float,
    leg_b_mm: float,
    k_factor: float | None = None,
) -> BendResult:
    if material not in MATERIALS:
        raise ValueError(f"Unsupported material '{material}'. Choose from: {', '.join(MATERIALS)}")
    spec = MATERIALS[material]
    k = spec["k"] if k_factor is None else k_factor

    checks = [
        ("thickness_mm", thickness_mm, 0.5, 14.0),
        ("inside_radius_mm", inside_radius_mm, 0.5, 50.0),
        ("angle_deg", angle_deg, 15.0, 165.0),
        ("leg_a_mm", leg_a_mm, 5.0, 3000.0),
        ("leg_b_mm", leg_b_mm, 5.0, 3000.0),
        ("k_factor", k, 0.25, 0.50),
    ]
    for name, val, lo, hi in checks:
        if not math.isfinite(val) or val < lo or val > hi:
            raise ValueError(f"{name} must be finite and within [{lo}, {hi}] (got {val})")

    rad = math.radians(angle_deg)
    ba = rad * (inside_radius_mm + k * thickness_mm)
    ossb = math.tan(rad / 2.0) * (inside_radius_mm + thickness_mm)
    bd = 2.0 * ossb - ba
    straight_a = leg_a_mm - ossb
    straight_b = leg_b_mm - ossb
    flat_blank = leg_a_mm + leg_b_mm - bd

    if straight_a < MIN_STRAIGHT_LEG_MM or straight_b < MIN_STRAIGHT_LEG_MM or flat_blank < MIN_STRAIGHT_LEG_MM:
        raise ValueError(
            f"Invalid bend geometry: OSSB={ossb:.2f} mm leaves non-positive straight leg "
            f"(A={straight_a:.2f} mm, B={straight_b:.2f} mm, flat={flat_blank:.2f} mm)."
        )

    v_die = thickness_mm * spec["v_die_factor"]
    min_flange = max(thickness_mm * 4.0, v_die * 0.7)
    min_hole = 2.5 * thickness_mm + inside_radius_mm
    min_radius = thickness_mm * spec["min_r_factor"]

    return BendResult(
        material=spec["label"],
        k_factor=k,
        included_angle_deg=180.0 - angle_deg,
        bend_allowance_mm=ba,
        outside_setback_mm=ossb,
        bend_deduction_mm=bd,
        straight_leg_a_mm=straight_a,
        straight_leg_b_mm=straight_b,
        flat_blank_mm=flat_blank,
        est_v_die_mm=v_die,
        est_min_flange_mm=min_flange,
        est_min_hole_to_bend_mm=min_hole,
        est_min_radius_mm=min_radius,
        short_flange_warning=(leg_a_mm < min_flange or leg_b_mm < min_flange),
        tight_radius_warning=(inside_radius_mm < min_radius),
    )


def main() -> None:
    p = argparse.ArgumentParser(description="Sheet metal air-bending flat pattern & DFM orientation calculator")
    p.add_argument("--material", choices=sorted(MATERIALS), default="ss304")
    p.add_argument("-t", "--thickness", type=float, default=2.0, help="Sheet thickness t in mm (0.5-14)")
    p.add_argument("-r", "--radius", type=float, default=2.5, help="Inside bend radius R in mm (0.5-50)")
    p.add_argument("-a", "--angle", type=float, default=90.0, help="Bend rotation angle from flat in deg (15-165)")
    p.add_argument("--leg-a", type=float, default=60.0, help="Outside Leg A to virtual sharp in mm")
    p.add_argument("--leg-b", type=float, default=40.0, help="Outside Leg B to virtual sharp in mm")
    p.add_argument("-k", "--k-factor", type=float, default=None, help="Optional K-factor override (0.25-0.50)")
    args = p.parse_args()

    res = calculate_bend(args.material, args.thickness, args.radius, args.angle, args.leg_a, args.leg_b, args.k_factor)
    print(f"Material: {res.material} (K={res.k_factor:g}, Opening={res.included_angle_deg:g} deg)")
    print(f"Flat Blank Length: {res.flat_blank_mm:.2f} mm  (BA={res.bend_allowance_mm:.2f} mm, BD={res.bend_deduction_mm:.2f} mm, OSSB={res.outside_setback_mm:.2f} mm)")
    print(f"Straight Tangent Legs: A={res.straight_leg_a_mm:.2f} mm, B={res.straight_leg_b_mm:.2f} mm")
    print(f"Orientation DFM (tooling/drawing review required): V-Die~{res.est_v_die_mm:.1f} mm | Min Flange~{res.est_min_flange_mm:.1f} mm | Min Hole-to-Bend~{res.est_min_hole_to_bend_mm:.1f} mm")
    if res.tight_radius_warning:
        print(f"WARNING [Tight Radius]: R={args.radius:g} mm < orientation min {res.est_min_radius_mm:.2f} mm")
    if res.short_flange_warning:
        print(f"WARNING [Short Flange]: One leg < orientation min flange {res.est_min_flange_mm:.1f} mm")


if __name__ == "__main__":
    main()
