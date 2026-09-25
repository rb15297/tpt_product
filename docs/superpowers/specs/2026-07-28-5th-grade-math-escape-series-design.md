# 5th Grade Math Escape Room Series — Design Spec

**Date:** 2026-07-28  
**Status:** Plan locked (Approve in chat 2026-07-28). Builds deferred — one new agent per SKU.  
**Related:** `docs/plans/5th-grade-math-year-series-plan.html`, `docs/plans/5th-grade-math-skus/`

## Stage 1 research note

- **Category:** Grade 5 math digital escape rooms — HIGH competition on TPT; buyers still pay for no-prep, click-and-assign, standards-tagged units.
- **Gap vs typical listings:** Many single “mixed review” escapes. Differentiator: **unit-depth Google Site series** aligned to CCSS-M, with **NBT split** (place value/decimals vs operations) and **NF split** (add/subtract vs multiply/divide) — major work of Grade 5.
- **Parity:** Mirrors shipped 3rd / 4th Grade Math lines, marketed as **~30 minutes** (4×4 = 16 MC).
- **Price:** $8.99 each; year bundle listing later ~$46.99 (~25% off 7×$8.99).
- **Seasonality:** Fall OA/NBT.A; winter NBT.B/NF.A; spring NF.B/MD; late spring G; EOY/test-prep lifts all SKUs.
- **Exclude:** Do not re-ship any title already in `PRODUCTS.md`. No 5th Grade Math SKUs exist yet (5th NGSS science series is separate).

## Decisions

| Decision | Choice |
|---|---|
| SKU count | 7 (NBT split: 5.NBT.A vs 5.NBT.B; NF split: 5.NF.A vs 5.NF.B) |
| Themes | Independent per SKU |
| Delivery | `google_site` |
| Pacing | 4×4 = 16 MC challenges, ~30 minutes |
| Build order | None required — independent agent builds |
| Bundle | Listing-only after SKUs ship; no mega-room |
| This phase | Plan artifacts only — no scaffolds |

## SKU lineup

| # | Title | Focus | Slug | Handoff |
|---|---|---|---|---|
| 1 | Expression Code Lockdown | 5.OA | `expression-code-lockdown` | `docs/plans/5th-grade-math-skus/01-expression-code-lockdown.md` |
| 2 | Decimal Place Power Plant | 5.NBT.A | `decimal-place-power-plant` | `docs/plans/5th-grade-math-skus/02-decimal-place-power-plant.md` |
| 3 | Decimal Ops Breakout | 5.NBT.B | `decimal-ops-breakout` | `docs/plans/5th-grade-math-skus/03-decimal-ops-breakout.md` |
| 4 | Fraction Sum Escape | 5.NF.A | `fraction-sum-escape` | `docs/plans/5th-grade-math-skus/04-fraction-sum-escape.md` |
| 5 | Fraction Factor Factory | 5.NF.B | `fraction-factor-factory` | `docs/plans/5th-grade-math-skus/05-fraction-factor-factory.md` |
| 6 | Volume Measure Vault | 5.MD | `volume-measure-vault` | `docs/plans/5th-grade-math-skus/06-volume-measure-vault.md` |
| 7 | Coordinate Shape Lock | 5.G | `coordinate-shape-lock` | `docs/plans/5th-grade-math-skus/07-coordinate-shape-lock.md` |

## Content rules (all SKUs)

- Exactly 4 rooms × 4 challenges; choices A–D with 4 distinct digits; room `code` = correct-answer digit sequence.
- Compact multi-step stems (one screen) so 16 items fit ~30 minutes.
- NF denominators limited to 2, 3, 4, 5, 6, 8, 10, 12 (and 100 only when tying to decimals if needed).
- Decimals: to thousandths for 5.NBT.A; operations to hundredths for 5.NBT.B.7.
- Division (5.NBT.B.6): up to 4-digit dividends ÷ 2-digit divisors.
- Volume: right rectangular prisms; unit cubes; V = l × w × h and V = b × h; additive composite solids (5.MD.C).
- Edit only `product_spec.yaml` + `escape_room_content.py` after scaffold.
- Never copy `*.py` between product folders — always scaffold from `~/tpt_product`.
- Topic-first titles; tag CCSS in `pe_strip`; teacher guide may note TEKS / B.E.S.T. / SOL topic overlap (no fake codes).

## Independent build protocol (for a cold agent)

Use when the human opens a **new chat** and points at one handoff file.

1. Read `MEMORY.md`, `PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Read **only** the assigned handoff under `docs/plans/5th-grade-math-skus/`.
3. From `~/tpt_product`:
   ```bash
   python3 scaffold_new_product.py "<Exact Title>" --grade "5th Grade" --subject "Math"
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
Build the 5th Grade Math escape room using only
~/tpt_product/docs/plans/5th-grade-math-skus/0N-<slug>.md
and the tpt-escape-room-template skill. Do not build other SKUs.
```

## Out of scope for the planning phase

Scaffolding, challenge banks, image gen, Pages deploy, Drive publish, TPT zip packaging.
