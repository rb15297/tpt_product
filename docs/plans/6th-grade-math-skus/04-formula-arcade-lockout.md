# Agent Handoff — Formula Arcade Lockout (6.EE)

**Series:** 6th Grade Math Escape Rooms (Maple Creek Lockdown)
**Build this SKU only.** Do not scaffold or build other series products.

This is one SKU, not a split. Twenty items cover the 6.EE clusters. They do not give equal weight to every sub-skill. Exponents and one-step equations take rooms 1-4. Inequalities and two-variable graphs live in room 5.

Copy the Mall Lockout shape. Do not copy its food court and kiosk items.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and the series design spec:
   `~/tpt_product/docs/superpowers/specs/2026-10-04-6th-grade-math-escape-series-design.md`
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Formula Arcade Lockout |
| Subtitle | 6th Grade Expressions, Equations, and Inequalities Escape Room |
| Grade / Subject | 6th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `formula-arcade-lockout` |
| `seo.tpt_listing_title` | 6th Grade Expressions Digital Escape Room \| CCSS 6.EE |
| Theme | Maple Creek science center arcade wing |
| Tagline | A rogue AI agent scrambled the arcade locks during the science center trip. Override each zone to reveal a code. The exit gate opens when the four codes are entered in order. |
| Suggested palette | Ink `#1A2F4A` / navy `#1E4D6B`, accent violet `#5C4D8A`, cream `#F4EFE4`, room5 `#3E3470` |
| Theme icons | Power · Dial · Plate · Balance · TokenGate |
| `hero_prompt_extra` | science center interactive arcade wing navy violet game dials formula plate balance scale token counter padlock kiosk screen garbled numbers |

Prop: arcade dials and one formula plate. Tokens appear only in room 5, as the reading on that same plate. Do not add a second machine or rogue-agent character portrait.

One incident. The class is locked inside the arcade wing because a rogue AI agent scrambled four zone locks. Use after expressions, equations, inequalities, and two-variable relationships. Late winter. The listing title stays the SEO line above.

## Standards

**pe_strip (list):**

```yaml
pe_strip:
  - "6.EE"
  - "6.EE.A.1"
  - "6.EE.A.2"
  - "6.EE.A.3"
  - "6.EE.A.4"
  - "6.EE.B.5"
  - "6.EE.B.6"
  - "6.EE.B.7"
  - "6.EE.B.8"
  - "6.EE.C.9"
```

**standards_list:** `6.EE.A.1`, `6.EE.A.2`, `6.EE.A.3`, `6.EE.A.4`, `6.EE.B.5`, `6.EE.B.6`, `6.EE.B.7`, `6.EE.B.8`, `6.EE.C.9`

Standards stay in the teacher PDF and `pe_strip`. They do not appear in hero copy or stems.

## Room outline (5 x 4 challenges)

| Room | Name | Beat | Job |
|---|---|---|---|
| 1 | Power | Briefing | Exponents and order of operations. Item 1 shows the power already written as a product. |
| 2 | Dial | Scale | Same dial, a larger input. Translate a situation, then evaluate. |
| 3 | Plate | Twist | A variable term shows up. Equivalent expressions with the distributive property. |
| 4 | Balance | Trap | One-step equations. Three choices use the wrong inverse. |
| 5 | TokenGate | Transmission | One inequality, then tokens per level. Item 4 is the four room codes in order. |

Author these four challenges. Rooms 1-4 are one step. Only room 5 chains. Do not put inequalities or two-variable graphs in rooms 1-4.

1. Power: (1) the plate already shows 2^3 as 2 x 2 x 2; what is the value? (2) value of a larger power, such as 5^2. (3) a numerical expression with an exponent and one other operation. (4) another numerical expression. Wrong choices do the operations in the wrong order or multiply the base by the exponent.
2. Dial: tokens are not in this room. The dial counts game points. (1) the plate shows "4 more than a level" already written as n + 4, and n is 3; what is the reading? (2) write the expression for a new dial rule, such as 2 times a level. (3) evaluate that expression at 5. (4) evaluate it at 8. Wrong choices add when the plate says multiply, or substitute the wrong number.
3. Plate: (1) the plate shows 2(x + 3) already expanded on the first term; which expression matches the whole? (2) expand 3(x + 4). (3) factor 6x + 12. (4) which pair is equivalent? Wrong choices distribute to only one term, or add the factor to both terms.
4. Balance: the stem asks for the dial reading that makes the equation true. Three choices use the wrong inverse. (1) x + 7 = 15. (2) x - 4 = 9. (3) 3x = 12. (4) x / 2 = 6. Wrong choices add when the equation subtracts, multiply when it divides, or combine the two numbers the wrong way.
5. TokenGate, one plate: (1) tokens equal 3 per level; how many tokens at 4 levels? (2) which equation and point match that result? (3) the game stays on while the token count stays under the result from item 1; which number-line graph matches? (4) the override key is the Power, Dial, Plate, and Balance codes in that order.

Item 2 uses the rate from item 1. Item 3 uses the token total from item 1. The inequality graph is a pictured number line the student chooses, not a drawing tool.

## Scene state

Same dials and formula plate in every still. Locked still shows the rogue agent scrambled the prop. Repaired still shows the zone cleared.

| Room | Locked | Repaired |
|---|---|---|
| Power | Dial dark, exponent lamps out | Exponent lamps lit to the value |
| Dial | Needle on zero | Needle on the evaluated reading |
| Plate | Formula plate scratched out | Plate showing the matching expression |
| Balance | Scale tipped | Scale level |
| TokenGate | Exit gate dark | Gate open, token counter on |

Celebration art is the open exit gate and the class leaving the arcade wing. Not a generic cheer.

## Content rules

- Exactly 5 rooms and 4 challenges per room. A-D choices with **4 distinct digits**. Room `code` is the correct digit sequence, not the math answer.
- Rooms 1-4 are one step. Only room 5 is multi-step.
- Room 5 item 4 is not new math. Its correct choice text is the four room codes in order. Distractors reorder them or change one digit. The stem says to reopen the room that does not match.
- Stems are dial and plate problems. The trap room asks for the reading. It does not ask the student to name the mistake.
- A hard stem may include one station-note sentence. Do not add hint-card levels.
- `theme_icons` is `Power · Dial · Plate · Balance · TokenGate`.
- Market as **one class period** (20 items).
- Define `colors.room5`. Do not leave the scaffold at four room colors.
- Sanitize fancy Unicode for fpdf2.
- Replace all scaffold `TODO` before QA.
- SEO tags: 6th grade expressions escape room, equations, inequalities, two variables, 6.EE, digital escape room.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Formula Arcade Lockout" --grade "6th Grade" --subject "Math"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, and images (`cursor_grok`, `flat_educational_hybrid`).
Add `colors.room5`. Add per-room `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`, plus `scene_prompts.py`.
Accept `hero_wide.png`, `scenes/{id}.png`, `room1.png` through `room5.png`, and locked unlock stills before QA. Locked and repaired stills show the same prop. Do not ship the card layout.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/formula-arcade-lockout (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/formula-arcade-lockout/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
