#!/usr/bin/env python3
"""2026 EU CBAM 50-tonne net-mass threshold & flat-pack vs. welded CBM estimator.

Orientation-only planning script for European OEM buyers importing 1-50 pc
steel or aluminum sheet metal enclosures/parts from outside the EU.
Verify final customs HS/CN codes and freight dimensions with your broker/carrier.

Interactive browser version (no login):
https://steadfab.com/tools/enclosure-freight-cbam-calculator
"""

from __future__ import annotations

import argparse

DENSITY_KG_M3 = {
    "carbon_steel": 7850.0,
    "stainless_304": 7930.0,
    "aluminum_5052": 2680.0,
}

CBAM_ANNUAL_EXEMPTION_KG = 50_000.0


def estimate_enclosure_shipment(
    length_mm: float,
    width_mm: float,
    height_mm: float,
    thickness_mm: float,
    qty: int,
    material: str = "carbon_steel",
    pack_ratio: float = 0.25,
) -> dict[str, float]:
    if material not in DENSITY_KG_M3:
        raise ValueError(f"Unsupported material '{material}'. Choose from: {', '.join(DENSITY_KG_M3)}")
    if min(length_mm, width_mm, height_mm, thickness_mm) <= 0 or qty <= 0:
        raise ValueError("All dimensions, thickness, and quantity must be positive.")

    # Approximate 6-sided enclosure surface area (m^2)
    l_m, w_m, h_m, t_m = length_mm / 1000.0, width_mm / 1000.0, height_mm / 1000.0, thickness_mm / 1000.0
    surface_area_m2 = 2.0 * (l_m * w_m + l_m * h_m + w_m * h_m)
    unit_net_mass_kg = surface_area_m2 * t_m * DENSITY_KG_M3[material]
    total_net_mass_kg = unit_net_mass_kg * qty

    welded_cbm = (l_m * w_m * h_m) * qty
    flat_pack_cbm = welded_cbm * pack_ratio
    cbam_share_pct = (total_net_mass_kg / CBAM_ANNUAL_EXEMPTION_KG) * 100.0

    return {
        "unit_net_mass_kg": unit_net_mass_kg,
        "total_net_mass_kg": total_net_mass_kg,
        "cbam_50t_share_pct": cbam_share_pct,
        "welded_cbm": welded_cbm,
        "flat_pack_cbm": flat_pack_cbm,
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Orientation EU CBAM 50t & flat-pack enclosure CBM estimator")
    p.add_argument("--length", type=float, default=1200.0, help="Enclosure length in mm")
    p.add_argument("--width", type=float, default=800.0, help="Enclosure width in mm")
    p.add_argument("--height", type=float, default=1600.0, help="Enclosure height in mm")
    p.add_argument("-t", "--thickness", type=float, default=2.0, help="Sheet thickness in mm")
    p.add_argument("-q", "--qty", type=int, default=10, help="Order quantity (pcs)")
    p.add_argument("--material", choices=sorted(DENSITY_KG_M3), default="carbon_steel")
    args = p.parse_args()

    r = estimate_enclosure_shipment(args.length, args.width, args.height, args.thickness, args.qty, args.material)
    print(f"Material: {args.material} | Qty: {args.qty} pcs")
    print(f"Est. Unit Net Mass: {r['unit_net_mass_kg']:.1f} kg | Total Net Mass: {r['total_net_mass_kg']:.1f} kg")
    print(f"Share of 50-Tonne Annual EU CBAM Threshold: {r['cbam_50t_share_pct']:.2f}%")
    print(f"Est. Welded Volume: {r['welded_cbm']:.2f} CBM | Est. Flat-Pack Volume (25% factor): {r['flat_pack_cbm']:.2f} CBM")
    print("Note: Orientation planning estimate only. Verify final HS/CN codes and packed pallet dimensions with your carrier/broker.")


if __name__ == "__main__":
    main()
