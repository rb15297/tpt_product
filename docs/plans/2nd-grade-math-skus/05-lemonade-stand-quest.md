# Agent Handoff — Lemonade Stand Quest (2.MD.C)

**Series:** 2nd Grade Math Escape Rooms  
**Build this SKU only.** Do not scaffold or build other series products.

Preferred build slot is after Express Sum Quest and before Trail Measure Quest.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and the series design spec:  
   `~/tpt_product/docs/superpowers/specs/2026-09-27-2nd-grade-math-escape-series-design.md`
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Lemonade Stand Quest |
| Subtitle | 2nd Grade Time and Money Lemonade Stand Escape Room |
| Grade / Subject | 2nd Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `lemonade-stand-quest` |
| `seo.tpt_listing_title` | 2nd Grade Telling Time Digital Escape Room \| CCSS 2.MD Money |
| Theme | Sunny Sip summer lemonade stand |
| Tagline | Sunny Sip Stand locked the till! Read the stand schedule, pick morning or afternoon hours, count the tip jar, and make change for thirsty customers to escape! |
| Suggested palette | Ink `#243028`, forest `#2F6B4F`, accent gold `#A6842A`, cream fills |
| Theme icons | Clock · Sun · Jar · Dollar |
| `hero_prompt_extra` | sunny lemonade stand summer gold forest analog clock five minutes tip jar coins sunny booth morning afternoon thirsty customers padlock |

## Standards

**pe_strip (list):**

```yaml
pe_strip:
  - "2.MD"
  - "2.MD.C.7"
  - "2.MD.C.8"
```

**standards_list:** `2.MD.C.7`, `2.MD.C.8`

Do not pull length, line plots, or bar graphs into this SKU.

## Room outline (4 x 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Stand Schedule Stop | Tell and write time to the nearest five minutes (2.MD.C.7) |
| 2 | Sunny Side Booth | Choose a.m. or p.m. from a short context (2.MD.C.7) |
| 3 | Tip Jar Counter | Count dollars, quarters, dimes, nickels, and pennies (2.MD.C.8) |
| 4 | Customer Checkout Lane | Money word problems using dollar and cent symbols (2.MD.C.8) |

If room 2 feels thin while authoring, fold a.m./p.m. into room 1 and use room 2 for more coin combinations. Keep all 16 items on time and money.

## Content rules

- Exactly 4 challenges per room. A-D choices with **4 distinct digits**. Room `code` is the correct digit sequence, not the math answer.
- Clocks are analog, to the nearest five minutes. Money uses bills and the five coin types only.
- Compact stems. Market as a **30-minute** station.
- Sanitize fancy Unicode for fpdf2. Write "cent" or "cents" in PDF text if the cent symbol will not render.
- Replace all scaffold `TODO` before QA.
- SEO tags: 2nd grade telling time escape room, time to five minutes, money word problems, coins, 2.MD.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Lemonade Stand Quest" --grade "2nd Grade" --subject "Math"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, and images (`cursor_grok`, `flat_educational_hybrid`).
Add per-room `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`, plus `scene_prompts.py`.
Accept `hero_wide.png`. For each room, generate one still with `build_room_still_prompt`: a wooden tray in the left two-thirds holds one placeholder, and the right third stays quiet. Generate every `scenes/{id}.png` with that room file as the reference image and `build_tray_edit_prompt`, swapping only the tray object to match the question. Copy `scenes/{n}D.png` onto the unlock stills. Do not copy one still onto every clue. Do not ship the card layout.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/lemonade-stand-quest (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/lemonade-stand-quest/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
