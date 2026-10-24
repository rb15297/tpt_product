# Agent Handoff — Trail Measure Quest (2.MD length and data)

**Series:** 2nd Grade Math Escape Rooms  
**Build this SKU only.** Do not scaffold or build other series products.

Do not use the name Measure and Angle Breakout. That title is the shipped 4th grade measurement room.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and the series design spec:  
   `~/tpt_product/docs/superpowers/specs/2026-09-27-2nd-grade-math-escape-series-design.md`
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Trail Measure Quest |
| Subtitle | 2nd Grade Length and Data Trail Escape Room |
| Grade / Subject | 2nd Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `trail-measure-quest` |
| `seo.tpt_listing_title` | 2nd Grade Measurement Digital Escape Room \| CCSS 2.MD Length |
| Theme | Nature trail ranger station (Ranger Ridge) |
| Tagline | Ranger Ridge locked the trail markers! Grab ranger tools, compare twin paths, follow mile markers, and chart your hike to escape! |
| Suggested palette | Ink `#243028`, forest `#2F6B4F`, accent blue `#2E6B8A`, cream fills |
| Theme icons | Ruler · Path · Mile marker · Chart |
| `hero_prompt_extra` | nature trail ranger blue forest ruler yardstick measuring tape mile markers twin paths line plot bar graph chart cabin padlock badges |

## Standards

**pe_strip (list):**

```yaml
pe_strip:
  - "2.MD"
  - "2.MD.A.1"
  - "2.MD.A.2"
  - "2.MD.A.3"
  - "2.MD.A.4"
  - "2.MD.B.5"
  - "2.MD.B.6"
  - "2.MD.D.9"
  - "2.MD.D.10"
```

**standards_list:** `2.MD.A.1`, `2.MD.A.2`, `2.MD.A.3`, `2.MD.A.4`, `2.MD.B.5`, `2.MD.B.6`, `2.MD.D.9`, `2.MD.D.10`

Time and money (2.MD.C) belong in Lemonade Stand Quest. Do not add them here.

## Room outline (4 x 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Trailhead Tool Shed | Choose a ruler, yardstick, meter stick, or measuring tape; estimate length (2.MD.A.1, 2.MD.A.3) |
| 2 | Twin Path Bridge | Measure the same object in two units; compare two lengths (2.MD.A.2, 2.MD.A.4) |
| 3 | Mile Marker Meadow | Length word problems; represent lengths on a number line (2.MD.B.5, 2.MD.B.6) |
| 4 | Chart Cabin | Line plots of whole-number lengths; picture graphs and bar graphs with up to four categories (2.MD.D.9, 2.MD.D.10) |

## Content rules

- Exactly 4 challenges per room. A-D choices with **4 distinct digits**. Room `code` is the correct digit sequence, not the math answer.
- Lengths are whole numbers. Line plots use whole-number units.
- Compact stems. Market as a **30-minute** station.
- Sanitize fancy Unicode for fpdf2.
- Replace all scaffold `TODO` before QA.
- SEO tags: 2nd grade measurement escape room, length, ruler, line plot, bar graph, picture graph, 2.MD.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Trail Measure Quest" --grade "2nd Grade" --subject "Math"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, and images (`cursor_grok`, `flat_educational_hybrid`).
Add per-room `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`, plus `scene_prompts.py`.
Accept `hero_wide.png`. For each room, generate one still with `build_room_still_prompt`: a wooden tray in the left two-thirds holds one placeholder, and the right third stays quiet. Generate every `scenes/{id}.png` with that room file as the reference image and `build_tray_edit_prompt`, swapping only the tray object to match the question. Copy `scenes/{n}D.png` onto the unlock stills. Do not copy one still onto every clue. Do not ship the card layout.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/trail-measure-quest (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/trail-measure-quest/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
