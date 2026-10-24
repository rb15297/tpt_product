# Agent Handoff — Pizza Party Quest (2.G)

**Series:** 2nd Grade Math Escape Rooms  
**Build this SKU only.** Do not scaffold or build other series products.

This is **not** a fractions product. Grade 3 already ships Fraction Number Line Escape. Do not use the word "fractions" in the title, tagline, listing, or tags. Do not use fraction notation such as 1/2. Say halves, thirds, and fourths.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and the series design spec:  
   `~/tpt_product/docs/superpowers/specs/2026-09-27-2nd-grade-math-escape-series-design.md`
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Pizza Party Quest |
| Subtitle | 2nd Grade Shapes and Equal Shares Pizza Party Escape Room |
| Grade / Subject | 2nd Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `pizza-party-quest` |
| `seo.tpt_listing_title` | 2nd Grade Shapes Digital Escape Room \| CCSS 2.G Equal Shares |
| Theme | Mario's Pizza Party kitchen |
| Tagline | Mario's Pizza Party locked the oven! Name topping shapes, pick the right slice design, count the topping grid, and share fair slices to escape! |
| Suggested palette | Ink `#243028`, forest `#2F6B4F`, accent berry `#7A4E6A`, cream fills |
| Theme icons | Triangle · Cube · Grid · Slices |
| `hero_prompt_extra` | pizza party kitchen berry forest triangles quadrilaterals topping shapes slice grid oven halves thirds fourths fair slices padlock |

## Standards

**pe_strip (list):**

```yaml
pe_strip:
  - "2.G"
  - "2.G.A.1"
  - "2.G.A.2"
  - "2.G.A.3"
```

**standards_list:** `2.G.A.1`, `2.G.A.2`, `2.G.A.3`

## Room outline (4 x 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Topping Shape Station | Recognize triangles, quadrilaterals, pentagons, hexagons, and cubes by attributes (2.G.A.1) |
| 2 | Slice Design Kitchen | Choose the shape that has a given number of angles or equal faces (2.G.A.1) |
| 3 | Topping Grid Oven | Partition a rectangle into rows and columns of same-size squares and count them (2.G.A.2) |
| 4 | Fair Slice Table | Halves, thirds, and fourths of circles and rectangles; equal shares of identical wholes need not have the same shape (2.G.A.3) |

## Content rules

- Exactly 4 challenges per room. A-D choices with **4 distinct digits**. Room `code` is the correct digit sequence, not the math answer.
- Room 2 is multiple choice about a described shape. Students do not need a drawing tool.
- Equal shares use the words half, third, and fourth only.
- Compact stems. Market as a **30-minute** station.
- Sanitize fancy Unicode for fpdf2.
- Replace all scaffold `TODO` before QA.
- SEO tags: 2nd grade shapes escape room, geometry, halves thirds fourths, equal shares, 2.G.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Pizza Party Quest" --grade "2nd Grade" --subject "Math"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, and images (`cursor_grok`, `flat_educational_hybrid`).
Add per-room `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`, plus `scene_prompts.py`.
Accept `hero_wide.png`. For each room, generate one still with `build_room_still_prompt`: a wooden tray in the left two-thirds holds one placeholder, and the right third stays quiet. Generate every `scenes/{id}.png` with that room file as the reference image and `build_tray_edit_prompt`, swapping only the tray object to match the question. Copy `scenes/{n}D.png` onto the unlock stills. Do not copy one still onto every clue. Do not ship the card layout.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/pizza-party-quest (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/pizza-party-quest/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
