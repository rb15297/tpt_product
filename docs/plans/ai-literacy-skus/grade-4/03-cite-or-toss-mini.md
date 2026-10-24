# Agent Handoff — Cite or Toss Mini (4th Grade)

**Series:** AI Literacy Escape Rooms, 4th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs.  
**Phase 2 mini** — ship only after the 4th grade flagship is live unless the human overrides.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Cite or Toss Mini |
| Subtitle | 4th Grade Cite or Toss Mini Escape |
| Grade / Subject | 4th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `cite-or-toss-mini-g4` |
| `seo.tpt_listing_title` | 4th Grade Media Literacy Mini Escape \| Cite or Toss |
| Theme | Spark Lab citation desk |
| Tagline | The book report is due Friday! Sort four source cards into Cite or Toss before the library desk locks! |
| Suggested palette | Ink `#1E293B`, library teal `#0D9488`, stamp red `#DC2626`, cream `#F8FAFC` |
| Theme icons | Book · Link · Calendar · Checkmark |
| `hero_prompt_extra` | school library desk source cards two trays teal and red slate no purple glow no logos no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.3"
  - "RI.4.8"
  - "W.4.8"
```

## Room outline (1 x 4) — Citation Desk, code 8361

Do not copy flagship room 4 items. Describe sources on cards. No live URLs.

1. Card: "Bees live in hives. Author: Priya Shah. A Kids' Science Encyclopedia, 2022." Cite or toss for a bee report?
   - A `8`: Cite. It names an author, a book, and a year.
   - B `3`: Toss. Books are too old to use.
   - C `6`: Cite. Any card with the word bees is fine.
   - D `1`: Toss. An author name means it is fake.
   - Correct: A (`8`)
2. Card: "Sharks are not real. No author. No date." What do you do?
   - A `2`: Cite it. Short cards are easier.
   - B `4`: Cite it if a friend agrees.
   - C `3`: Toss it. No author and no date.
   - D `9`: Cite it and add your name as the author.
   - Correct: C (`3`)
3. Card: "Buy Super Juice. Doctors say it makes you smarter. No doctor is named. An ad." Cite or toss for a health poster?
   - A `1`: Cite. It says doctors.
   - B `7`: Cite. Ads are the same as encyclopedias.
   - C `6`: Toss. It is an ad and it does not name a source for the claim.
   - D `2`: Cite. Super Juice is a school topic.
   - Correct: C (`6`)
4. Which pair belongs on the 4th grade checklist?
   - A `5`: Pretty colors and long pages.
   - B `1`: Author and date.
   - C `4`: Number of ads and font size.
   - D `8`: Whether your friend clicked it.
   - Correct: B (`1`)

Room code is `8361`.

## Scene state

| State | Still |
|---|---|
| Locked | Four cards stacked, Cite and Toss trays empty |
| Repaired | Cards placed in the two trays |

## Content rules

- 1 room, 4 challenges, code `8361`. About 25 minutes.
- No live AI. No real URLs.
- ASCII only in PDF text. Replace every scaffold `TODO`.
- SEO tags: 4th grade cite sources, media literacy mini escape, author and date, W.4.8.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Cite or Toss Mini" --grade "4th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room. Add `scene_prompts.py` and unlock stills.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/cite-or-toss-mini-g4 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/cite-or-toss-mini-g4/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
