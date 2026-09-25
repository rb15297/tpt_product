# Agent Handoff — Fraction Factor Factory (5.NF.B)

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
| Title | Fraction Factor Factory |
| Subtitle | 5th Grade Multiplying & Dividing Fractions Escape Room |
| Grade / Subject | 5th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `fraction-factor-factory` |
| Theme | Fraction factory / multiply-divide assembly line |
| Tagline | The fraction factory stalled on the multiply line — interpret fractions as division, scale quantities, and divide unit fractions to escape! |
| Suggested palette | Indigo `#3D348B`, apricot `#F7B267`, soft gray fills |
| Theme icons | Factory · Fraction · Area · Divide |
| `hero_prompt_extra` | fraction factory indigo apricot multiply divide unit fractions area model assembly line |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "5.NF"
  - "5.NF.B.3"
  - "5.NF.B.4"
  - "5.NF.B.5"
  - "5.NF.B.6"
  - "5.NF.B.7"
```

**standards_list:** `5.NF.B.3`, `5.NF.B.4`, `5.NF.B.5`, `5.NF.B.6`, `5.NF.B.7`

**Limits:** Denominators from {2, 3, 4, 5, 6, 8, 10, 12}. Division limited to unit fraction ÷ whole and whole ÷ unit fraction (5.NF.B.7). Include fraction × fraction and area models (5.NF.B.4). Do **not** cover add/subtract unlike denominators (SKU 4).

## Room outline (4 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Fraction-as-Division Dock | Interpret a/b as division; word problems → fraction/mixed answers (5.NF.B.3) |
| 2 | Multiply Fractions Bay | Multiply fraction × whole and fraction × fraction; area models (5.NF.B.4) |
| 3 | Scaling & Area Wing | Multiplication as scaling; real-world multiply fraction problems (5.NF.B.5–6) |
| 4 | Divide Unit Fractions Vault | Divide unit fractions by wholes and wholes by unit fractions (5.NF.B.7) |

## Content rules

- Exactly 4 challenges per room; A–D with **4 distinct digits**; room `code` = correct digit sequence.
- Compact multi-step stems; target **~30 minutes** for all 16 items.
- Market as a 30-minute station.
- Sanitize fancy Unicode for fpdf2; replace all `TODO`.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Fraction Factor Factory" --grade "5th Grade" --subject "Math"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, images `cursor_grok` / `flat_educational_hybrid`, SEO around multiplying dividing fractions / unit fractions / 5.NF / Google Site escape room.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy → rb15297/fraction-factor-factory
# google_site_url: https://rb15297.github.io/fraction-factor-factory/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
