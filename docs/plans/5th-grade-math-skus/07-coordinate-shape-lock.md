# Agent Handoff — Coordinate Shape Lock (5.G)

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
| Title | Coordinate Shape Lock |
| Subtitle | 5th Grade Coordinate Plane & 2D Shape Classification Escape Room |
| Grade / Subject | 5th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `coordinate-shape-lock` |
| Theme | Map studio / geometry vault |
| Tagline | The map studio locked the grid — plot points in Quadrant I, solve real-world graphs, and classify shapes by attributes to escape! |
| Suggested palette | Ocean teal `#0D7377`, ink `#212529`, soft sand `#E9C46A` |
| Theme icons | Grid · Point · Triangle · Lock |
| `hero_prompt_extra` | map studio coordinate plane quadrant one teal sand shape hierarchy classify triangle vault lock |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "5.G"
  - "5.G.A.1"
  - "5.G.A.2"
  - "5.G.B.3"
  - "5.G.B.4"
```

**standards_list:** `5.G.A.1`, `5.G.A.2`, `5.G.B.3`, `5.G.B.4`

**Limits:** Coordinate plane: first quadrant emphasis (positive ordered pairs) unless a stem clearly needs axes labels only. Classify 2D figures in a hierarchy (e.g., rectangles → parallelograms → quadrilaterals). Attribute-based classification for triangles and quadrilaterals.

## Room outline (4 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Coordinate Grid Archive | Axes, origin, coordinate pairs; locate/plot points (5.G.A.1) |
| 2 | Real-World Plot Studio | Represent real-world/math problems by graphing points (5.G.A.2) |
| 3 | Hierarchy Classify Vault | Categories of 2D figures; hierarchy of properties (5.G.B.3) |
| 4 | Attribute Escape Gallery | Classify figures in a hierarchy based on properties (5.G.B.4) |

## Content rules

- Exactly 4 challenges per room; A–D with **4 distinct digits**; room `code` = correct digit sequence.
- Compact multi-step stems; target **~30 minutes** for all 16 items.
- Market as a 30-minute station.
- Sanitize fancy Unicode for fpdf2; replace all `TODO`.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Coordinate Shape Lock" --grade "5th Grade" --subject "Math"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, images `cursor_grok` / `flat_educational_hybrid`, SEO around coordinate plane / classify 2D shapes / 5.G / Google Site escape room.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy → rb15297/coordinate-shape-lock
# google_site_url: https://rb15297.github.io/coordinate-shape-lock/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
