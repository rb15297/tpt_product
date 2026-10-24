# Agent Handoff — Cite or Toss Mini (7th Grade)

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
| Title | Cite or Toss Mini |
| Subtitle | 7th Grade Cite or Toss Mini Escape |
| Grade / Subject | 7th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `cite-or-toss-mini-g7` |
| `seo.tpt_listing_title` | 7th Grade Media Literacy Mini Escape \| Cite or Toss |
| Theme | Spark Lab citation desk |
| Tagline | The episode needs sources that are relevant and enough. File four cards before the desk locks! |
| Suggested palette | Ink `#1E293B`, library teal `#0D9488`, stamp red `#DC2626`, cream `#F8FAFC` |
| Theme icons | Book · Link · Calendar · Checkmark |
| `hero_prompt_extra` | school library desk podcast source cards teal red slate no purple glow no logos no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.3"
  - "RI.7.8"
  - "W.7.8"
```

## Room — Citation Desk, code 3168

Do not copy flagship room 4. No live URLs.

1. Which card can you cite for a heron fact?
   - A `3`: Field guide, author and year listed, says great blue herons eat fish and hunt in shallow water.
   - B `1`: A pizza receipt.
   - C `6`: A bot script whose guest is "Dr. Nobody."
   - D `8`: A comment with no name.
   - Correct: A (`3`)
2. Which judgment is right?
   - A `4`: Three dated heron lines are enough to say herons visited.
   - B `1`: One frog photo is not enough to say the frog population doubled.
   - C `7`: A sure voice makes one photo enough.
   - D `9`: Pizza sales are enough for the heron claim.
   - Correct: B (`1`)
3. What should you do with a pond-tour ad when the claim is a population change?
   - A `2`: Cite it. Purpose does not matter.
   - B `8`: Cite it if the heron photo is pretty.
   - C `6`: Toss it as proof. The ad is selling tickets.
   - D `5`: Cite it and rename it a study.
   - Correct: C (`6`)
4. Which rule belongs on the show notes?
   - A `4`: Invent a quote if the guest was busy.
   - B `9`: Skip the log.
   - C `2`: Share the guest's private number.
   - D `8`: Cite relevant, sufficient evidence and do not invent quotes.
   - Correct: D (`8`)

## Scene state

Locked: ad on top of the field guide. Repaired: guide in Cite, ad and receipt in Toss.

## Content rules

- 1 room, code `3168`. About 25 minutes. No live AI. ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 7th grade cite or toss, relevant evidence, media literacy mini escape, W.7.8.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Cite or Toss Mini" --grade "7th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room. Add `scene_prompts.py` and unlock stills.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/cite-or-toss-mini-g7 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/cite-or-toss-mini-g7/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
