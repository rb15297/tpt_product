# Agent Handoff — Fraction Factory Breakout (4.NF.B + 4.NF.C)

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
| Title | Fraction Factory Breakout |
| Subtitle | 4th Grade Fraction Operations & Decimals Escape Room |
| Grade / Subject | 4th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `fraction-factory-breakout` |
| Theme | Fraction factory → decimal shipping dock |
| Tagline | The factory line froze — rebuild unit fractions, operate on fractions, and ship decimal codes to escape! |
| Suggested palette | Teal `#2E86AB`, factory orange `#E07A3D`, light industrial fills |
| Theme icons | Conveyor · Fraction · Decimal · Crate |
| `hero_prompt_extra` | fraction factory conveyor belts unit fractions mixed numbers decimal dock teal orange |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "4.NF"
  - "4.NF.B.3"
  - "4.NF.B.4"
  - "4.NF.C.5"
  - "4.NF.C.6"
  - "4.NF.C.7"
```

**standards_list:** `4.NF.B.3`, `4.NF.B.4`, `4.NF.C.5`, `4.NF.C.6`, `4.NF.C.7` (include a/b/c/d subparts in teacher notes)

**Limits:** Denominators 2, 3, 4, 5, 6, 8, 10, 12, 100. Equivalence/ordering belongs in SKU 03 — keep light touch only if needed for ops.

## Room outline (4 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Unit Fraction Assembly | Compose/decompose fractions; unit-fraction sums (4.NF.B.3a–b) |
| 2 | Add/Subtract Mixed Line | Add/subtract mixed numbers with like denominators; word problems (4.NF.B.3c–d) |
| 3 | Multiply by Whole Bay | Multiply fraction by whole number; word problems (4.NF.B.4) |
| 4 | Decimal Dock | Tenths/hundredths; decimal notation; compare decimals (4.NF.C.5–7) |

## Content rules

- Exactly 4 challenges per room; A–D with **4 distinct digits**; room `code` = correct digit sequence.
- Compact stems; **~30 minutes** for 16 items.
- Prefer like-denominator add/subtract; keep decimal comparisons to hundredths.
- Sanitize Unicode; replace all `TODO`.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Fraction Factory Breakout" --grade "4th Grade" --subject "Math"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, images enabled, SEO: adding fractions / multiplying fractions / decimals / 4.NF / Google Site escape room.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy → rb15297/fraction-factory-breakout
# google_site_url: https://rb15297.github.io/fraction-factory-breakout/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
