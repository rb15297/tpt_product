# Agent Handoff — Cite or Toss Mini (5th Grade)

**Series:** AI Literacy Escape Rooms, 5th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs.  
**Phase 2 mini** — ship only after the 5th grade flagship is live unless the human overrides.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Cite or Toss Mini |
| Subtitle | 5th Grade Cite or Toss Mini Escape |
| Grade / Subject | 5th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `cite-or-toss-mini-g5` |
| `seo.tpt_listing_title` | 5th Grade Media Literacy Mini Escape \| Cite or Toss |
| Theme | Spark Lab citation desk |
| Tagline | The newspaper claim needs a matching source. File four cards into Cite or Toss before the desk locks! |
| Suggested palette | Ink `#1E293B`, library teal `#0D9488`, stamp red `#DC2626`, cream `#F8FAFC` |
| Theme icons | Book · Link · Calendar · Checkmark |
| `hero_prompt_extra` | school library desk source cards cite and toss trays teal red slate no purple glow no logos no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.3"
  - "RI.5.8"
  - "W.5.8"
```

## Room — Citation Desk, code 7352

Claim students are checking: week 4 had 12 recycling bags. No live URLs. Do not copy flagship room 4.

1. Which card's evidence matches that claim?
   - A `7`: Club tally sheet, signed by the club secretary, dated May 3, shows 12 bags in week 4.
   - B `3`: An ad for recycling bins.
   - C `5`: A bot line that says "everyone knows this."
   - D `2`: A soccer box score.
   - Correct: A (`7`)
2. A card has an author and a date, but it is a poem about rain. What do you do for the bag-count claim?
   - A `1`: Cite the poem as the count.
   - B `3`: Toss it for this claim. A poem is not the bag evidence.
   - C `8`: Cite it because it has a date.
   - D `6`: Type the tally numbers into the poem.
   - Correct: B (`3`)
3. Which source fails?
   - A `4`: Science textbook page on recycling, author listed, 2019.
   - B `9`: The tally sheet.
   - C `5`: "Study by Dr. None, University of Blank, page 0, says bags fell by 1000 percent."
   - D `1`: A teacher chart of the same four weeks.
   - Correct: C (`5`)
4. Which extra question belongs on a 5th grade check, after author and date?
   - A `2`: Does the evidence match the point I am making?
   - B `8`: Is the page colorful?
   - C `6`: Did it load fast?
   - D `4`: Is it the first result?
   - Correct: A (`2`)

## Scene state

Locked: cards in one stack. Repaired: tally in Cite, poem and ad in Toss.

## Content rules

- 1 room, code `7352`. About 25 minutes. No live AI. ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 5th grade cite sources, evidence matches the point, media literacy mini escape, W.5.8.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Cite or Toss Mini" --grade "5th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room. Add `scene_prompts.py` and unlock stills.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/cite-or-toss-mini-g5 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/cite-or-toss-mini-g5/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
