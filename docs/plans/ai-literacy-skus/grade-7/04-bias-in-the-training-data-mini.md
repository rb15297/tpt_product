# Agent Handoff — Bias in the Training Data Mini (7th Grade)

**Series:** AI Literacy Escape Rooms, 7th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs.  
**Phase 2 mini** — ship only after the 7th grade flagship is live unless the human overrides.

Bias means a missing format in the practice set. No demographic stereotypes. No politics.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Bias in the Training Data Mini |
| Subtitle | 7th Grade Fairness Mini Escape |
| Grade / Subject | 7th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `bias-training-data-mini-g7` |
| `seo.tpt_listing_title` | 7th Grade AI Bias Mini Escape \| Missing Formats |
| Theme | Spark Lab dataset vault |
| Tagline | The writer practiced only on questions, so it cannot hand you steps. Balance the formats before the vault locks! |
| Suggested palette | Ink `#1E293B`, slate `#475569`, fairness green `#15803D`, cream `#F8FAFC` |
| Theme icons | Database · Scale · Image · Filter |
| `hero_prompt_extra` | school lab cards question marks and numbered steps green slate scale no purple glow no logos no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
```

## Room — Dataset Vault, code 7492

1. The tool practiced on 50 question sentences and 0 how-to steps. A student asks for steps to set up a microscope. What is the likely miss?
   - A `7`: It may return more questions instead of steps, because steps were missing.
   - B `4`: It will write perfect steps anyway.
   - C `9`: Microscopes are questions.
   - D `2`: Questions and steps are the same pattern, so the gap does not matter.
   - Correct: A (`7`)
2. What is the fair fix?
   - A `1`: Add only more questions.
   - B `4`: Add how-to examples, then test again with a steps request.
   - C `8`: Hide the gap.
   - D `6`: Tell students not to ask for steps.
   - Correct: B (`4`)
3. The set has 40 recipe-question titles and 1 numbered recipe. Which outcome is the gap?
   - A `9`: It may treat the numbered recipe as just another question.
   - B `3`: Numbered steps are always errors.
   - C `5`: More question titles fix a missing format.
   - D `1`: One recipe is automatically worse than leaving recipes out on purpose.
   - Correct: A (`9`)
4. Which class rule fits?
   - A `2`: If the practice set never saw the format you need, check the draft's format before you use it.
   - B `6`: A sure draft means the set was complete.
   - C `8`: Missing formats make the tool fairer.
   - D `4`: Do not read the steps yourself.
   - Correct: A (`2`)

## Scene state

Locked: bin full of question cards, one numbered list in the reject tray. Repaired: questions and numbered steps both filed, scale level.

## Content rules

- 1 room, code `7492`. About 25 minutes. No live AI. ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 7th grade AI bias, missing formats, training data, digital citizenship mini escape.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Bias in the Training Data Mini" --grade "7th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room. Add `scene_prompts.py` and unlock stills. No purple glow.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/bias-training-data-mini-g7 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/bias-training-data-mini-g7/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
