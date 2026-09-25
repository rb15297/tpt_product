# Agent Handoff — Comparison Code Lockdown (4.OA)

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
| Title | Comparison Code Lockdown |
| Subtitle | 4th Grade Multiplicative Comparison & Patterns Escape Room |
| Grade / Subject | 4th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `comparison-code-lockdown` |
| Theme | Ops HQ / code-breaking lab |
| Tagline | Mission Control locked the comparison codes — crack multiplicative comparisons, factors, and patterns to escape! |
| Suggested palette | Navy `#1A2F4A` / `#1E4D6B`, accent orange `#E07A3D`, cool stone fills |
| Theme icons | Grid · Key · Bolt · Clipboard |
| `hero_prompt_extra` | mission control ops lab orange navy comparison equations factor board clipboard key padlock |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "4.OA"
  - "4.OA.A.1"
  - "4.OA.A.2"
  - "4.OA.A.3"
  - "4.OA.B.4"
  - "4.OA.C.5"
```

**standards_list:** `4.OA.A.1`, `4.OA.A.2`, `4.OA.A.3`, `4.OA.B.4`, `4.OA.C.5`

## Room outline (4 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Multiplicative Comparison Bay | Interpret comparison equations; “times as many” (4.OA.A.1–2) |
| 2 | Multistep Word Lab | Multistep word problems; remainder interpretation; estimate (4.OA.A.3) |
| 3 | Factor & Multiple Vault | Factor pairs, multiples, prime/composite 1–100 (4.OA.B.4) |
| 4 | Pattern Escape Wing | Number/shape patterns; features of the rule (4.OA.C.5) |

## Content rules

- Exactly 4 challenges per room; A–D choices with **4 distinct digits**; room `code` = correct digit sequence.
- Compact multi-step stems; target **~30 minutes** for all 16 items.
- Market listing copy as a 30-minute station (not 45–60).
- Sanitize fancy Unicode for fpdf2.
- Replace all scaffold `TODO` before QA.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Comparison Code Lockdown" --grade "4th Grade" --subject "Math"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set in `product_spec.yaml`: `delivery_format: google_site`, images enabled (`cursor_grok`, `flat_educational_hybrid`), SEO title/keywords around multiplicative comparison / factors / 4.OA / digital escape room / Google Site.

## Build chain (mandatory)

```bash
# After authoring spec + escape_room_content.py and accepting images to assets/generated/accepted/
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ → rb15297/comparison-code-lockdown (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/comparison-code-lockdown/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- `qa_check.py --post-build` exits 0
- Live Pages URL returns HTTP 200
- `PRODUCTS.md` updated for this folder only (Shipped + master code + Pages URL)
