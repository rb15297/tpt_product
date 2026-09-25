# Agent Handoff — Line and Shape Vault (4.G)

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
| Title | Line and Shape Vault |
| Subtitle | 4th Grade Lines, Angles & Shape Classification Escape Room |
| Grade / Subject | 4th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `line-shape-vault` |
| Theme | Design studio / geometry vault |
| Tagline | The geometry vault sealed shut — identify lines and angles, classify shapes, and find symmetry to escape! |
| Suggested palette | Deep plum `#4A306D`, gold accent `#C9A227`, soft lavender/gray fills |
| Theme icons | Line · Angle · Triangle · Mirror |
| `hero_prompt_extra` | geometry design vault parallel perpendicular lines triangles symmetry gold plum |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "4.G"
  - "4.G.A.1"
  - "4.G.A.2"
  - "4.G.A.3"
```

**standards_list:** `4.G.A.1`, `4.G.A.2`, `4.G.A.3`

## Room outline (4 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Lines & Rays Archive | Points, lines, line segments, rays; parallel/perpendicular (4.G.A.1) |
| 2 | Angle Class Vault | Right/acute/obtuse; classify 2D figures by presence/absence of angles/lines (4.G.A.2) |
| 3 | Triangle Studio | Classify triangles (right/acute/obtuse; equilateral/isosceles/scalene as fits 4.G.A.2) |
| 4 | Symmetry Escape Gallery | Line-symmetric figures; draw/identify lines of symmetry (4.G.A.3) |

## Content rules

- Exactly 4 challenges per room; A–D with **4 distinct digits**; room `code` = correct digit sequence.
- Compact stems; **~30 minutes** for 16 items.
- Describe figures in text clearly (or reference simple labeled diagrams in choices) — site is MC only.
- Sanitize Unicode; replace all `TODO`.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Line and Shape Vault" --grade "4th Grade" --subject "Math"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, images enabled, SEO: lines angles / classify shapes / symmetry / 4.G / Google Site escape room.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy → rb15297/line-shape-vault
# google_site_url: https://rb15297.github.io/line-shape-vault/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
