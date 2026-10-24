# Agent Handoff — The Prompt That Went Wrong (7th Grade)

**Series:** AI Literacy Escape Rooms, 7th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs in this grade.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | The Prompt That Went Wrong |
| Subtitle | 7th Grade AI Literacy Digital Escape Room |
| Grade / Subject | 7th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`; CCSS in the teacher guide only) |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `prompt-went-wrong-g7` |
| `seo.tpt_listing_title` | 7th Grade AI Literacy Digital Escape Room \| Check the Evidence |
| Theme | Spark Lab research hub (answer bot glitch) |
| Tagline | The pond podcast script picked up junk evidence! Judge what is relevant and enough, then repair the prompt and the sources! |
| Suggested palette | Ink `#1E293B`, slate `#334155`, electric `#0EA5E9`, cream `#F8FAFC` |
| Theme icons | Glitch · Prompt · Source · Shield |
| `hero_prompt_extra` | school podcast desk pond field notes friendly robot slate blue warning lights no purple glow no chatbot logo no text |

Story name is cover-only. Listing title is the SEO line above.

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
  - "RI.7.8"
  - "W.7.8"
```

**standards_list:** ISTE 1.2, ISTE 1.3, CCSS RI.7.8, W.7.8 (teacher guide only).

7th grade job: decide whether evidence is relevant and sufficient. Passages stay under 150 words.

## Room outline (4 x 4 challenges)

| Room | Name | Code | Job |
|---|---|---|---|
| 1 | Glitch Gallery | 3648 | Invented study and an impossible count |
| 2 | Hallucination Hunt | 9172 | Relevant vs enough vs off-topic evidence |
| 3 | Prompt Repair Bay | 2856 | Pick the prompt that protects accuracy |
| 4 | Cite or Toss Desk | 6419 | Purpose, sufficiency, and no fake quotes |

### Room 1 — Glitch Gallery (3648)

1. Which podcast line is an invented fact?
   - A `3`: Host Mira Quill's script cites a study, "Frogs Invented Rain," from the University of Madeup, 2026.
   - B `6`: A field guide says dragonfly nymphs live in ponds.
   - C `4`: The class visited the school pond on a weekday.
   - D `8`: Algae can grow in still water.
   - Correct: A (`3`)
2. The card says the school pond, the size of a classroom, holds 10,000 frogs, with no counting method. Which red flag is that?
   - A `1`: The card says pond.
   - B `6`: A huge count with no method for a pond that small.
   - C `9`: Podcasts can be school projects.
   - D `2`: Algae is a living thing.
   - Correct: B (`6`)
3. Which card is a safe start for a pond-animal fact?
   - A `7`: A meme that says ponds are oceans.
   - B `5`: A bot script with a fake expert and no source.
   - C `2`: An ad for pond dye.
   - D `4`: A park nature page, author team listed, 2023, describing three pond animals you can check in a field guide.
   - Correct: D (`4`)
4. The bot says: "Dragonflies lay eggs in water. Our pond has dragonflies. The pond is 400 years old and was built by the first podcast." Which reading is right?
   - A `5`: Dragonflies are always a hallucination.
   - B `9`: Any age is fake.
   - C `8`: Dragonflies at the pond can be observed, but "400 years" and "the first podcast" are not supported.
   - D `1`: Podcasts cannot discuss nature.
   - Correct: C (`8`)

### Room 2 — Hallucination Hunt (9172)

Print this script note (58 words):

"The podcast claims the pond food web is healthy. Claim 1: herons have been seen at the pond. Evidence: the class bird log shows heron visits on three dates. Claim 2: the frog population doubled this month. Evidence offered: one photo of one frog. Claim 3 treats Friday snack-stand pizza sales as proof the food web is healthy."

1. Which evidence is relevant and enough for Claim 1?
   - A `9`: Three dated lines in the bird log that say heron.
   - B `1`: One frog photo.
   - C `7`: Friday pizza sales.
   - D `2`: The word healthy.
   - Correct: A (`9`)
2. Why is the frog evidence not sufficient?
   - A `4`: Frogs are not part of a pond.
   - B `1`: One photo shows a frog was there. It does not show that the population doubled.
   - C `8`: Photos can never be evidence.
   - D `5`: A frog photo is the right size of evidence for a heron claim.
   - Correct: B (`1`)
3. Why does the pizza sentence fail?
   - A `3`: Pizza sales are relevant because students eat.
   - B `6`: It is sufficient because Friday is a date.
   - C `7`: It is not relevant. Snack sales do not measure pond animals.
   - D `2`: It is relevant and enough.
   - Correct: C (`7`)
4. Which revision would make Claim 2 stronger?
   - A `8`: Use a louder voice in the episode.
   - B `6`: Add a second pizza flavor.
   - C `4`: Delete the bird log.
   - D `2`: Count frogs on two dates with the same method each time.
   - Correct: D (`2`)

### Room 3 — Prompt Repair Bay (2856)

1. Which prompt is the strongest?
   - A `8`: Talk about nature.
   - B `2`: Draft five interview questions for a park naturalist about one pond animal. Audience: 7th grade podcast. Questions only. No fake quotes.
   - C `5`: Write the whole episode and invent a scientist guest.
   - D `6`: Say the food web is healthy.
   - Correct: B (`2`)
2. Which prompt is stronger for accuracy?
   - A `8`: Summarize two sources on herons. Name the sources. Flag any claim only one source makes. 150 words. 7th grade audience.
   - B `1`: Make the episode sound certain.
   - C `4`: Replace the dates with jokes.
   - D `9`: Use one photo as proof of a population change.
   - Correct: A (`8`)
3. Which constraint protects accuracy?
   - A `3`: Sound excited.
   - B `7`: Keep it short, with no topic.
   - C `5`: Do not write quotes the naturalist did not say.
   - D `1`: Add as many animals as possible.
   - Correct: C (`5`)
4. What is the responsible way to use the bot before you record?
   - A `2`: Have it pretend to be the naturalist.
   - B `9`: Have it pick your thesis with no sources.
   - C `4`: Have it type the episode under your name.
   - D `6`: Have it list questions you will ask, then you record the real answers.
   - Correct: D (`6`)

### Room 4 — Cite or Toss Desk (6419)

1. Which source can you cite for a heron fact?
   - A `6`: Field guide entry for great blue heron, author, year, range map.
   - B `4`: A pizza receipt.
   - C `1`: A bot script with a fake guest name.
   - D `9`: A comment with no name.
   - Correct: A (`6`)
2. What should you do with a pond-tour ad when the claim is about population?
   - A `2`: Cite it because it mentions animals.
   - B `8`: Cite it if the pictures are nice.
   - C `4`: Toss it as the source for a population claim. Its purpose is to sell tickets.
   - D `7`: Cite it and call it a study.
   - Correct: C (`4`)
3. Is the frog photo sufficient for "the population doubled"?
   - A `5`: Yes. One photo is enough for that claim.
   - B `1`: No. The photo supports "a frog was present," not "the population doubled."
   - C `8`: Pizza sales are sufficient for the frog claim.
   - D `3`: A sure sentence is sufficient by itself.
   - Correct: B (`1`)
4. Which rule should the podcast team post?
   - A `7`: Put the naturalist's private phone number in the show notes.
   - B `2`: Let the bot invent a quote and attribute it to the guest.
   - C `6`: Skip the log if the episode sounds finished.
   - D `9`: Use relevant, sufficient evidence, cite it, and do not put words in a real person's mouth.
   - Correct: D (`9`)

## Scene state

| Room | Locked | Repaired |
|---|---|---|
| Glitch Gallery | Script page sparking | Script page filed |
| Hallucination Hunt | Pizza receipt clipped to the bird log | Receipt removed, log intact |
| Prompt Repair Bay | Blank prompt card | Card lists audience, limit, and no-fake-quotes |
| Cite or Toss Desk | Ad on top of the field guide | Guide in Cite, ad in Toss |

Celebration: studio door open, robot holding the bird log. No chat window, no logos, no purple glow.

## Teacher PDF

AI Output Card Pack with the room 2 script note and room 1 cards.

## Content rules

- Exactly 4 challenges per room. 4 distinct digits per challenge. Room `code` is the correct digit sequence.
- No live AI. No chatbot links. No deepfakes of real people. School-safe topics only.
- ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 7th grade AI literacy escape room, relevant evidence, prompt writing, sources, RI.7.8, ISTE, no prep.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "The Prompt That Went Wrong" --grade "7th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, `standards_framework: ISTE`, images (`enabled: true`, `provider: cursor_grok`, `style: flat_educational_hybrid`).
Add unlock stills, videos, and `scene_prompts.py`. Accept hero, room1-4, celebration, and locked stills before QA.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/prompt-went-wrong-g7 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/prompt-went-wrong-g7/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
