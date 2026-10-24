# Agent Handoff — Cite or Toss Mini (6th Grade)

**Series:** AI Literacy Escape Rooms, 6th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs.  
**Phase 2 mini** — ship only after the 6th grade flagship is live unless the human overrides.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Cite or Toss Mini |
| Subtitle | 6th Grade Cite or Toss Mini Escape |
| Grade / Subject | 6th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `cite-or-toss-mini-g6` |
| `seo.tpt_listing_title` | 6th Grade Media Literacy Mini Escape \| Cite or Toss |
| Theme | Spark Lab citation desk |
| Tagline | Four source cards, one checklist: author, date, evidence, purpose. File them before the desk locks! |
| Suggested palette | Ink `#1E293B`, library teal `#0D9488`, stamp red `#DC2626`, cream `#F8FAFC` |
| Theme icons | Book · Link · Calendar · Checkmark |
| `hero_prompt_extra` | school library citation desk four source cards teal red slate no purple glow no logos no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.3"
  - "RI.6.8"
  - "W.6.8"
```

## Room — Citation Desk, code 9275

Report topic: how clouds form. No live URLs. Do not copy flagship room 4.

1. Author check. Which card can you cite?
   - A `9`: "Clouds," Kids' Earth Encyclopedia, author Lena Ortiz, 2021, explains condensation.
   - B `2`: No author. "Clouds are whatever."
   - C `7`: Bot paragraph. Author listed as "the AI."
   - D `4`: Comment signed "anon."
   - Correct: A (`9`)
2. Date check. The encyclopedia is 2021. A blog on the same fact is labeled "updated someday." What do you do with the blog?
   - A `1`: Cite it. Someday is a date.
   - B `2`: Toss it until you find a real update date.
   - C `8`: Cite it because blogs are newer than books.
   - D `6`: Change the date to today.
   - Correct: B (`2`)
3. Evidence check. Which card's evidence is about a different claim?
   - A `4`: A diagram that shows water vapor cooling into droplets.
   - B `8`: Your class notes that restate that diagram.
   - C `7`: A box score from a rainy football game.
   - D `1`: A museum page that defines condensation.
   - Correct: C (`7`)
4. Purpose check. Which card fails because of purpose?
   - A `3`: A textbook section that informs.
   - B `9`: A lab guide that tells you how to observe a cloud in a jar.
   - C `6`: A field-guide page that describes cloud types.
   - D `5`: An energy-drink ad that says "think clearly like a cloud" and names no source.
   - Correct: D (`5`)

## Scene state

Locked: four cards in one pile. Repaired: encyclopedia in Cite, the other three in Toss.

## Content rules

- 1 room, code `9275`. About 25 minutes. No live AI. ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 6th grade cite or toss, author date evidence purpose, media literacy mini escape, W.6.8.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Cite or Toss Mini" --grade "6th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room. Add `scene_prompts.py` and unlock stills.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/cite-or-toss-mini-g6 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/cite-or-toss-mini-g6/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
