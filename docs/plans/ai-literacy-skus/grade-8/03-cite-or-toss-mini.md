# Agent Handoff — Cite or Toss Mini (8th Grade)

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
| Title | Cite or Toss Mini |
| Subtitle | 8th Grade Cite or Toss Mini Escape |
| Grade / Subject | 8th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `cite-or-toss-mini-g8` |
| `seo.tpt_listing_title` | 8th Grade Media Literacy Mini Escape \| Cite or Toss |
| Theme | Spark Lab citation desk |
| Tagline | A true soccer score still does not belong in the lever report. File four cards before the desk locks! |
| Suggested palette | Ink `#1E293B`, library teal `#0D9488`, stamp red `#DC2626`, cream `#F8FAFC` |
| Theme icons | Book · Link · Calendar · Checkmark |
| `hero_prompt_extra` | school library desk physics source cards teal red slate no purple glow no logos no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.3"
  - "RI.8.8"
  - "W.8.8"
```

## Room — Citation Desk, code 8246

Claim: moving the fulcrum closer to the load lowered the effort. No live URLs. Do not copy flagship room 4.

1. Which card can you cite for how a lever works?
   - A `8`: Textbook lever section, author and edition listed, diagram of fulcrum distance.
   - B `2`: A soccer recap.
   - C `4`: A taco-menu PDF.
   - D `6`: A bot paragraph citing Lever Quarterly, vol. 99.
   - Correct: A (`8`)
2. The soccer score really happened at school. What do you do in this physics report?
   - A `5`: Cite it. It happened.
   - B `2`: Toss it for this claim. True does not mean relevant.
   - C `7`: Cite it if it is in the first paragraph.
   - D `9`: Cite it because Friday is a date.
   - Correct: B (`2`)
3. Which citation should you toss?
   - A `1`: Your data table with units.
   - B `6`: Class notes that restate the same two trials.
   - C `4`: Lever Quarterly, vol. 99. It is not in the library catalog, and the car claim does not match the lab.
   - D `3`: The textbook page you can open.
   - Correct: C (`4`)
4. Which rule should the group post?
   - A `8`: A confident tone replaces a page number.
   - B `3`: Irrelevant true facts still count as support.
   - C `6`: Keep evidence on the claim, cite a source you can open, and do not invent an author.
   - D `1`: Let the bot sign the report.
   - Correct: C (`6`)

## Scene state

Locked: menu, recap, and textbook in one stack. Repaired: textbook in Cite, recap and menu in Toss.

## Content rules

- 1 room, code `8246`. About 25 minutes. No live AI. ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 8th grade cite or toss, irrelevant evidence, media literacy mini escape, W.8.8.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Cite or Toss Mini" --grade "8th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room. Add `scene_prompts.py` and unlock stills.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/cite-or-toss-mini-g8 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/cite-or-toss-mini-g8/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
