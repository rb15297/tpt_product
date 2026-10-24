# Agent Handoff — Bot or Not Mini (7th Grade)

**Series:** AI Literacy Escape Rooms, 7th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs.  
**Phase 2 mini** — ship only after the 7th grade flagship is live unless the human overrides.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Bot or Not Mini |
| Subtitle | 7th Grade Bot or Not Mini Escape |
| Grade / Subject | 7th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `bot-or-not-mini-g7` |
| `seo.tpt_listing_title` | 7th Grade AI Literacy Mini Escape \| Bot or Not Clues |
| Theme | Spark Lab inbox scanner |
| Tagline | Four podcast drafts hit the scanner. Keep the take with a real mistake. Flag the polished, empty ones! |
| Suggested palette | Ink `#1E293B`, mint `#14B8A6`, caution `#F59E0B`, cream `#F8FAFC` |
| Theme icons | Inbox · Magnifier · Paragraph · Stamp |
| `hero_prompt_extra` | school podcast inbox script pages mint amber slate scanner no purple glow no chatbot logo no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
  - "RI.7.8"
```

## Room — Inbox Scanner Bay, code 5824

Do not copy flagship sentences.

1. Which draft sounds like someone who was there?
   - A `5`: I dropped the recorder in the grass at the pond and we had to re-record the heron sentence.
   - B `8`: Nature is important. Podcasts are useful. Students learn many things.
   - C `2`: The ecosystem is a complex system that functions in numerous ways.
   - D `6`: Animals live in habitats. Habitats support animals. Animals need habitats.
   - Correct: A (`5`)
2. Which draft never lands on a checkable detail?
   - A `1`: The heron stood on the third post at 9:05.
   - B `8`: The visit was very meaningful and everyone learned a lot about nature in general.
   - C `4`: Mira spelled nymph wrong and fixed it on the script.
   - D `7`: We used the green mic with the cracked foam.
   - Correct: B (`8`)
3. What is the clue in "Ponds are wet. Ponds are homes. Ponds are ecosystems. Ponds are ponds."?
   - A `2`: The same shape repeats and no organism is named.
   - B `6`: Wet is always false.
   - C `9`: Four sentences means a person was there.
   - D `3`: The word ponds is a red flag by itself.
   - Correct: A (`2`)
4. Stamp this: "Luis saved the episode as pond_take2 because the first file cut off the last question. He was annoyed and said we still had the bird log."
   - A `7`: Bot, because it names a file.
   - B `1`: Bot, because someone was annoyed.
   - C `4`: Human, because it has a filename, a mistake, and a leftover source.
   - D `8`: Toss, because files are not a school topic.
   - Correct: C (`4`)

## Scene state

Locked: four script pages jammed in the scanner. Repaired: pages stamped and stacked.

## Content rules

- 1 room, code `5824`. About 25 minutes. No live AI. ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 7th grade bot or not, AI literacy mini escape, writing clues, RI.7.8.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Bot or Not Mini" --grade "7th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room. Add `scene_prompts.py` and unlock stills.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/bot-or-not-mini-g7 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/bot-or-not-mini-g7/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
