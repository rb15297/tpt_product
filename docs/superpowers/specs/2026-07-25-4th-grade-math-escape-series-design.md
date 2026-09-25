# 4th Grade Math Escape Room Series — Design Spec

**Date:** 2026-07-25  
**Status:** Plan locked (Cursor approve). Builds deferred — one new agent per SKU.  
**Related:** `docs/plans/4th-grade-math-year-series-plan.html`, `docs/plans/4th-grade-math-skus/`

## Stage 1 research note

- **Category:** Grade 4 math digital escape rooms — HIGH competition on TPT; buyers still pay for no-prep, click-and-assign, standards-tagged units.
- **Gap vs typical listings:** Many single “mixed review” escapes. Differentiator: **unit-depth Google Site series** aligned to CCSS-M domains, with **Fractions split** into two SKUs (major work of Grade 4).
- **Parity:** Mirrors shipped 3rd Grade Math line (`tpt_product21–25`) but targets **~30 minutes** (3rd grade marketed 45–60).
- **Price:** $8.99 each; year bundle listing later ~$39.99 (~25% off 6×$8.99).
- **Seasonality:** Fall NBT/OA; winter–spring NF; late spring MD/G; EOY/test-prep lifts all SKUs.
- **Exclude:** Do not re-ship any title already in `PRODUCTS.md`. No 4th Grade Math SKUs exist yet.

## Decisions

| Decision | Choice |
|---|---|
| SKU count | 6 (Fractions split: 4.NF.A vs 4.NF.B+C) |
| Themes | Independent per SKU |
| Delivery | `google_site` |
| Pacing | 4×4 = 16 MC challenges, ~30 minutes |
| Build order | None required — independent agent builds |
| Bundle | Listing-only after SKUs ship; no mega-room |

## SKU lineup

| # | Title | Focus | Slug | Handoff |
|---|---|---|---|---|
| 1 | Comparison Code Lockdown | 4.OA | `comparison-code-lockdown` | `docs/plans/4th-grade-math-skus/01-comparison-code-lockdown.md` |
| 2 | Million Digit Power Plant | 4.NBT | `million-digit-power-plant` | `docs/plans/4th-grade-math-skus/02-million-digit-power-plant.md` |
| 3 | Fraction Balance Escape | 4.NF.A | `fraction-balance-escape` | `docs/plans/4th-grade-math-skus/03-fraction-balance-escape.md` |
| 4 | Fraction Factory Breakout | 4.NF.B + 4.NF.C | `fraction-factory-breakout` | `docs/plans/4th-grade-math-skus/04-fraction-factory-breakout.md` |
| 5 | Measure and Angle Breakout | 4.MD | `measure-angle-breakout` | `docs/plans/4th-grade-math-skus/05-measure-angle-breakout.md` |
| 6 | Line and Shape Vault | 4.G | `line-shape-vault` | `docs/plans/4th-grade-math-skus/06-line-shape-vault.md` |

## Content rules (all SKUs)

- Exactly 4 rooms × 4 challenges; choices A–D with 4 distinct digits; room `code` = correct-answer digit sequence.
- Compact multi-step stems (one screen) so 16 items fit ~30 minutes.
- NF denominators limited to 2, 3, 4, 5, 6, 8, 10, 12, 100.
- NBT whole numbers ≤ 1,000,000.
- Edit only `product_spec.yaml` + `escape_room_content.py` after scaffold.
- Never copy `*.py` between product folders — always scaffold from `~/tpt_product`.
- Topic-first titles; tag CCSS in `pe_strip`; teacher guide may note TEKS / B.E.S.T. / SOL topic overlap (no fake codes).

## Independent build protocol (for a cold agent)

Use when the human opens a **new chat** and points at one handoff file.

1. Read `MEMORY.md`, `PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Read **only** the assigned handoff under `docs/plans/4th-grade-math-skus/`.
3. From `~/tpt_product`:
   ```bash
   python3 scaffold_new_product.py "<Exact Title>" --grade "4th Grade" --subject "Math"
   ```
4. In the new `~/tpt_productN`: set `delivery_format: google_site`, fill `product_spec.yaml` + `escape_room_content.py` from the handoff (replace all `TODO`).
5. Images: `enabled: true`, `provider: cursor_grok`, `style: flat_educational_hybrid`; GenerateImage → `assets/generated/accepted/` (hero, room1–4, celebration, final).
6. Build:
   ```bash
   python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
   ```
7. Deploy `output/{site_dir}/` to `rb15297/<kebab-slug>/` with `.nojekyll` (student site only).
8. Set `google_site_url: https://rb15297.github.io/<slug>/`, rebuild PDFs, re-QA, verify HTTP 200.
9. Update `PRODUCTS.md` for **this folder only** (Planned → Shipped + master code + Pages URL).
10. **Do not** scaffold or build other series SKUs. Year-bundle listing is a separate later task.

### Suggested user prompt for a new agent

```text
Build the 4th Grade Math escape room using only
~/tpt_product/docs/plans/4th-grade-math-skus/0N-<slug>.md
and the tpt-escape-room-template skill. Do not build other SKUs.
```

## Out of scope for the planning phase

Scaffolding, challenge banks, image gen, Pages deploy, Drive publish, TPT zip packaging.
