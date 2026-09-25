# Agent Handoff — Fraction Balance Escape (4.NF.A)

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
| Title | Fraction Balance Escape |
| Subtitle | 4th Grade Fraction Equivalence & Ordering Escape Room |
| Grade / Subject | 4th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `fraction-balance-escape` |
| Theme | Balance / scale museum |
| Tagline | The museum balances are locked — prove equivalence and order fractions to reopen every gallery! |
| Suggested palette | Forest green `#2D6A4F`, warm cream fills, copper accent `#B5651D` |
| Theme icons | Balance · Fraction bar · Scale · Key |
| `hero_prompt_extra` | museum balance scale fraction bars equivalent fractions green copper gallery |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "4.NF"
  - "4.NF.A.1"
  - "4.NF.A.2"
```

**standards_list:** `4.NF.A.1`, `4.NF.A.2` (include sub-parts in teacher notes as needed)

**Limits:** Denominators 2, 3, 4, 5, 6, 8, 10, 12, 100. Focus on **equivalence and ordering only** (not fraction operations — that is SKU 04).

## Room outline (4 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Equivalence Gallery | Explain why a/b = (n×a)/(n×b); generate equivalents (4.NF.A.1) |
| 2 | Benchmark Trail | Use benchmarks (0, 1/2, 1) to reason about size |
| 3 | Compare Exhibit | Compare two fractions with different numerators/denominators (4.NF.A.2) |
| 4 | Order & Escape Hall | Order sets of fractions; justify with visual models or common denominators |

## Content rules

- Exactly 4 challenges per room; A–D with **4 distinct digits**; room `code` = correct digit sequence.
- Compact stems; **~30 minutes** for 16 items.
- Prefer visual-model reasoning in explanations; avoid requiring drawing tools on the site.
- Sanitize Unicode; replace all `TODO`.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Fraction Balance Escape" --grade "4th Grade" --subject "Math"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, images enabled, SEO: fraction equivalence / comparing fractions / 4.NF / Google Site escape room.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy → rb15297/fraction-balance-escape
# google_site_url: https://rb15297.github.io/fraction-balance-escape/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
