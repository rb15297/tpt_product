# Agent Handoff — Mall Lockout (6.RP.A)

**Series:** 6th Grade Math Escape Rooms (Maple Creek Lockdown)
**Build this SKU only.** Do not scaffold or build other series products.
**Build this one first.** It is the five-room proof for images and the thumbnail strip.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and the series design spec:
   `~/tpt_product/docs/superpowers/specs/2026-10-04-6th-grade-math-escape-series-design.md`
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Mall Lockout |
| Subtitle | 6th Grade Ratios, Rates, and Percents Escape Room |
| Grade / Subject | 6th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `mall-lockout` |
| `seo.tpt_listing_title` | 6th Grade Ratios Digital Escape Room \| CCSS 6.RP |
| Theme | Maple Creek shopping mall |
| Tagline | Your class field trip to the mall took a wrong turn when a rogue AI agent locked every door. Override each zone to reveal a code. The mall exit opens when the four codes are entered in order. |
| Suggested palette | Ink `#1A2F4A` / navy `#1E4D6B`, accent amber `#E09F3E`, cream `#F4EFE4`, room5 `#C47B2B` |
| Theme icons | FoodCourt · CaseKiosk · SaleSign · BargainBin · MallExit |
| `hero_prompt_extra` | shopping mall interior navy amber food court checkout counter sale sign bargain bin mall exit doors padlock kiosk screen garbled numbers |

Prop: mall exit doors and the checkout counter display. Do not add a second story object or rogue-agent character portrait.

One incident. The class is on a field trip to the mall when a rogue AI agent scrambled the locks on every door. Rooms stay in numbered order. Each room clears one zone. Room 5 opens the mall exit. Use after the ratios and percents unit. Early fall. The listing title stays the SEO line above. The story name is cover-only.

## Standards

**pe_strip (list):**

```yaml
pe_strip:
  - "6.RP"
  - "6.RP.A.1"
  - "6.RP.A.2"
  - "6.RP.A.3"
```

**standards_list:** `6.RP.A.1`, `6.RP.A.2`, `6.RP.A.3`

Standards stay in the teacher PDF and `pe_strip`. They do not appear in hero copy or stems.

## Room outline (5 x 4 challenges)

| Room | Name | Beat | Job |
|---|---|---|---|
| 1 | FoodCourt | Briefing | 3 cookies for every 2 crackers at a snack counter. Item 1 shows the table already started. |
| 2 | CaseKiosk | Scale | Phone-case kiosk in the tech aisle sells at a unit rate. Complete the sales chart row that is missing. |
| 3 | SaleSign | Twist | A store display is at 40% of its restock quota. A later item brings in a dollar discount. |
| 4 | BargainBin | Trap | A mixed bargain bin is part-to-whole. Three choices treat it as part-to-part. |
| 5 | MallExit | Transmission | Four linked items. Item 4 is the four room codes in order. |

Author these four challenges. Rooms 1-4 are one step. Only room 5 chains.

1. FoodCourt: (1) table already shows 2 crackers to 3 cookies and 4 crackers to 6 cookies; how many cookies for 6 crackers? (2) how many cookies fill 8 crackers? (3) how many crackers go with 12 cookies? (4) a tray labeled 9 cookies and 6 crackers; which ratio matches? Wrong choices flip the ratio or add the two counts.
2. CaseKiosk: a phone-case kiosk sells 8 cases in 2 hours. (1) the row for 2 hours is filled in; how many cases in 1 hour? (2) how many cases in 6 hours? (3) how many hours to sell 20 cases? (4) a pop-grip kiosk sells 15 cases in 3 hours; which choice is its unit rate? Wrong choices add the hours, or swap cases and hours.
3. SaleSign: (1) a bar split into 10 equal parts, 4 parts shaded and labeled 8 boxes on the shelf; how many boxes is the full restock? (2) 40% of the restock is 20 boxes; what is the full restock? (3) the restock is 50 boxes; how many boxes is 40%? (4) a $30 purchase is 10% off; what is the price paid?
4. BargainBin: the stem asks how many of an item are in the bin. (1) 3 of every 5 snacks are cookies, 20 snacks. (2) 2 of every 4 items are drink pouches, 16 items. (3) cookies to crackers is 3 to 2; what fraction of the bin is cookies? Correct is 3/5. (4) 1 of every 4 items is a juice box, 24 items. Three choices on each item use the part-to-part ratio, add the parts, or flip the fraction.
5. MallExit, one order: (1) 3 cookies for every 2 crackers, and the order needs 8 crackers; how many cookies? (2) those cookies are packed 3 per bag; how many bags? (3) that bag count is 40% of the store restock; what is the full restock? (4) the override key is the FoodCourt, CaseKiosk, SaleSign, and BargainBin codes in that order. If the student's four codes are not listed, the stem tells them to reopen the room that does not match.

Numbers in room 5 must use the result of the previous item. Do not start a new snack story on item 2.

## Scene state

Same mall exit doors and checkout display in every still. Locked still shows the rogue agent scrambled the prop. Repaired still and unlock video show that zone cleared.

| Room | Locked | Repaired |
|---|---|---|
| FoodCourt | Food court gate locked, snack counter waiting | Gate open toward checkout |
| CaseKiosk | Tech aisle gate locked, sales tablet blank | Gate open, chart showing unit rate pattern |
| SaleSign | Clothing store gate locked, restock bar scrambled on rack | Gate open, restock bar filled on rack display |
| BargainBin | Bargain bin spilled open | Bin packed and labeled |
| MallExit | Mall exit doors locked shut | Doors open onto the parking lot |

Celebration art is the open mall exit with the class heading to the bus. Not a generic cheer.

## Content rules

- Exactly 5 rooms and 4 challenges per room. A-D choices with **4 distinct digits**. Room `code` is the correct digit sequence, not the math answer.
- Rooms 1-4 are one step. Only room 5 is multi-step.
- Room 5 item 4 is not new math. After the codes are chosen, its correct choice text is those four codes in order. Distractors reorder them or change one digit.
- Stems are mall shopping problems. Wrong choices are wrong operations. Do not write "which ratio matches" as the only stem, and do not write "read every answer choice."
- A hard stem may include one station-note sentence. Do not add hint-card levels.
- Rooms stay in numbered order. This SKU stands alone.
- `theme_icons` is `FoodCourt · CaseKiosk · SaleSign · BargainBin · MallExit`.
- Market as **one class period** (20 items).
- Define `colors.room5`. Do not leave the scaffold at four room colors.
- Sanitize fancy Unicode for fpdf2.
- Replace all scaffold `TODO` before QA.
- SEO tags: 6th grade ratios escape room, unit rate, percents, mall escape room, 6.RP, digital escape room.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Mall Lockout" --grade "6th Grade" --subject "Math"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, and images (`cursor_grok`, `flat_educational_hybrid`).
Add `colors.room5`. Add per-room `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`, plus `scene_prompts.py`.
Accept `hero_wide.png`, `scenes/{id}.png`, `room1.png` through `room5.png`, and locked unlock stills before QA. Locked and repaired stills show the same prop. Do not ship the card layout.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/mall-lockout (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/mall-lockout/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
