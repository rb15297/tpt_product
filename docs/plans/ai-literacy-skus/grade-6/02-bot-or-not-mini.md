# Agent Handoff — Bot or Not Mini (6th Grade)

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
| Title | Bot or Not Mini |
| Subtitle | 6th Grade Bot or Not Mini Escape |
| Grade / Subject | 6th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `bot-or-not-mini-g6` |
| `seo.tpt_listing_title` | 6th Grade AI Literacy Mini Escape \| Bot or Not Clues |
| Theme | Spark Lab inbox scanner |
| Tagline | Four lab-notebook paragraphs hit the scanner. Flag generic tone, missing specifics, repeats, and too-perfect lines! |
| Suggested palette | Ink `#1E293B`, mint `#14B8A6`, caution `#F59E0B`, cream `#F8FAFC` |
| Theme icons | Inbox · Magnifier · Paragraph · Stamp |
| `hero_prompt_extra` | school lab inbox notebook pages mint amber slate scanner no purple glow no chatbot logo no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
  - "RI.6.8"
```

## Room — Inbox Scanner Bay, code 3641

Do not copy flagship sentences. Each lock tests one clue.

1. Generic tone. Which paragraph is the bot-style one?
   - A `2`: My puddle was next to the bike rack. A leaf fell in on Tuesday and I fished it out with a pencil.
   - B `3`: Water is essential. Nature is important. Students should learn many things about the environment in general.
   - C `8`: I misread the ruler and wrote 4 cm, then erased it and wrote 3 cm.
   - D `6`: Jordan laughed when the cup overflowed on my shoe.
   - Correct: B (`3`)
2. Missing specifics. Which paragraph never lands on a checkable detail?
   - A `6`: It was a very significant experiment with many interesting results that everyone found quite remarkable.
   - B `1`: Day 2 depth was 2.5 cm at 10:15 by the gym door.
   - C `9`: We used the cracked beaker labeled B.
   - D `4`: The chart is the blue one on the middle board.
   - Correct: A (`6`)
3. Repetitive structure. What is the clue in "Clouds form. Clouds float. Clouds rain. Clouds repeat."?
   - A `4`: The same short shape repeats and no cause is given.
   - B `7`: Clouds cannot rain.
   - C `2`: Four sentences are always human.
   - D `8`: The word clouds is a red flag.
   - Correct: A (`4`)
4. Overly perfect grammar with no person in the scene. Stamp this: "The hydrological process operates efficiently, ensuring optimal distribution of aqueous resources across numerous contexts."
   - A `5`: Human, because the words are long.
   - B `2`: Human, because it could be a textbook title you can cite.
   - C `1`: Bot-style, because it is polished, vague, and names no measurement or person.
   - D `9`: Toss, because science words are not allowed.
   - Correct: C (`1`)

## Scene state

Locked: four notebook pages stuck in the scanner. Repaired: pages stamped and stacked.

## Content rules

- 1 room, code `3641`. About 25 minutes. No live AI. ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 6th grade bot or not, generic tone, AI literacy mini escape, RI.6.8.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Bot or Not Mini" --grade "6th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room. Add `scene_prompts.py` and unlock stills.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/bot-or-not-mini-g6 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/bot-or-not-mini-g6/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
