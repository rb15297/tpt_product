# Agent Handoff — Bot or Not Mini (4th Grade)

**Series:** AI Literacy Escape Rooms, 4th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs.  
**Phase 2 mini** — ship only after `grade-4/01-the-prompt-that-went-wrong.md` is live unless the human overrides.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Bot or Not Mini |
| Subtitle | 4th Grade Bot or Not Mini Escape |
| Grade / Subject | 4th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`) |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `bot-or-not-mini-g4` |
| `seo.tpt_listing_title` | 4th Grade AI Literacy Mini Escape \| Bot or Not Clues |
| Theme | Spark Lab inbox scanner |
| Tagline | Spark Lab flagged four short paragraphs. Decide which ones sound like a kid and which ones sound like a bot! |
| Suggested palette | Ink `#1E293B`, mint `#14B8A6`, caution `#F59E0B`, cream `#F8FAFC` |
| Theme icons | Inbox · Magnifier · Paragraph · Stamp |
| `hero_prompt_extra` | school lab inbox tray magnifying glass paper slips mint and amber slate friendly robot no purple glow no chatbot logo no text |

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
  - "RI.4.8"
```

## Room outline (1 x 4) — Inbox Scanner Bay, code 2749

Samples are author-written. Do not reuse flagship room 1 sentences.

1. Which paragraph sounds like a kid who was there?
   - A `2`: At recess I tripped on the jump rope by the red bench. Maya helped me up and we still finished the song.
   - B `7`: Recess is a time when children play. Play is good. Children enjoy play at school.
   - C `4`: Recess is important. Recess is fun. Recess happens at school every day.
   - D `9`: It is widely known that recess provides many benefits for young learners everywhere.
   - Correct: A (`2`)
2. Which clue best shows a bot-style paragraph?
   - A `5`: It names one real place in the school.
   - B `8`: It names a classmate.
   - C `7`: It repeats the same idea in stiff sentences and gives no specific moment.
   - D `1`: It is short.
   - Correct: C (`7`)
3. Read: "Dogs are animals. Dogs are pets. Dogs are friendly. Dogs are loyal." What is the clue?
   - A `4`: The same sentence shape repeats, and no one dog is described.
   - B `6`: Dogs cannot be pets.
   - C `8`: The word dogs is a red flag.
   - D `3`: Four sentences are always human.
   - Correct: A (`4`)
4. Which stamp should Spark Lab use on "The cafeteria served square pizza on Tuesday. I traded my apple for an extra slice."?
   - A `1`: Bot, because it mentions food.
   - B `6`: Bot, because Tuesday is a date.
   - C `9`: Human, because it has a specific day and a personal trade.
   - D `5`: Toss it, because pizza is not a school topic.
   - Correct: C (`9`)

## Scene state

| State | Still |
|---|---|
| Locked | Four paper slips jammed in the inbox, stamp pad closed |
| Repaired | Slips stamped, inbox clear |

## Content rules

- 1 room, 4 challenges, 4 distinct digits each, code `2749`. About 25 minutes.
- No live AI. No flagship stems copied verbatim.
- ASCII only in PDF text. Replace every scaffold `TODO`.
- SEO tags: 4th grade bot or not, AI literacy mini escape, digital citizenship, writing clues.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Bot or Not Mini" --grade "4th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, images (`cursor_grok`, `flat_educational_hybrid`). One room only. Add `scene_prompts.py` and unlock stills.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/bot-or-not-mini-g4 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/bot-or-not-mini-g4/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
