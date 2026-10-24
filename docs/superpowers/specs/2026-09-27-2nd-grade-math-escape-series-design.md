# 2nd Grade Math Escape Room Series — Design Spec

**Date:** 2026-09-27  
**Status:** Plan locked (Approve in chat 2026-09-27). Builds deferred — one new agent per SKU.  
**Related:** `docs/plans/2nd-grade-math-year-series-plan.html`, `docs/plans/2nd-grade-math-skus/`

## Stage 1 research note

- **Category:** Grade 2 math digital escape rooms. Competition is HIGH (MagiCore 14-room bundle, Cracking the Classroom Code seasonal bundle, 4-domain Google Form bundles).
- **Gap:** Those listings are short mixed-review rooms. Differentiator: unit-depth Google Site series, 16 challenges, about 30 minutes, same line as shipped grades 3-5.
- **Price:** $8.99 each. Year bundle listing later about $39.99 (about 26% off 6 x $8.99 = $53.94).
- **Seasonality:** Fall OA and place value. Winter operations and time/money. Late winter length and data. Spring geometry. Test-prep season lifts the bundle.
- **Exclude:** No 2nd grade math SKU exists in `PRODUCTS.md`. Do not title the geometry SKU as fractions (grade 3 already owns that). Do not reuse the 4th grade name Measure and Angle Breakout.

## Decisions

| Decision | Choice |
|---|---|
| Lineup | Option A: 6 SKUs (NBT split, MD split into length/data vs time/money) |
| Themes | Independent per SKU |
| Delivery | `google_site` with `challenge_layout: scene_overlay` (full-bleed still and frosted pane, not the card layout) |
| Pacing | 4 rooms x 4 challenges, about 30 minutes |
| Build order | 1 Camp Sum Quest, 2 Block Tower Quest, 3 Express Sum Quest, 5 Lemonade Stand, 4 Trail Measure Quest, 6 Pizza Party |
| Bundle | Listing-only after SKUs ship; no mega-room |
| This phase | Plan artifacts only — no scaffolds until a SKU is named |

## SKU lineup

| # | Title | Focus | Slug | Handoff |
|---|---|---|---|---|
| 1 | Camp Sum Quest | 2.OA | `camp-sum-quest` | `docs/plans/2nd-grade-math-skus/01-camp-sum-quest.md` |
| 2 | Block Tower Quest | 2.NBT.A | `block-tower-quest` | `docs/plans/2nd-grade-math-skus/02-block-tower-quest.md` |
| 3 | Express Sum Quest | 2.NBT.B | `express-sum-quest` | `docs/plans/2nd-grade-math-skus/03-express-sum-quest.md` |
| 4 | Trail Measure Quest | 2.MD.A / B / D | `trail-measure-quest` | `docs/plans/2nd-grade-math-skus/04-trail-measure-quest.md` |
| 5 | Lemonade Stand Quest | 2.MD.C | `lemonade-stand-quest` | `docs/plans/2nd-grade-math-skus/05-lemonade-stand-quest.md` |
| 6 | Pizza Party Quest | 2.G | `pizza-party-quest` | `docs/plans/2nd-grade-math-skus/06-pizza-party-quest.md` |

## Content rules (all SKUs)

- Exactly 4 rooms x 4 challenges. Choices A-D use 4 distinct code digits. Room `code` is that digit sequence, not the math answer.
- Compact stems so 16 items fit about 30 minutes. Market as a 30-minute station.
- Stay inside the standard's number range: within 20, within 100, or within 1000.
- Edit only `product_spec.yaml` and `escape_room_content.py` after scaffold.
- Never copy `*.py` between product folders. Scaffold from `~/tpt_product`.
- `pe_strip` is a YAML list. Do not join codes in the spec.
- Listing title pattern: `[Grade] + [skill] + Digital Escape Room | [CCSS code] [hook]`, 80 characters or fewer. Story names are cover-only. Set `seo.tpt_listing_title`.
- Teacher guide may note a Grade 2 TEKS / B.E.S.T. / SOL topic crosswalk. Do not put those codes in `pe_strip`.
- Sanitize em dashes, smart quotes, ellipsis, and bullets to ASCII before PDF text.
- Shared brand colors: ink `#243028`, forest `#2F6B4F`, cream `#F4EFE4`. Each SKU adds its own accent.
- Set `challenge_layout: scene_overlay` before the first build. Do not ship the centered card layout.
- Each room needs `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`. Add `scene_prompts.py`. Accept `hero_wide.png`, `scenes/{id}.png`, and locked unlock stills before QA.
- Clue art: one establishing still per room (`build_room_still_prompt`) with a wooden tray holding one placeholder. Each clue is `build_tray_edit_prompt` with that still as the reference image. Only the tray object changes, and it matches the question. No counts, no restated scene. The question pane holds the numbers. Do not copy one still onto every clue.
- Images: `enabled: true`, `provider: cursor_grok`, `style: flat_educational_hybrid`. No text, logos, or UI in the art.

## Independent build protocol

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Read only the assigned handoff under `docs/plans/2nd-grade-math-skus/`.
3. From `~/tpt_product`, run `python3 scaffold_new_product.py "<Exact Title>" --grade "2nd Grade" --subject "Math"`.
4. In the new folder, set `delivery_format: google_site` and replace every scaffold `TODO`.
5. Generate and accept hero, room1-4, celebration, and final images. Copy each room still onto that room's challenge ids.
6. `python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build`
7. Deploy the student site only to `rb15297/<slug>/` with `.nojekyll`.
8. Set `google_site_url`, rebuild PDFs and thumbnails, re-QA, verify HTTP 200.
9. Ask before videos, Drive, and the TPT draft. Update `PRODUCTS.md` for this folder only.
10. Do not scaffold other series SKUs.

### Suggested prompt for a new agent

```text
Build the 2nd Grade Math escape room using only
~/tpt_product/docs/plans/2nd-grade-math-skus/01-camp-sum-quest.md
and the tpt-escape-room-template skill. Do not build other SKUs.
```
