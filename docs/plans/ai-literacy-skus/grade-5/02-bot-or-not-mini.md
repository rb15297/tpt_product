# Agent Handoff — Bot or Not Mini (5th Grade)

**Series:** AI Literacy Escape Rooms, 5th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs.  
**Phase 2 mini** — ship only after `grade-5/01-the-prompt-that-went-wrong.md` is live unless the human overrides.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Bot or Not Mini |
| Subtitle | 5th Grade Bot or Not Mini Escape |
| Grade / Subject | 5th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `bot-or-not-mini-g5` |
| `seo.tpt_listing_title` | 5th Grade AI Literacy Mini Escape \| Bot or Not Clues |
| Theme | Spark Lab inbox scanner |
| Tagline | Four newspaper paragraphs landed in the inbox. Stamp the ones with a real moment, and flag the stiff repeats! |
| Suggested palette | Ink `#1E293B`, mint `#14B8A6`, caution `#F59E0B`, cream `#F8FAFC` |
| Theme icons | Inbox · Magnifier · Paragraph · Stamp |
| `hero_prompt_extra` | school newspaper inbox paper slips mint amber slate magnifying glass no purple glow no chatbot logo no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
  - "RI.5.8"
```

## Room — Inbox Scanner Bay, code 4186

Do not copy flagship sentences.

1. Which paragraph has a specific moment?
   - A `4`: I spilled blue paint on the newspaper layout at 2:10. We reprinted page 2 before the bell.
   - B `7`: Students create newspapers. Newspapers inform readers. Readers read newspapers.
   - C `2`: It is important to note that school publications serve many functions in educational settings.
   - D `9`: Newspapers are useful. They are informative. They are educational.
   - Correct: A (`4`)
2. Which clue fits the stiff paragraphs?
   - A `5`: A clock time.
   - B `1`: The same idea repeats with no person, place, or mistake.
   - C `8`: A spilled-paint detail.
   - D `3`: A page number.
   - Correct: B (`1`)
3. Read: "The water cycle is a process. The process is natural. The process is important. The process repeats." What is the clue?
   - A `6`: Water is not real.
   - B `2`: Four sentences means a human wrote it.
   - C `8`: The pattern repeats and no step of the cycle is named.
   - D `4`: The word process is always a bot clue.
   - Correct: C (`8`)
4. Stamp this: "Our layout editor, Luis, cut the comic because the scan was blurry. He was annoyed and said we could run it next week."
   - A `9`: Bot, because it names a feeling.
   - B `3`: Bot, because it names a person.
   - C `6`: Human, because it has a name, a reason, and a messy next step.
   - D `1`: Toss, because comics are not allowed in school.
   - Correct: C (`6`)

## Scene state

Locked: four slips jammed in the inbox, stamp pad shut. Repaired: slips stamped, inbox clear.

## Content rules

- 1 room, 4 challenges, code `4186`. About 25 minutes.
- No live AI. ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 5th grade bot or not, AI literacy mini escape, writing clues, RI.5.8.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Bot or Not Mini" --grade "5th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room. Add `scene_prompts.py` and unlock stills.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/bot-or-not-mini-g5 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/bot-or-not-mini-g5/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
