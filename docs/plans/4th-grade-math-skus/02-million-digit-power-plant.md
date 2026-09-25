# Agent Handoff — Million Digit Power Plant (4.NBT)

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
| Title | Million Digit Power Plant |
| Subtitle | 4th Grade Place Value & Multi-Digit Operations Escape Room |
| Grade / Subject | 4th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `million-digit-power-plant` |
| Theme | Number factory / generators |
| Tagline | The power plant jammed at one million — restore place value, rounding, and multi-digit operations to escape! |
| Suggested palette | Steel blue `#1E3A5F`, amber `#E09F3E`, industrial gray fills |
| Theme icons | Gear · Digit · Turbine · Bolt |
| `hero_prompt_extra` | industrial number factory turbines place value chart million digits amber steel blue |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "4.NBT"
  - "4.NBT.A.1"
  - "4.NBT.A.2"
  - "4.NBT.A.3"
  - "4.NBT.B.4"
  - "4.NBT.B.5"
  - "4.NBT.B.6"
```

**standards_list:** `4.NBT.A.1`, `4.NBT.A.2`, `4.NBT.A.3`, `4.NBT.B.4`, `4.NBT.B.5`, `4.NBT.B.6`

**Limits:** Whole numbers ≤ 1,000,000. Division: up to 4-digit dividends ÷ 1-digit divisors; interpret remainders.

## Room outline (4 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Place Value Reactor | Place value ×10; read/write/compare multi-digit numbers (4.NBT.A.1–2) |
| 2 | Rounding Turbine | Round multi-digit whole numbers (4.NBT.A.3) |
| 3 | Multi-Digit Ops Boiler | Fluently add/subtract; multiply up to 4-digit × 1-digit and 2×2 (4.NBT.B.4–5) |
| 4 | Divide & Remainder Control | Find quotients/remainders; illustrate with equations/arrays/area (4.NBT.B.6) |

## Content rules

- Exactly 4 challenges per room; A–D with **4 distinct digits**; room `code` = correct digit sequence.
- Compact multi-step stems; target **~30 minutes** for all 16 items.
- Market as a 30-minute station.
- Sanitize fancy Unicode for fpdf2; replace all `TODO`.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Million Digit Power Plant" --grade "4th Grade" --subject "Math"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, images `cursor_grok` / `flat_educational_hybrid`, SEO around place value / multi-digit / 4.NBT / Google Site escape room.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy → rb15297/million-digit-power-plant
# google_site_url: https://rb15297.github.io/million-digit-power-plant/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
