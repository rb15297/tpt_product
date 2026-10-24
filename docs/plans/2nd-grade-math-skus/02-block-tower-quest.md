# Agent Handoff — Block Tower Quest (2.NBT.A)

**Status: Shipped** — `~/tpt_product42` · Pages https://rb15297.github.io/block-tower-quest/ · Drive https://drive.google.com/drive/folders/1i9sfy1Nq-9QEGb0gGEvIbtWZFP3paVQg · TPT listing live (2026-10-04)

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
| Title | Block Tower Quest |
| Subtitle | 2nd Grade Place Value Escape Room |
| Grade / Subject | 2nd Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `block-tower-quest` |
| `seo.tpt_listing_title` | 2nd Grade Place Value Digital Escape Room \| CCSS 2.NBT Hundreds |
| Theme | Block tower fort (Block Builder Fort). Playful base-ten block adventure — cover must NOT match the 3rd grade Place Value Power Plant industrial art |
| Tagline | Block Builder Fort locked the tower keys! Bundle blocks, climb the skip-count stairway, spell numbers in the loft, and compare heights at the gate to escape! |
| Suggested palette | Ink `#243028`, forest `#2F6B4F`, accent brick `#B85C38`, cream fills |
| Theme icons | Block bundle · Skip steps · Expand · Compare |
| `hero_prompt_extra` | block tower fort forest colorful base ten blocks hundreds tens ones skip counting expanded form compare padlock wooden blocks playful 2nd grade |

## Standards

**pe_strip (list):**

```yaml
pe_strip:
  - "2.NBT"
  - "2.NBT.A.1"
  - "2.NBT.A.2"
  - "2.NBT.A.3"
  - "2.NBT.A.4"
```

**standards_list:** `2.NBT.A.1`, `2.NBT.A.2`, `2.NBT.A.3`, `2.NBT.A.4`

## Room outline (4 x 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Block Bundle Barn | Hundreds, tens, and ones; a hundred is a bundle of ten tens (2.NBT.A.1) |
| 2 | Skip Count Stairway | Count within 1000 by 5s, 10s, and 100s (2.NBT.A.2) |
| 3 | Expanded Block Loft | Read and write numbers to 1000 as base-ten numerals, number names, and expanded form (2.NBT.A.3) |
| 4 | Compare Tower Gate | Compare two three-digit numbers with greater than, equal, or less than (2.NBT.A.4) |

## Content rules

- Exactly 4 challenges per room. A-D choices with **4 distinct digits**. Room `code` is the correct digit sequence, not the math answer.
- Numbers go to 1000. Do not use decimal place value.
- Compact stems. Market as a **30-minute** station.
- Sanitize fancy Unicode for fpdf2.
- Replace all scaffold `TODO` before QA.
- SEO tags: 2nd grade place value escape room, hundreds tens ones, skip counting, expanded form, compare numbers, 2.NBT.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Block Tower Quest" --grade "2nd Grade" --subject "Math"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, and images (`cursor_grok`, `flat_educational_hybrid`).
Add per-room `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`, plus `scene_prompts.py`.
Accept `hero_wide.png`. For each room, generate one still with `build_room_still_prompt`: a wooden tray in the left two-thirds holds one placeholder, and the right third stays quiet. Generate every `scenes/{id}.png` with that room file as the reference image and `build_tray_edit_prompt`, swapping only the tray object to match the question. Copy `scenes/{n}D.png` onto the unlock stills. Do not copy one still onto every clue. Do not ship the card layout.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/block-tower-quest (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/block-tower-quest/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Drive publish + TPT listing complete (shipped 2026-10-04).
