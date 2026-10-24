# Maple Creek Lockdown — 6th Grade Math Escape Room Series — Design Spec

**Date:** 2026-10-04  
**Status:** Plan locked (Maple Creek Lockdown reframe). Builds deferred — one new agent per SKU.  
**Related:** `docs/plans/6th-grade-math-year-series-plan.html`, `docs/plans/6th-grade-math-skus/`

## Stage 1 research note

- **Category:** Grade 6 math digital escape rooms. Competition is MEDIUM for ratios (Scaffolded Math, Google Form bundles, EOY spiral review escapes). Grades 6-8 are underserved vs saturated K-5.
- **Gap:** TPT lists mostly generic EOY review or Forms-based escapes. Differentiator: unit-depth Google Site series, 20 challenges per SKU, hosted self-paced site, print + digital twin — same engine as shipped grades 3-5, extended to 5 rooms.
- **Price:** $8.99 each. Year bundle listing later about $39.99 (about 26% off 6 x $8.99 = $53.94).
- **Seasonality:** Fall ratios and fraction ops. Winter rational numbers. Late winter expressions. Spring geometry. Late spring statistics and test-prep lift for the bundle.
- **Exclude:** No shipped 6th grade math SKU in `PRODUCTS.md` (prior Ratio Station prototype deleted). Do not require live AI or student ChatGPT accounts. Do not teach AI literacy in this series — that is the separate Spark Lab AI literacy line.

## Narrative spine

**Series title (cover/bundle):** Maple Creek Lockdown  
**Antagonist:** A **rogue AI agent** that locked doors, registers, and displays during sixth-grade field trips. Tone is puzzling, not scary.

**Per-SKU beat:** One school activity, one town location, five locked zones (rooms), one exit. The rogue agent appears in brief intro copy and static error-log snippets on the teacher PDF only. No live AI, no chat UI in art, no real AI product branding.

**Separate from AI literacy series:** Maple Creek is a small-town math setting. The Spark Lab AI literacy series uses a lab setting and ISTE/CCSS ELA standards. Do not cross-reference or merge the two lines in listing copy.

## Decisions

| Decision | Choice |
|---|---|
| Lineup | 6 SKUs mapped to CCSS-M domains (RP, NS split, EE, G, SP) |
| Themes | Shared Maple Creek town spine; each SKU is one field-trip location |
| Delivery | `google_site` with `challenge_layout: scene_overlay` |
| Pacing | 5 rooms x 4 challenges, about one class period (20 items) |
| Build order | 1 Mall Lockout, then 02-06 in calendar order |
| Bundle | Listing-only after SKUs ship; no mega-room |
| This phase | Plan artifacts only — no scaffolds until a SKU is named |

## SKU lineup

| # | Title | Focus | Slug | Handoff |
|---|---|---|---|---|
| 1 | Mall Lockout | 6.RP.A | `mall-lockout` | `docs/plans/6th-grade-math-skus/01-mall-lockout.md` |
| 2 | Bakery Batch Lockout | 6.NS.A.1, 6.NS.B | `bakery-batch-lockout` | `docs/plans/6th-grade-math-skus/02-bakery-batch-lockout.md` |
| 3 | Frost Line Lockout | 6.NS.C | `frost-line-lockout` | `docs/plans/6th-grade-math-skus/03-frost-line-lockout.md` |
| 4 | Formula Arcade Lockout | 6.EE | `formula-arcade-lockout` | `docs/plans/6th-grade-math-skus/04-formula-arcade-lockout.md` |
| 5 | Warehouse Space Lockout | 6.G.A | `warehouse-space-lockout` | `docs/plans/6th-grade-math-skus/05-warehouse-space-lockout.md` |
| 6 | Town Survey Lockout | 6.SP | `town-survey-lockout` | `docs/plans/6th-grade-math-skus/06-town-survey-lockout.md` |

## Content rules (all SKUs)

- Exactly 5 rooms x 4 challenges. Choices A-D use 4 distinct code digits. Room `code` is that digit sequence, not the math answer.
- Rooms 1-4 are one-step MC. Room 5 chains items 1-3, then item 4 asks for the four room codes in order.
- Stems use location props (stall tags, oven dials, rink boards). Wrong choices are wrong operations, not "read every choice."
- Rogue-agent mentions at most two sentences per room intro. Never teach AI ethics or link to generative tools.
- Edit only `product_spec.yaml` and `escape_room_content.py` after scaffold.
- Never copy `*.py` between product folders. Scaffold from `~/tpt_product`.
- `pe_strip` is a YAML list. Do not join codes in the spec.
- Listing title pattern: `[Grade] + [skill] + Digital Escape Room | [CCSS code]`, 80 characters or fewer. Story names are cover-only. Set `seo.tpt_listing_title`.
- Sanitize em dashes, smart quotes, ellipsis, and bullets to ASCII before PDF text.
- Shared brand colors: town ink `#1A2F4A`, storefront navy `#1E4D6B`, warm cream `#F4EFE4`. Each SKU adds its own accent.
- Set `challenge_layout: scene_overlay` before the first build. Do not ship the centered card layout.
- Each room needs `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`. Add `scene_prompts.py`. Accept `hero_wide.png`, `scenes/{id}.png`, `room1.png` through `room5.png`, and locked unlock stills before QA.
- Define `colors.room5`. Do not leave the scaffold at four room colors.
- Images: `enabled: true`, `provider: cursor_grok`, `style: flat_educational_hybrid`. Small-town exteriors/interiors. Same prop locked vs repaired per room. The rogue agent may appear as a small kiosk screen with garbled numbers — never as a character portrait. No chat UI, no purple-glow AI aesthetics.

## Independent build protocol

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Read only the assigned handoff under `docs/plans/6th-grade-math-skus/`.
3. From `~/tpt_product`, run `python3 scaffold_new_product.py "<Exact Title>" --grade "6th Grade" --subject "Math"`.
4. In the new folder, set `delivery_format: google_site` and replace every scaffold `TODO`.
5. Generate and accept hero, room1-5, celebration, and final images.
6. `python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build`
7. Deploy the student site only to `rb15297/<slug>/` with `.nojekyll`.
8. Set `google_site_url`, rebuild PDFs and thumbnails, re-QA, verify HTTP 200.
9. Ask before videos, Drive, and the TPT draft. Update `PRODUCTS.md` for this folder only.
10. Do not scaffold other series SKUs.

### Suggested prompt for a new agent

```text
Build the 6th Grade Math escape room using only
~/tpt_product/docs/plans/6th-grade-math-skus/01-mall-lockout.md
and the tpt-escape-room-template skill. Do not build other SKUs.
```
