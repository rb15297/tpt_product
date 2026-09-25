# Agent Handoff — Decimal Place Power Plant (5.NBT.A)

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
| Title | Decimal Place Power Plant |
| Subtitle | 5th Grade Place Value & Decimals Escape Room |
| Grade / Subject | 5th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `decimal-place-power-plant` |
| Theme | Number plant / place-value reactors |
| Tagline | The decimal plant jammed at the thousandths place — restore place value, powers of ten, and rounding to escape! |
| Suggested palette | Steel blue `#1E3A5F`, amber `#E09F3E`, industrial gray fills |
| Theme icons | Gear · Decimal · Turbine · Bolt |
| `hero_prompt_extra` | industrial decimal power plant turbines place value chart thousandths amber steel blue |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "5.NBT"
  - "5.NBT.A.1"
  - "5.NBT.A.2"
  - "5.NBT.A.3"
  - "5.NBT.A.4"
```

**standards_list:** `5.NBT.A.1`, `5.NBT.A.2`, `5.NBT.A.3`, `5.NBT.A.4`

**Limits:** Decimals to thousandths. Emphasize ×10 / ÷10 place relationships and powers of 10 patterns. Do **not** cover multi-digit/decimal computation (that is SKU 3).

## Room outline (4 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Place Value Reactor | Digits in one place represent 10× the place to its right (5.NBT.A.1) |
| 2 | Powers of Ten Turbine | Patterns when multiplying/dividing by powers of 10; exponents (5.NBT.A.2) |
| 3 | Decimal Form Boiler | Read/write decimals to thousandths (base-ten, number, expanded); compare (5.NBT.A.3) |
| 4 | Round & Compare Control | Round decimals to any place; reinforce comparisons (5.NBT.A.4 + A.3) |

## Content rules

- Exactly 4 challenges per room; A–D with **4 distinct digits**; room `code` = correct digit sequence.
- Compact multi-step stems; target **~30 minutes** for all 16 items.
- Market as a 30-minute station.
- Sanitize fancy Unicode for fpdf2; replace all `TODO`.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Decimal Place Power Plant" --grade "5th Grade" --subject "Math"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, images `cursor_grok` / `flat_educational_hybrid`, SEO around decimal place value / thousandths / 5.NBT / Google Site escape room.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy → rb15297/decimal-place-power-plant
# google_site_url: https://rb15297.github.io/decimal-place-power-plant/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
