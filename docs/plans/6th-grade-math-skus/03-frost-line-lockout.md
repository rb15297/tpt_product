# Agent Handoff — Frost Line Lockout (6.NS.C)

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
| Title | Frost Line Lockout |
| Subtitle | 6th Grade Rational Numbers and Coordinate Plane Escape Room |
| Grade / Subject | 6th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `frost-line-lockout` |
| `seo.tpt_listing_title` | 6th Grade Rational Numbers Digital Escape Room \| 6.NS.C |
| Theme | Maple Creek ice arena and bay exhibit |
| Tagline | A rogue AI agent scrambled the arena locks during the winter STEM outing. Override each zone to reveal a code. The exit hatch opens when the four codes are entered in order. |
| Suggested palette | Ink `#1A2F4A` / navy `#1E4D6B`, accent ice `#3D7EA6`, cream `#F4EFE4`, room5 `#1F4E6B` |
| Theme icons | Gauge · Drop · Map · Drift · Hatch |
| `hero_prompt_extra` | small town ice arena bay exhibit navy ice depth gauge rink board number line padlock kiosk screen garbled numbers |

Prop: one rink depth gauge and the bay map behind it. Temperature and account balances are readings on that gauge, not a second story.

One incident. The class is locked inside the ice arena during the winter STEM outing because a rogue AI agent scrambled four zone locks. Use after rational numbers and the coordinate plane. Winter. The listing title stays the SEO line above.

## Standards

**pe_strip (list):**

```yaml
pe_strip:
  - "6.NS"
  - "6.NS.C.5"
  - "6.NS.C.6"
  - "6.NS.C.7"
  - "6.NS.C.8"
```

**standards_list:** `6.NS.C.5`, `6.NS.C.6`, `6.NS.C.7`, `6.NS.C.8`

Standards stay in the teacher PDF and `pe_strip`. They do not appear in hero copy or stems.

## Room outline (5 x 4 challenges)

| Room | Name | Beat | Job |
|---|---|---|---|
| 1 | Gauge | Briefing | Place a reading and its opposite on the number line. Item 1 is already marked. |
| 2 | Drop | Scale | The same gauge, a deeper or higher reading. Compare and order. |
| 3 | Map | Twist | The bay map is the second view. Plot, reflect, and find a same-line distance. |
| 4 | Drift | Trap | Absolute value in context. Three choices drop the meaning. |
| 5 | Hatch | Transmission | A route that uses the earlier readings. Item 4 is the four room codes in order. |

Author these four challenges. Rooms 1-4 are one step. Only room 5 chains.

1. Gauge: (1) the line shows 0 and -4 already marked; what is the opposite of -4? (2) place -7 on the line. (3) place -1/2 or -0.5. (4) a point and its opposite. Wrong choices put the opposite on the same side of 0, or swap the fraction with a whole number.
2. Drop: (1) the gauge shows -2 marked; which reading is deeper, -2 or -5? (2) order -3, 1, -1.5 from deepest to highest. (3) compare -0.5 and -1/4. (4) which reading is closest to the surface? Wrong choices treat a "larger" numeral as higher when it is negative.
3. Map: students pick the point, reflection, or distance. They do not plot by hand. (1) the map marks (2, 1); which description matches that quadrant? (2) reflect a marked point across the x-axis. (3) distance between two points on the same horizontal line. (4) distance between two points on the same vertical line, including a negative coordinate.
4. Drift: the stem asks what the reading means. Three choices make the number positive and drop the context. (1) a probe at -30 feet; how many feet below the surface? (2) an account at -12 dollars; which statement describes the debt? (3) the rink was -4 degrees and is now 3 degrees; what was the change? (4) a second depth, -8 feet versus a rise of 8 feet; which is below the surface?
5. Hatch, one route: (1) the probe starts at (2, -3); what is the y-coordinate? (2) it moves to a point 4 units to the right on that same horizontal line; what is the new ordered pair? (3) how far is that move? (4) the override key is the Gauge, Drop, Map, and Drift codes in that order.

Item 2 uses the point from item 1. Item 3 uses the move from item 2.

## Scene state

Same gauge and bay map in every still. Locked still shows the rogue agent scrambled the prop. Repaired still shows the zone cleared.

| Room | Locked | Repaired |
|---|---|---|
| Gauge | Needle stuck above zero while the bay is dark below | Needle on the marked reading |
| Drop | Gauge glass cracked, two readings crossed | Readings in order on the gauge |
| Map | Bay map grid blank | Route point plotted on the map |
| Drift | Gauge showing a positive reading for a depth | Gauge showing the signed reading |
| Hatch | Exit hatch shut | Hatch open onto the rink |

Celebration art is the open hatch and the class on the rink side. Not a generic cheer.

## Content rules

- Exactly 5 rooms and 4 challenges per room. A-D choices with **4 distinct digits**. Room `code` is the correct digit sequence, not the math answer.
- Rooms 1-4 are one step. Only room 5 is multi-step.
- Room 5 item 4 is not new math. Its correct choice text is the four room codes in order. Distractors reorder them or change one digit. The stem says to reopen the room that does not match.
- Stems are gauge and map problems. The trap room asks for the meaning of the reading. It does not ask the student to name the mistake.
- A hard stem may include one station-note sentence. Do not add hint-card levels.
- `theme_icons` is `Gauge · Drop · Map · Drift · Hatch`.
- Market as **one class period** (20 items).
- Define `colors.room5`. Do not leave the scaffold at four room colors.
- Sanitize fancy Unicode for fpdf2.
- Replace all scaffold `TODO` before QA.
- SEO tags: 6th grade rational numbers escape room, absolute value, coordinate plane, 6.NS.C, digital escape room.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Frost Line Lockout" --grade "6th Grade" --subject "Math"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, and images (`cursor_grok`, `flat_educational_hybrid`).
Add `colors.room5`. Add per-room `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`, plus `scene_prompts.py`.
Accept `hero_wide.png`, `scenes/{id}.png`, `room1.png` through `room5.png`, and locked unlock stills before QA. Locked and repaired stills show the same prop. Do not ship the card layout.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/frost-line-lockout (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/frost-line-lockout/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
