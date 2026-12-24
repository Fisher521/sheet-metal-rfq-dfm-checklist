# Sheet Metal RFQ & DFM Checklist (Drawing-Based Fabrication)

An open-source engineering and procurement checklist for preparing complete, quotable **custom sheet metal fabrication RFQ packages** — covering low-volume prototypes (1–50 pcs), welded machine enclosures, pilot runs, and repeat OEM batches.

> **Interactive version (no login required):** [Steadfab RFQ Scope Checklist Tool](https://steadfab.com/tools/rfq-checklist) — generate a copyable plain-text RFQ scope summary in your browser.

---

## Why This Repo Exists

Most quotation delays and unexpected revision costs in custom sheet metal fabrication do not come from cutting or bending complexity — they come from missing RFQ inputs:

- 3D STEP sent without a 2D PDF showing **tolerances, threads, or PEM/hardware callouts**
- Generic material notes (`"aluminum"`, `"stainless"`) without **alloy grade or thickness**
- Unclear **surface finish boundaries** (cosmetic side, RAL/gloss spec, ground-stud masking, outsourced batch minimums)
- Missing **prototype vs. repeat batch quantities** (which changes tooling, nesting, and setup amortization)

Use the templates in this repository to standardize your RFQ package before sending drawings to any sheet metal supplier.

---

## What's Included

| File | Purpose |
| :--- | :--- |
| [`checklists/rfq-package-checklist.md`](checklists/rfq-package-checklist.md) | Copy-paste Markdown checklist for Jira, GitHub Issues, or RFQ emails |
| [`checklists/bom-and-finish-template.csv`](checklists/bom-and-finish-template.csv) | Clean multi-part BOM & surface finish spreadsheet template (with 2 generic example rows) |
| [`checklists/fai-and-enclosure-inspection-points.md`](checklists/fai-and-enclosure-inspection-points.md) | First Article Inspection (FAI) & welded enclosure interface checklist (doors, hinges, flatness, masking) |
| [`checklists/eu-cbam-50t-import-checklist.md`](checklists/eu-cbam-50t-import-checklist.md) | 2026 EU CBAM 50-tonne annual net-mass exemption checkpoints for small-batch steel/aluminium imports |
| [`checklists/flat-pack-vs-welded-enclosure-rfq.md`](checklists/flat-pack-vs-welded-enclosure-rfq.md) | Flat-pack (knock-down) panel kit vs. fully welded enclosure RFQ & landed-freight checklist |
| [`checklists/welded-frame-post-weld-gantry-machining-rfq.md`](checklists/welded-frame-post-weld-gantry-machining-rfq.md) | Post-weld CNC gantry machining datum, weld allowance & masking checklist for heavy machine bases |
| [`calculators/sheet_metal_bend_calc.py`](calculators/sheet_metal_bend_calc.py) | Standalone Python CLI for air-bending allowance, bend deduction, flat blank length & DFM warnings |
| [`calculators/eu_cbam_50t_estimator.py`](calculators/eu_cbam_50t_estimator.py) | Standalone Python CLI for 2026 EU CBAM 50t net-mass share & welded vs. flat-pack CBM planning |

---

## Quick 6-Point RFQ Readiness Check

| Area | Minimum Inputs for an Accurate Quote | Common Misses That Stall Quotes |
| :--- | :--- | :--- |
| **1. Drawing Package** | Native/neutral 3D (`STEP`/`IGES`) + 2D `PDF` per part + revision code | Sending STEP only (missing thread/tolerance/bend notes) |
| **2. Material & Thickness** | Exact alloy grade (e.g., `5052-H32`, `SUS304`, `SPCC`) + nominal thickness | Writing "2mm steel" without specifying CRS vs. HRS vs. galvanized |
| **3. Quantity Tiers** | Prototype/sample qty + expected pilot or annual repeat volume | Quoting 2 pcs without noting whether 50 pcs/quarter follows |
| **4. Critical Interfaces** | Functional datums, mating holes, door/frame clearances, hardware list | Applying tight CNC tolerances (`±0.05 mm`) globally to bent flanges |
| **5. Surface Finish** | Finish type (powder coat, anodize, brush, passivation), RAL/color, cosmetic face, masking areas | Omitting grounding-stud/thread masking or assuming small-lot specialty finishes have no batch minimum |
| **6. Delivery & Packaging** | Target destination city/port, Incoterms preference (`EXW`/`FOB`/`DAP`), export crating needs | Leaving oversized welded frames unspecified for flat-pack vs. fully welded shipping |

---

## Reference Engineering Guides

Maintained alongside the technical guides at **[Steadfab](https://steadfab.com)** (drawing-based custom sheet metal fabrication in Suzhou, China):

- [Low-Volume Sheet Metal Fabrication from Drawings (1–50 pcs)](https://steadfab.com/guides/low-volume-sheet-metal-fabrication-from-drawings)
- [OEM Machine Enclosure FAI, Tolerances & Door/Panel Interfaces](https://steadfab.com/guides/oem-machine-enclosure-fai-and-tolerances)
- [Sheet Metal Surface Finishing & Outsourcing Boundaries](https://steadfab.com/guides/sheet-metal-surface-finishing-outsourcing-boundaries)
- [EU CBAM 50-Tonne Exemption for Small-Batch Sheet Metal (2026)](https://steadfab.com/guides/eu-cbam-50-tonne-exemption-small-batch-sheet-metal)
- [Instant-Quote Platforms vs. Direct China Sheet Metal Factory](https://steadfab.com/guides/instant-quote-platforms-vs-direct-china-sheet-metal-factory)
- [Flat-Pack vs. Fully Welded Machine Enclosures for Export Shipping](https://steadfab.com/guides/flat-pack-knock-down-machine-enclosures-shipping-cost)
- [Custom Machine Enclosures & Welded Frames](https://steadfab.com/products/machine-enclosure)
- [CNC Gantry Machined Welded Machine Frames](https://steadfab.com/industries/cnc-gantry-machined-welded-frames)
- [Custom Sheet Metal for Packaging Machinery OEMs](https://steadfab.com/industries/packaging-machinery-sheet-metal)
- [Transferring Sheet Metal Parts to a Second Supplier in China](https://steadfab.com/guides/transferring-sheet-metal-parts-second-supplier-china)
- [Lavorazione Lamiera su Disegno (IT — 1–50 pz)](https://steadfab.com/it/lavorazione-lamiera-taglio-laser-piegatura-su-disegno)
- [Interactive No-Login RFQ Checklist Tool](https://steadfab.com/tools/rfq-checklist)
- [Sheet Metal Bend Allowance, K-Factor & Min Flange Calculator](https://steadfab.com/tools/sheet-metal-bend-calculator)
- [Flat-Pack Enclosure Freight & 2026 EU CBAM 50t Calculator](https://steadfab.com/tools/enclosure-freight-cbam-calculator)
- [2-Page Suzhou Factory Capability Sheet PDF (14 mm SS/Al, ±0.2 mm, CNC Gantry)](https://steadfab.com/downloads/Steadfab-Suzhou-Capability-Sheet.pdf)

---

## Contributing & License

Pull requests for additional DFM checkpoints (e.g., weld-distortion callouts, PEM hardware clearance tables, or regional export packaging notes) are welcome.

Licensed under the [MIT License](LICENSE).
