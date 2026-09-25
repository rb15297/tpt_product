# Agent Handoff — Measure and Angle Breakout (4.MD)

**Series:** 4th Grade Math Escape Rooms  
**Build this SKU only.** Do not scaffold or build other series products.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff + the series design spec:  
   `~/tpt_product/docs/superpowers/specs/2026-07-25-4th-grade-math-escape-series-design.md`
3. Scaffold, author, build google_site chain, deploy Pages, update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Measure and Angle Breakout |
| Subtitle | 4th Grade Measurement, Data & Angles Escape Room |
| Grade / Subject | 4th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `measure-angle-breakout` |
| Theme | Construction / survey site |
| Tagline | The survey site locked down — convert units, solve area problems, read line plots, and measure angles to escape! |
| Suggested palette | Blueprint blue `#1B4F72`, safety orange `#E67E22`, concrete gray fills |
| Theme icons | Ruler · Protractor · Plot · Hardhat |
| `hero_prompt_extra` | construction survey site blueprint protractor line plot area perimeter safety orange |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "4.MD"
  - "4.MD.A.1"
  - "4.MD.A.2"
  - "4.MD.A.3"
  - "4.MD.B.4"
  - "4.MD.C.5"
  - "4.MD.C.6"
  - "4.MD.C.7"
```

**standards_list:** `4.MD.A.1`, `4.MD.A.2`, `4.MD.A.3`, `4.MD.B.4`, `4.MD.C.5`, `4.MD.C.6`, `4.MD.C.7`

## Room outline (4 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Conversion Yard | Know relative sizes; convert larger → smaller units within one system (4.MD.A.1–2) |
| 2 | Area Perimeter Station | Apply area/perimeter formulas for rectangles in real-world problems (4.MD.A.3) |
| 3 | Line Plot Lab | Make/interpret line plots with fraction units; solve problems (4.MD.B.4) |
| 4 | Angle Measure Gate | Angle concepts; measure with protractor context; additive angles (4.MD.C.5–7) |

## Content rules

- Exactly 4 challenges per room; A–D with **4 distinct digits**; room `code` = correct digit sequence.
- Compact stems; **~30 minutes** for 16 items.
- For angles: use degree measures in choices; describe figures clearly without requiring a physical protractor.
- Sanitize Unicode; replace all `TODO`.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Measure and Angle Breakout" --grade "4th Grade" --subject "Math"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, images enabled, SEO: measurement conversion / area perimeter / angles / 4.MD / Google Site escape room.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy → rb15297/measure-angle-breakout
# google_site_url: https://rb15297.github.io/measure-angle-breakout/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
