# Drawing-Based Sheet Metal RFQ Package Checklist

Copy and paste this checklist into your internal engineering ticket or RFQ email before releasing drawings to suppliers.

## 1. Files & Revision Control
- [ ] 3D CAD included (`STEP` / `STP` preferred) for every fabricated part and welded assembly
- [ ] 2D drawing (`PDF`) included with explicit revision letter/number matching the 3D file name
- [ ] Flat pattern (`DXF`) included if bend deduction / K-factor is controlled by engineering (optional if supplier calculates from 3D)
- [ ] NDA status clarified *before* attaching restricted drawings

## 2. Material & Thickness
- [ ] Exact alloy grade specified (e.g., `SPCC`, `Q235B`, `SUS304`, `SUS316L`, `5052-H32`, `5754`, `6061-T6`)
- [ ] Nominal sheet thickness specified in `mm` (or explicit gauge standard)
- [ ] Equivalent local/regional material substitutions marked as `Allowed (with approval)` or `Strict grade only`

## 3. Forming, Hardware & Welding
- [ ] General tolerance standard called out (e.g., `ISO 2768-mK` for sheet metal) with tight tolerances limited to functional features
- [ ] Pressed-in hardware (`PEM` studs/nuts/standoffs, rivets, captive screws) listed with exact part numbers or thread sizes
- [ ] Welded assemblies specify weld type (continuous vs. stitch/tack), grind-flush cosmetic zones, and leak-tightness requirements (if any)
- [ ] Critical mating interfaces (door-to-frame gap, hinge/latch cutouts, mounting hole patterns) clearly marked

## 4. Surface Finishing & Masking
- [ ] Surface treatment specified (raw/deburred, brushed, passivated, powder coated, anodized, zinc plated, etc.)
- [ ] Color/texture spec included for coatings (e.g., RAL code, matte/semi-gloss/fine texture)
- [ ] Cosmetic (Class-A) vs. non-cosmetic internal surfaces distinguished
- [ ] Masking zones marked on the 2D drawing (grounding studs, tapped holes, mating contact surfaces)

## 5. Commercial, Inspection & Logistics
- [ ] Prototype / first-article quantity AND expected repeat/annual batch quantity stated
- [ ] Required inspection deliverables stated (e.g., dimensional FAI report, material certificate/mill test report, coating thickness check)
- [ ] Destination country/city and preferred Incoterms (`EXW`, `FOB`, `CIF`, `DAP`) stated
- [ ] Export packaging needs noted (e.g., foam-wrapped carton vs. fumigation-free plywood crate for heavy enclosures)

---

Need a quick interactive version to copy a formatted scope note? Try the free, no-login [Steadfab RFQ Scope Checklist](https://steadfab.com/tools/rfq-checklist).
