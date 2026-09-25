# Agent Handoff — Decimal Ops Breakout (5.NBT.B)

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
| Title | Decimal Ops Breakout |
| Subtitle | 5th Grade Multi-Digit & Decimal Operations Escape Room |
| Grade / Subject | 5th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `decimal-ops-breakout` |
| Theme | Calculation center / ops control room |
| Tagline | The calculation center locked mid-shift — finish multi-digit multiply, long division, and decimal operations to break out! |
| Suggested palette | Deep teal `#0F4C5C`, coral `#E36414`, slate fills |
| Theme icons | Calculator · Divide · Decimal · Lock |
| `hero_prompt_extra` | calculation control room teal coral multi-digit multiply long division decimal ops lock |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "5.NBT"
  - "5.NBT.B.5"
  - "5.NBT.B.6"
  - "5.NBT.B.7"
```

**standards_list:** `5.NBT.B.5`, `5.NBT.B.6`, `5.NBT.B.7`

**Limits:** Fluently multiply multi-digit wholes using standard algorithm. Divide up to 4-digit ÷ 2-digit. Decimal ops to hundredths (add/subtract/multiply/divide) with concrete models or strategies that connect to place value. Do **not** reteach place-value concepts from SKU 2 beyond what's needed to place the decimal point.

## Room outline (4 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Multi-Digit Multiply Bay | Fluently multiply multi-digit whole numbers (5.NBT.B.5) |
| 2 | Long Division Dock | Find whole-number quotients; 4-digit ÷ 2-digit; illustrate strategies (5.NBT.B.6) |
| 3 | Decimal Add/Subtract Line | Add and subtract decimals to hundredths (5.NBT.B.7) |
| 4 | Decimal Multiply/Divide Gate | Multiply and divide decimals to hundredths (5.NBT.B.7) |

## Content rules

- Exactly 4 challenges per room; A–D with **4 distinct digits**; room `code` = correct digit sequence.
- Compact multi-step stems; target **~30 minutes** for all 16 items.
- Market as a 30-minute station.
- Sanitize fancy Unicode for fpdf2; replace all `TODO`.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Decimal Ops Breakout" --grade "5th Grade" --subject "Math"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, images `cursor_grok` / `flat_educational_hybrid`, SEO around decimal operations / long division / multi-digit multiplication / 5.NBT / Google Site escape room.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy → rb15297/decimal-ops-breakout
# google_site_url: https://rb15297.github.io/decimal-ops-breakout/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
