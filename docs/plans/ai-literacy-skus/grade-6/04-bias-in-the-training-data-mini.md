# Agent Handoff — Bias in the Training Data Mini (6th Grade)

**Series:** AI Literacy Escape Rooms, 6th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs.  
**Phase 2 mini** — ship only after the 6th grade flagship is live unless the human overrides.

Bias means missing or uneven examples. No demographic stereotypes. No politics. Do not use job-title gender examples.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Bias in the Training Data Mini |
| Subtitle | 6th Grade Fairness Mini Escape |
| Grade / Subject | 6th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `bias-training-data-mini-g6` |
| `seo.tpt_listing_title` | 6th Grade AI Bias Mini Escape \| Training Data Gaps |
| Theme | Spark Lab dataset vault |
| Tagline | The sorter learned from a lopsided set. Spot the missing examples and pick the fair fix before the vault locks! |
| Suggested palette | Ink `#1E293B`, slate `#475569`, fairness green `#15803D`, cream `#F8FAFC` |
| Theme icons | Database · Scale · Image · Filter |
| `hero_prompt_extra` | school lab photo cards rain snow books language flashcards green slate scale no purple glow no logos no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
```

## Room — Dataset Vault, code 4816

1. Weather photos: 40 rain pictures, 0 snow pictures. A student shows a snowy sidewalk. What is the likely miss?
   - A `4`: The sorter may not label it snow, because snow was missing from practice.
   - B `8`: Fifty is large, so it cannot miss.
   - C `1`: Snow pictures are rain pictures.
   - D `6`: It will invent a temperature by itself.
   - Correct: A (`4`)
2. A spell-check list practiced only on common English words. It flags a classmate's correctly spelled Spanish given name. What is the gap?
   - A `2`: The name is wrong because the tool marked it.
   - B `8`: The practice list left out words from another language the class uses.
   - C `5`: Spell check is always fair if it is confident.
   - D `9`: The fix is to rename the student.
   - Correct: B (`8`)
3. Hobby set: 45 soccer photos and 1 chess photo. Which fix is fair?
   - A `3`: Add more soccer photos only.
   - B `7`: Tell students chess is not a hobby.
   - C `1`: Add many chess photos and other hobbies, then test a chess photo again.
   - D `5`: Trust the soccer label on every photo.
   - Correct: C (`1`)
4. A classroom-job chart trained the sorter with 20 "line leader" cards and 0 "materials manager" cards. Which outcome is the gap?
   - A `6`: It may call a materials-manager card a line leader.
   - B `9`: Line leader is not a classroom job.
   - C `2`: Missing jobs make the sorter more accurate.
   - D `4`: The fair test is to hide the materials card.
   - Correct: A (`6`)

## Scene state

Locked: rain-only photo bin, snow photo rejected. Repaired: rain and snow photos both filed, scale level.

## Content rules

- 1 room, code `4816`. About 25 minutes. No live AI. ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 6th grade AI bias, training data gaps, digital citizenship mini escape.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Bias in the Training Data Mini" --grade "6th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room. Add `scene_prompts.py` and unlock stills. No purple glow.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/bias-training-data-mini-g6 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/bias-training-data-mini-g6/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
