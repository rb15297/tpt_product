# Agent Handoff — Bot or Not Mini (8th Grade)

**Series:** AI Literacy Escape Rooms, 8th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs.  
**Phase 2 mini** — ship only after the 8th grade flagship is live unless the human overrides.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Bot or Not Mini |
| Subtitle | 8th Grade Bot or Not Mini Escape |
| Grade / Subject | 8th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `bot-or-not-mini-g8` |
| `seo.tpt_listing_title` | 8th Grade AI Literacy Mini Escape \| Bot or Not Clues |
| Theme | Spark Lab inbox scanner |
| Tagline | Four lab-note drafts hit the scanner. Keep the messy measurement. Flag the polished leap that smuggles in a score! |
| Suggested palette | Ink `#1E293B`, mint `#14B8A6`, caution `#F59E0B`, cream `#F8FAFC` |
| Theme icons | Inbox · Magnifier · Paragraph · Stamp |
| `hero_prompt_extra` | school physics lab inbox notebook pages mint amber slate scanner no purple glow no chatbot logo no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
  - "RI.8.8"
```

## Room — Inbox Scanner Bay, code 6951

Do not copy flagship sentences.

1. Which note sounds like the lab actually happened?
   - A `6`: I set the fulcrum at 20 cm, then bumped it to 21 and had to measure again. Effort was 5 N after the redo.
   - B `9`: Levers are important. Physics is useful. Students learn science.
   - C `5`: The mechanical advantage of simple machines is a topic of considerable educational value.
   - D `1`: Force changes. Load changes. Effort changes. Science changes.
   - Correct: A (`6`)
2. Which note is polished and still empty?
   - A `2`: The 8 N trial used the scratched meter stick.
   - B `9`: The results were highly optimal and demonstrated excellence across numerous parameters.
   - C `4`: Sam wrote N instead of g and crossed it out.
   - D `7`: The book was the blue one from the back table.
   - Correct: B (`9`)
3. Read: "The effort decreased. The soccer team won. The data therefore confirm the model." What is the clue?
   - A `3`: The soccer sentence is a human detail that supports the model.
   - B `8`: Three sentences means a lab group wrote it.
   - C `5`: A polished leap inserts an unrelated win as if it were data.
   - D `1`: The word effort is a bot clue by itself.
   - Correct: C (`5`)
4. Stamp this: "Nia's table has 8 N and 5 N, but she wrote that the taco line was long in the margin and then starred only the newton rows."
   - A `4`: Bot, because of the margin note.
   - B `6`: Bot, because a person is named.
   - C `1`: Human, because the margin wander is messy and the starred rows are the actual data.
   - D `8`: Toss, because names are not allowed in lab notes.
   - Correct: C (`1`)

## Scene state

Locked: four note cards in the scanner, one with a soccer scrap attached. Repaired: cards stamped, scrap removed.

## Content rules

- 1 room, code `6951`. About 25 minutes. No live AI. ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 8th grade bot or not, irrelevant evidence, AI literacy mini escape, RI.8.8.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Bot or Not Mini" --grade "8th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room. Add `scene_prompts.py` and unlock stills.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/bot-or-not-mini-g8 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/bot-or-not-mini-g8/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
