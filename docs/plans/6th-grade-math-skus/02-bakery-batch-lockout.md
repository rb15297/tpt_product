# Agent Handoff — Bakery Batch Lockout (6.NS.A.1, 6.NS.B)

**Series:** 6th Grade Math Escape Rooms (Maple Creek Lockdown)
**Build this SKU only.** Do not scaffold or build other series products.

Copy the Mall Lockout shape. Do not copy its food court and kiosk items.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and the series design spec:
   `~/tpt_product/docs/superpowers/specs/2026-10-04-6th-grade-math-escape-series-design.md`
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Bakery Batch Lockout |
| Subtitle | 6th Grade Fraction Division and Decimal Operations Escape Room |
| Grade / Subject | 6th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `bakery-batch-lockout` |
| `seo.tpt_listing_title` | 6th Grade Fraction Operations Digital Escape Room \| 6.NS |
| Theme | Maple Creek community bakery |
| Tagline | A rogue AI agent scrambled the bakery locks during the culinary arts visit. Override each zone to reveal a code. The oven door opens when the four codes are entered in order. |
| Suggested palette | Ink `#1A2F4A` / navy `#1E4D6B`, accent copper `#C45C26`, cream `#F4EFE4`, room5 `#8C3D18` |
| Theme icons | Scoop · Batch · PriceTag · SplitTray · OvenDoor |
| `hero_prompt_extra` | small town community bakery navy copper batter bowls scoop marks price tag tray split oven door padlock kiosk screen garbled numbers |

Prop: batter bowls and the scoop marks on them. Do not add a second story object or rogue-agent character portrait.

One incident. The class is locked inside the bakery because a rogue AI agent scrambled four zone locks. Use after fraction division, GCF/LCM, and decimal operations. Mid-fall. The listing title stays the SEO line above.

## Standards

**pe_strip (list):**

```yaml
pe_strip:
  - "6.NS"
  - "6.NS.A.1"
  - "6.NS.B.2"
  - "6.NS.B.3"
  - "6.NS.B.4"
```

**standards_list:** `6.NS.A.1`, `6.NS.B.2`, `6.NS.B.3`, `6.NS.B.4`

Standards stay in the teacher PDF and `pe_strip`. They do not appear in hero copy or stems.

## Room outline (5 x 4 challenges)

| Room | Name | Beat | Job |
|---|---|---|---|
| 1 | Scoop | Briefing | How many 1/4-cup scoops fit in a bowl. Item 1 shows two scoops already marked. |
| 2 | Batch | Scale | Same batter, a bigger or smaller batch. Fraction and mixed-number division, one step. |
| 3 | PriceTag | Twist | The second unit is money. Decimal cost of a scoop or a batch. |
| 4 | SplitTray | Trap | Kit splits and quotient traps. Three choices are the classic wrong move. |
| 5 | OvenDoor | Transmission | Four linked items on one batch. Item 4 is the four room codes in order. |

Author these four challenges. Rooms 1-4 are one step. Only room 5 chains.

1. Scoop: (1) the bowl shows two 1/4-cup marks already filled inside 1/2 cup; how many 1/4-cups fit in 1/2? (2) how many 1/4-cups fit in 3/2? (3) write the matching division equation for that bowl. (4) a second bowl asks how many 1/3-cups fit in 2 cups. Wrong choices count the marks without dividing, or multiply the fractions.
2. Batch: same batter recipe, scaled. (1) a 3/2-cup batch is already shown as three 1/2 cups; how many 1/2-cup batches is a 3-cup order? (2) divide a mixed number by a fraction to fill a larger batch. (3) divide a fraction by a whole number to fill a smaller batch. (4) how many 2/3-cup scoops fit in 4 cups? One step each. Save the "flip the wrong fraction" traps for SplitTray.
3. PriceTag: (1) a scoop costs $0.40 and the tag already shows two scoops at $0.80; what do 5 scoops cost? (2) multi-digit division: 156 ounces of batter packed 12 ounces per tray. (3) add or subtract decimal prices of two batches. (4) multiply a decimal price by a whole number of trays. Wrong choices drop a decimal place or add the price to the count.
4. SplitTray: the stem asks for the kit count or the quotient. Three choices are the classic wrong move. (1) GCF of 12 trays and 18 stamps; wrong choices add them, multiply them, or use a common factor that is not greatest. (2) LCM of two restock cycles, 4 hours and 6 hours. (3) a fraction quotient where the wrong choices multiply without flipping or flip the wrong fraction. (4) a mixed-number quotient with the same three wrong moves.
5. OvenDoor, one batch: (1) how many 1/4-cup scoops fit in 3/2 cups? (2) that scoop count is packed into trays of 2 scoops; how many trays? (3) each tray costs $0.75; what is the decimal cost of those trays? (4) the override key is the Scoop, Batch, PriceTag, and SplitTray codes in that order.

Item 2 must use the number from item 1. Item 3 must use the number from item 2. Keep the arithmetic friendly (6 scoops, 3 trays, $2.25).

## Scene state

Same bowls and scoop marks in every still. Locked still shows the rogue agent scrambled the prop. Repaired still shows the zone cleared.

| Room | Locked | Repaired |
|---|---|---|
| Scoop | Scoop marks missing on the bowl | Marks filled to the right count |
| Batch | Large batch bowl empty | Bowl filled to the scaled line |
| PriceTag | Price tag blank | Price tag showing the cost |
| SplitTray | Trays uneven on the counter | Trays split into even kits |
| OvenDoor | Oven door clamped shut | Door open with finished loaves |

Celebration art is the open oven door and the class heading to the bus. Not a generic cheer.

## Content rules

- Exactly 5 rooms and 4 challenges per room. A-D choices with **4 distinct digits**. Room `code` is the correct digit sequence, not the math answer.
- Rooms 1-4 are one step. Only room 5 is multi-step.
- Room 5 item 4 is not new math. Its correct choice text is the four room codes in order. Distractors reorder them or change one digit. The stem says to reopen the room that does not match.
- Stems are batter-and-bowl problems. The trap room asks for the quotient or the kit count. It does not ask the student to name the mistake.
- A hard stem may include one station-note sentence. Do not add hint-card levels.
- Students pick a model or a quotient from A-D. They do not need a drawing tool.
- `theme_icons` is `Scoop · Batch · PriceTag · SplitTray · OvenDoor`.
- Market as **one class period** (20 items).
- Define `colors.room5`. Do not leave the scaffold at four room colors.
- Sanitize fancy Unicode for fpdf2.
- Replace all scaffold `TODO` before QA.
- SEO tags: 6th grade fraction division escape room, GCF LCM, decimal operations, 6.NS, digital escape room.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Bakery Batch Lockout" --grade "6th Grade" --subject "Math"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, and images (`cursor_grok`, `flat_educational_hybrid`).
Add `colors.room5`. Add per-room `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`, plus `scene_prompts.py`.
Accept `hero_wide.png`, `scenes/{id}.png`, `room1.png` through `room5.png`, and locked unlock stills before QA. Locked and repaired stills show the same prop. Do not ship the card layout.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/bakery-batch-lockout (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/bakery-batch-lockout/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
