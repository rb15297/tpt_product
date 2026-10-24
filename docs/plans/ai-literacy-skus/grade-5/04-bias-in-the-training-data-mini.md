# Agent Handoff — Bias in the Training Data Mini (5th Grade)

**Series:** AI Literacy Escape Rooms, 5th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs.  
**Phase 2 mini** — ship only after the 5th grade flagship is live unless the human overrides.

5th grade framing: a lopsided practice set misses topics. No demographic stereotypes. No politics.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Bias in the Training Data Mini |
| Subtitle | 5th Grade Fairness Mini Escape |
| Grade / Subject | 5th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `bias-training-data-mini-g5` |
| `seo.tpt_listing_title` | 5th Grade AI Bias Mini Escape \| Lopsided Examples |
| Theme | Spark Lab dataset vault |
| Tagline | The book robot practiced almost only on sports. Balance the example set before the vault locks! |
| Suggested palette | Ink `#1E293B`, slate `#475569`, fairness green `#15803D`, cream `#F8FAFC` |
| Theme icons | Database · Scale · Image · Filter |
| `hero_prompt_extra` | school library book covers sports and animals green slate scale shelves no purple glow no logos no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
```

## Room — Dataset Vault, code 2694

1. The recommender trained on sports books and almost no animal books. A student asks for an animal book. What is the likely miss?
   - A `2`: It may not suggest animal books, because those examples were missing.
   - B `6`: It will know every animal book anyway.
   - C `9`: Animal books are sports books.
   - D `4`: It will write a new book on the spot.
   - Correct: A (`2`)
2. What is the fair fix?
   - A `6`: Add animal books and other topics, then test with a non-sports request.
   - B `8`: Only allow sports requests.
   - C `5`: Hide the gap from students.
   - D `3`: Delete the library.
   - Correct: A (`6`)
3. The set has 30 soccer covers and 1 bird guide. Which outcome is the gap?
   - A `9`: The tool may treat the bird guide as just another sports book.
   - B `7`: Bird guides are always wrong.
   - C `1`: Adding more soccer covers fixes a missing topic.
   - D `4`: One example of a topic is worse than leaving it out on purpose.
   - Correct: A (`9`)
4. Which class rule fits?
   - A `4`: A sure suggestion can still be off if the practice examples were lopsided.
   - B `3`: Sounding sure means the set was fair.
   - C `8`: Missing topics make the tool fairer.
   - D `2`: Do not look at the book yourself.
   - Correct: A (`4`)

## Scene state

Locked: shelf packed with sports covers, one bird guide in the reject bin. Repaired: sports and animal covers share the shelf, scale level.

## Content rules

- 1 room, code `2694`. About 25 minutes.
- Say "lopsided examples," not a judgment about people.
- No live AI. ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 5th grade AI bias, training data, lopsided examples, digital citizenship mini escape.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Bias in the Training Data Mini" --grade "5th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room. Add `scene_prompts.py` and unlock stills. No purple glow.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/bias-training-data-mini-g5 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/bias-training-data-mini-g5/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
