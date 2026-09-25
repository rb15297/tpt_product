# Agent Handoff — Volume Measure Vault (5.MD)

**Series:** 5th Grade Math Escape Rooms  
**Build this SKU only.** Do not scaffold or build other series products.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff + the series design spec:  
   `~/tpt_product/docs/superpowers/specs/2026-07-28-5th-grade-math-escape-series-design.md`
3. Scaffold, author, build google_site chain, deploy Pages, update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Volume Measure Vault |
| Subtitle | 5th Grade Measurement, Data & Volume Escape Room |
| Grade / Subject | 5th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `volume-measure-vault` |
| Theme | Warehouse / packing vault (volume-heavy) |
| Tagline | The warehouse vault sealed shut — convert units, read fraction line plots, and unlock volume with unit cubes and formulas! |
| Suggested palette | Warehouse rust `#B5651D`, slate `#3D405B`, kraft `#F2CC8F` |
| Theme icons | Cube · Ruler · Plot · Vault |
| `hero_prompt_extra` | warehouse packing vault rust slate kraft unit cubes rectangular prism volume line plot ruler |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "5.MD"
  - "5.MD.A.1"
  - "5.MD.B.2"
  - "5.MD.C.3"
  - "5.MD.C.4"
  - "5.MD.C.5"
```

**standards_list:** `5.MD.A.1`, `5.MD.B.2`, `5.MD.C.3`, `5.MD.C.4`, `5.MD.C.5`

**Limits:** Convert like measurement units within a system (metric or customary, not mixing systems in one item). Line plots use fraction units (1/2, 1/4, 1/8). Volume: unit cubes; right rectangular prisms; V = l × w × h and V = b × h; additive volume of non-overlapping prisms. Whole-number edge lengths for formula items.

## Room outline (4 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Conversion Yard | Convert like measurement units; multi-step word problems (5.MD.A.1) |
| 2 | Fraction Line Plot Lab | Make/interpret line plots with fractional units; operations from data (5.MD.B.2) |
| 3 | Unit Cube Chamber | Volume as attribute; pack with unit cubes; count cubic units (5.MD.C.3–4) |
| 4 | Prism Volume Formula Gate | V = lwh / V = bh; additive composite rectangular prisms (5.MD.C.5) |

## Content rules

- Exactly 4 challenges per room; A–D with **4 distinct digits**; room `code` = correct digit sequence.
- Compact multi-step stems; target **~30 minutes** for all 16 items.
- Market as a 30-minute station.
- Sanitize fancy Unicode for fpdf2; replace all `TODO`.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Volume Measure Vault" --grade "5th Grade" --subject "Math"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, images `cursor_grok` / `flat_educational_hybrid`, SEO around volume rectangular prism / measurement conversion / line plot / 5.MD / Google Site escape room.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy → rb15297/volume-measure-vault
# google_site_url: https://rb15297.github.io/volume-measure-vault/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
