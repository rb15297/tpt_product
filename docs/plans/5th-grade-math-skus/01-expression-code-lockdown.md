# Agent Handoff — Expression Code Lockdown (5.OA)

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
| Title | Expression Code Lockdown |
| Subtitle | 5th Grade Numerical Expressions & Patterns Escape Room |
| Grade / Subject | 5th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `expression-code-lockdown` |
| Theme | Ops HQ / parentheses & patterns lab |
| Tagline | Mission Control locked the expression codes — evaluate grouping symbols, write expressions, and graph patterns to escape! |
| Suggested palette | Navy `#1A2F4A` / `#1E4D6B`, accent teal `#0D7377`, cool stone fills |
| Theme icons | Parentheses · Key · Grid · Clipboard |
| `hero_prompt_extra` | mission control ops lab navy teal parentheses brackets pattern graph clipboard key padlock |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "5.OA"
  - "5.OA.A.1"
  - "5.OA.A.2"
  - "5.OA.B.3"
```

**standards_list:** `5.OA.A.1`, `5.OA.A.2`, `5.OA.B.3`

## Room outline (4 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Expression Bay | Use parentheses, brackets, braces; evaluate expressions (5.OA.A.1) |
| 2 | Interpret & Write Lab | Write/interpret numerical expressions without evaluating (5.OA.A.2) |
| 3 | Pattern Rule Wing | Generate two numerical patterns from rules; identify relationships (5.OA.B.3) |
| 4 | Escape Graph Hall | Form ordered pairs from corresponding terms; graph on coordinate plane (5.OA.B.3) |

## Content rules

- Exactly 4 challenges per room; A–D choices with **4 distinct digits**; room `code` = correct digit sequence.
- Compact multi-step stems; target **~30 minutes** for all 16 items.
- Market listing copy as a 30-minute station (not 45–60).
- Sanitize fancy Unicode for fpdf2.
- Replace all scaffold `TODO` before QA.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Expression Code Lockdown" --grade "5th Grade" --subject "Math"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set in `product_spec.yaml`: `delivery_format: google_site`, images enabled (`cursor_grok`, `flat_educational_hybrid`), SEO title/keywords around numerical expressions / patterns / 5.OA / digital escape room / Google Site.

## Build chain (mandatory)

```bash
# After authoring spec + escape_room_content.py and accepting images to assets/generated/accepted/
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ → rb15297/expression-code-lockdown (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/expression-code-lockdown/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
