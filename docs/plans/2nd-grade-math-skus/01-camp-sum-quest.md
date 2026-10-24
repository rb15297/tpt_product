# Agent Handoff — Camp Sum Quest (2.OA)

**Status: Shipped** — `~/tpt_product41` · Pages https://rb15297.github.io/camp-sum-quest/ · Drive https://drive.google.com/drive/folders/1G99jVbolIth275TqgjW4OHUtoGM__nbS · TPT listing live (2026-09-27)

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
| Title | Camp Sum Quest |
| Subtitle | 2nd Grade Addition and Subtraction Camp Escape Room |
| Grade / Subject | 2nd Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `camp-sum-quest` |
| `seo.tpt_listing_title` | 2nd Grade Addition Digital Escape Room \| CCSS 2.OA Word Problems |
| Theme | Summer adventure camp (Camp Clover) |
| Tagline | Camp Clover locked the badges! Follow trail missions, beat the campfire round, match buddy pairs, and read the grid map to escape! |
| Suggested palette | Ink `#243028`, forest `#2F6B4F`, accent honey `#C47B2B`, cream fills |
| Theme icons | Compass · Campfire · Buddies · Grid |
| `hero_prompt_extra` | summer adventure camp honey forest hiking trail campfire canoe rows buddy bunk pairs campsite grid map badges padlock |

## Standards

**pe_strip (list):**

```yaml
pe_strip:
  - "2.OA"
  - "2.OA.A.1"
  - "2.OA.B.2"
  - "2.OA.C.3"
  - "2.OA.C.4"
```

**standards_list:** `2.OA.A.1`, `2.OA.B.2`, `2.OA.C.3`, `2.OA.C.4`

## Room outline (4 x 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Trail Mission Station | One- and two-step add and subtract within 100, unknown in any position (2.OA.A.1) |
| 2 | Campfire Speed Round | Add and subtract within 20 using mental strategies (2.OA.B.2) |
| 3 | Buddy Pair Cabin | Decide odd or even by pairing objects (2.OA.C.3) |
| 4 | Grid Map Meadow | Arrays up to 5 rows and columns; equation is a sum of equal addends (2.OA.C.4) |

## Content rules

- Exactly 4 challenges per room. A-D choices with **4 distinct digits**. Room `code` is the correct digit sequence, not the math answer.
- Word problems stay within 100. Fluency items stay within 20. Arrays are repeated addition, not multiplication facts.
- Compact stems. Market as a **30-minute** station.
- Sanitize fancy Unicode for fpdf2.
- Replace all scaffold `TODO` before QA.
- SEO tags: 2nd grade addition escape room, subtraction word problems, odd and even, arrays, repeated addition, 2.OA, no prep, digital escape room.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Camp Sum Quest" --grade "2nd Grade" --subject "Math"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, and images (`cursor_grok`, `flat_educational_hybrid`).
Add per-room `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`, plus `scene_prompts.py`.
Accept `hero_wide.png`. For each room, generate one still with `build_room_still_prompt`: a wooden tray in the left two-thirds holds one placeholder, and the right third stays quiet. Generate every `scenes/{id}.png` with that room file as the reference image and `build_tray_edit_prompt`, swapping only the tray object to match the question. Copy `scenes/{n}D.png` onto the unlock stills. Do not copy one still onto every clue. Do not ship the card layout. Shipped Camp Sum art used a full prompt per clue; do not repeat that.

**Outdoor unlock art (Camp Sum Quest):** This SKU is an outdoor camp trail — do not use padlocks on doors or gates. Use a clue-hunt beat instead:
- `unlock-locked-room{n}.png` — campers still searching; the room clue is not found yet.
- `unlock-room{n}.png` — campers found the clue/object and continue on the trail (GenerateImage separately via `unlock_clue_found_prompt`, do not copy from locked still).

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/camp-sum-quest (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/camp-sum-quest/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Drive publish + TPT listing complete (shipped 2026-09-27).
