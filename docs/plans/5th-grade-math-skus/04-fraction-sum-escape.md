# Agent Handoff — Fraction Sum Escape (5.NF.A)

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
| Title | Fraction Sum Escape |
| Subtitle | 5th Grade Adding & Subtracting Fractions Escape Room |
| Grade / Subject | 5th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `fraction-sum-escape` |
| Theme | Balance / scale museum for unlike denominators |
| Tagline | The fraction balances tipped — use equivalent fractions to add and subtract unlike denominators and escape! |
| Suggested palette | Forest green `#2D6A4F`, cream `#F4F1DE`, gold accent `#D4A373` |
| Theme icons | Balance · Fraction · Scale · Key |
| `hero_prompt_extra` | fraction balance museum green cream gold unlike denominators mixed numbers scale padlock |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "5.NF"
  - "5.NF.A.1"
  - "5.NF.A.2"
```

**standards_list:** `5.NF.A.1`, `5.NF.A.2`

**Limits:** Denominators from {2, 3, 4, 5, 6, 8, 10, 12}. Include mixed numbers. Use equivalent fractions to produce like denominators. Do **not** cover multiply/divide fractions (SKU 5).

## Room outline (4 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Equivalence Prep Gallery | Rewrite fractions with common denominators; prep for ops (supports 5.NF.A.1) |
| 2 | Unlike Denominator Sum Hall | Add fractions with unlike denominators (5.NF.A.1) |
| 3 | Mixed Number Difference Lab | Subtract fractions/mixed numbers with unlike denominators (5.NF.A.1) |
| 4 | Word Problem Escape | Real-world add/subtract fraction problems; estimate reasonableness (5.NF.A.2) |

## Content rules

- Exactly 4 challenges per room; A–D with **4 distinct digits**; room `code` = correct digit sequence.
- Compact multi-step stems; target **~30 minutes** for all 16 items.
- Market as a 30-minute station.
- Sanitize fancy Unicode for fpdf2; replace all `TODO`.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Fraction Sum Escape" --grade "5th Grade" --subject "Math"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, images `cursor_grok` / `flat_educational_hybrid`, SEO around adding subtracting fractions / unlike denominators / 5.NF / Google Site escape room.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy → rb15297/fraction-sum-escape
# google_site_url: https://rb15297.github.io/fraction-sum-escape/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
