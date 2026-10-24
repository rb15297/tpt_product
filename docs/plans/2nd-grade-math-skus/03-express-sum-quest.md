# Agent Handoff — Express Sum Quest (2.NBT.B)

**Status: Shipped** — `~/tpt_product44` · Pages https://rb15297.github.io/express-sum-quest/ · Drive https://drive.google.com/drive/folders/1zZgz3a-OLji76a_kVIiGg4HZJGGFjelg · Unlock videos live · Complete 2026-10-12

**Series:** 2nd Grade Math Escape Rooms  
Reference only — do not rebuild unless the human asks for a refresh.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and the series design spec:  
   `~/tpt_product/docs/superpowers/specs/2026-09-27-2nd-grade-math-escape-series-design.md`
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Express Sum Quest |
| Subtitle | 2nd Grade Add and Subtract Express Escape Room |
| Grade / Subject | 2nd Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `express-sum-quest` |
| `seo.tpt_listing_title` | 2nd Grade Add Subtract Digital Escape Room \| CCSS 2.NBT Within 1000 |
| Theme | Number express train (Engine 1000) |
| Tagline | Engine 1000 locked the route tickets! Load cargo cars, cross the express line, clear the signal tower, and pick the right track to escape! |
| Suggested palette | Ink `#243028`, forest `#2F6B4F`, accent clay `#B85C38`, cream fills |
| Theme icons | Train · Cargo · Express · Signal |
| `hero_prompt_extra` | number express train clay forest cargo cars station platform signal tower route map tickets padlock badges |

## Standards

**pe_strip (list):**

```yaml
pe_strip:
  - "2.NBT"
  - "2.NBT.B.5"
  - "2.NBT.B.6"
  - "2.NBT.B.7"
  - "2.NBT.B.8"
  - "2.NBT.B.9"
```

**standards_list:** `2.NBT.B.5`, `2.NBT.B.6`, `2.NBT.B.7`, `2.NBT.B.8`, `2.NBT.B.9`

## Room outline (4 x 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Local Stop Platform | Add and subtract within 100 (2.NBT.B.5) |
| 2 | Cargo Car Coupler | Add up to four two-digit numbers (2.NBT.B.6) |
| 3 | Express Line Crossing | Add and subtract within 1000, composing or decomposing tens and hundreds (2.NBT.B.7) |
| 4 | Signal Tower Ten | Mentally add or subtract 10 or 100, and pick the strategy that matches (2.NBT.B.8, 2.NBT.B.9) |

## Content rules

- Exactly 4 challenges per room. A-D choices with **4 distinct digits**. Room `code` is the correct digit sequence, not the math answer.
- Room 4 strategy items are multiple choice. Do not ask for an open explanation.
- Compact stems. Market as a **30-minute** station.
- Sanitize fancy Unicode for fpdf2.
- Replace all scaffold `TODO` before QA.
- SEO tags: 2nd grade addition subtraction escape room, within 1000, regrouping, four two-digit numbers, 2.NBT.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Express Sum Quest" --grade "2nd Grade" --subject "Math"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, and images (`cursor_grok`, `flat_educational_hybrid`).
Add per-room `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`, plus `scene_prompts.py`.
Accept `hero_wide.png`. For each room, generate one still with `build_room_still_prompt`: a wooden tray in the left two-thirds holds one placeholder, and the right third stays quiet. Generate every `scenes/{id}.png` with that room file as the reference image and `build_tray_edit_prompt`, swapping only the tray object to match the question. Copy `scenes/{n}D.png` onto the unlock stills. Do not copy one still onto every clue. Do not ship the card layout. Shipped Express Sum art used a full prompt per clue; do not repeat that.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/express-sum-quest (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/express-sum-quest/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Unlock videos, Drive publish, and listing workflow complete (shipped 2026-10-12).
