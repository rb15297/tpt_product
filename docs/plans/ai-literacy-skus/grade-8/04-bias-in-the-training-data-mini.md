# Agent Handoff — Bias in the Training Data Mini (8th Grade)

**Series:** AI Literacy Escape Rooms, 8th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs.  
**Phase 2 mini** — ship only after the 8th grade flagship is live unless the human overrides.

Bias means the practice set skipped a place in the school. No demographic stereotypes. No politics.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Bias in the Training Data Mini |
| Subtitle | 8th Grade Fairness Mini Escape |
| Grade / Subject | 8th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `bias-training-data-mini-g8` |
| `seo.tpt_listing_title` | 8th Grade AI Bias Mini Escape \| Skewed Examples |
| Theme | Spark Lab dataset vault |
| Tagline | The news sorter practiced on one wing of the school. A library event is still news. Balance the set before the vault locks! |
| Suggested palette | Ink `#1E293B`, slate `#475569`, fairness green `#15803D`, cream `#F8FAFC` |
| Theme icons | Database · Scale · Image · Filter |
| `hero_prompt_extra` | school lab event cards gym and library green slate scale shelves no purple glow no logos no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
```

## Room — Dataset Vault, code 1738

1. The sorter practiced on 40 West Gym event blurbs and 0 library-wing blurbs. A library book-fair blurb goes in. What is the likely miss?
   - A `1`: It may label the book fair "not news," because that wing was missing from practice.
   - B `7`: It will cover every wing equally.
   - C `3`: Book fairs cannot be news.
   - D `8`: The sorter adds the missing wing by itself.
   - Correct: A (`1`)
2. What is the fair fix?
   - A `2`: Add more West Gym blurbs only.
   - B `7`: Add blurbs from other school places, then test a library blurb.
   - C `4`: Hide library events.
   - D `9`: Tell students only the gym counts as news.
   - Correct: B (`7`)
3. The set is 40 gym blurbs and 1 library blurb. Which outcome is the gap?
   - A `5`: More gym blurbs fix a missing wing.
   - B `6`: One library example is automatically worse than none.
   - C `3`: A library event may still get filed with the gym news.
   - D `8`: The label is fair because the tool sounds sure.
   - Correct: C (`3`)
4. Which publishing rule fits?
   - A `4`: A confident "not news" label means the event does not matter.
   - B `9`: Missing places make the sorter more fair.
   - C `2`: Do not read the blurb yourself.
   - D `8`: If practice examples skipped a place, check the label before you publish the sort.
   - Correct: D (`8`)

## Scene state

Locked: gym cards fill the shelf, library card in the reject bin. Repaired: gym and library cards both filed, scale level.

## Content rules

- 1 room, code `1738`. About 25 minutes.
- The skipped place is a wing of the school, not a group of people.
- No live AI. ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 8th grade AI bias, skewed examples, training data, digital citizenship mini escape.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Bias in the Training Data Mini" --grade "8th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room. Add `scene_prompts.py` and unlock stills. No purple glow.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/bias-training-data-mini-g8 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/bias-training-data-mini-g8/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
