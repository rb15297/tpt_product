# Agent Handoff — Bias in the Training Data Mini (4th Grade)

**Series:** AI Literacy Escape Rooms, 4th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs.  
**Phase 2 mini** — ship only after the 4th grade flagship is live unless the human overrides.

4th grade framing: bias means missing examples in the training set. No demographic stereotypes. No politics.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Bias in the Training Data Mini |
| Subtitle | 4th Grade Fairness Mini Escape |
| Grade / Subject | 4th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `bias-training-data-mini-g4` |
| `seo.tpt_listing_title` | 4th Grade AI Bias Mini Escape \| Missing Examples |
| Theme | Spark Lab dataset vault |
| Tagline | Spark Lab's picture sorter only practiced on sunny photos. Fix the missing-example filters before the vault locks! |
| Suggested palette | Ink `#1E293B`, slate `#475569`, fairness green `#15803D`, cream `#F8FAFC` |
| Theme icons | Database · Scale · Image · Filter |
| `hero_prompt_extra` | school lab photo cards sunny and rainy shelves green slate scale no purple glow no logos no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
```

## Room outline (1 x 4) — Dataset Vault, code 5914

1. The sorter trained on 50 sunny-day photos and 0 rainy-day photos. A student holds up a photo of rain. What is the likely miss?
   - A `5`: It may fail to call the photo rain, because rain was missing from practice.
   - B `9`: It will always be right, because 50 is a big number.
   - C `1`: Rain photos cannot exist.
   - D `4`: The sorter will add snow by itself.
   - Correct: A (`5`)
2. What is the fair fix for that sorter?
   - A `2`: Delete every photo.
   - B `9`: Add rainy-day photos to the practice set and test again.
   - C `8`: Tell students the sorter is always right.
   - D `3`: Only show sunny photos so it never gets a hard one.
   - Correct: B (`9`)
3. A hobby sorter saw 40 soccer photos and 1 chess photo. Which outcome is the gap?
   - A `1`: It may label a chess photo as soccer.
   - B `6`: Chess is not a hobby.
   - C `7`: Soccer photos are always wrong.
   - D `2`: Equal practice on both would make the gap worse.
   - Correct: A (`1`)
4. Which sentence belongs on the class rule card?
   - A `4`: If the practice set left something out, do not trust the label until you check.
   - B `8`: A sorter that sounds sure is always fair.
   - C `5`: Missing examples make the tool smarter.
   - D `7`: Never look at a photo yourself.
   - Correct: A (`4`)

Room code `5914`.

## Scene state

| State | Still |
|---|---|
| Locked | Shelf of sunny photos only, rain photo in a reject bin |
| Repaired | Sunny and rainy photos both on the shelf, scale level |

## Content rules

- 1 room, 4 challenges, code `5914`. About 25 minutes.
- Say "missing examples," not a judgment about a group of people.
- No live AI. ASCII only in PDF text. Replace every scaffold `TODO`.
- SEO tags: 4th grade AI bias, training data, missing examples, digital citizenship mini escape.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Bias in the Training Data Mini" --grade "4th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room. Add `scene_prompts.py` and unlock stills. No purple glow.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/bias-training-data-mini-g4 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/bias-training-data-mini-g4/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
