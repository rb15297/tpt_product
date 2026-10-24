# Agent Handoff — The Prompt That Went Wrong (8th Grade)

**Series:** AI Literacy Escape Rooms, 8th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs in this grade.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | The Prompt That Went Wrong |
| Subtitle | 8th Grade AI Literacy Digital Escape Room |
| Grade / Subject | 8th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`; CCSS in the teacher guide only) |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `prompt-went-wrong-g8` |
| `seo.tpt_listing_title` | 8th Grade AI Literacy Digital Escape Room \| Toss Weak Claims |
| Theme | Spark Lab research hub (answer bot glitch) |
| Tagline | The lever lab report picked up a soccer score! Cut irrelevant evidence, tighten the prompt, and keep only cite-worthy sources! |
| Suggested palette | Ink `#1E293B`, fairness green `#15803D`, caution `#F59E0B`, cream `#F8FAFC` |
| Theme icons | Glitch · Prompt · Source · Shield |
| `hero_prompt_extra` | school physics lab meter stick fulcrum book stack friendly robot green amber slate no purple glow no chatbot logo no text |

Story name is cover-only. Listing title is the SEO line above.

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
  - "RI.8.8"
  - "W.8.8"
```

**standards_list:** ISTE 1.2, ISTE 1.3, CCSS RI.8.8, W.8.8 (teacher guide only).

8th grade job: a fact can be real and still be irrelevant to the claim. Passages stay under 150 words.

## Room outline (4 x 4 challenges)

| Room | Name | Code | Job |
|---|---|---|---|
| 1 | Glitch Gallery | 7531 | Fake journal and a result the lab cannot support |
| 2 | Hallucination Hunt | 2864 | Spot irrelevant evidence inside a real argument |
| 3 | Prompt Repair Bay | 4197 | Constraints that block off-topic sentences |
| 4 | Cite or Toss Desk | 5328 | Toss a true-but-irrelevant source and a fake citation |

### Room 1 — Glitch Gallery (7531)

1. Which lab sentence is an invented fact?
   - A `2`: A physics textbook says a lever can multiply force.
   - B `7`: The bot cites "Lever Quarterly, vol. 99, Dr. Axle None" and claims the class lever lifted a car with one finger.
   - C `5`: The class used a meter stick and a fulcrum.
   - D `3`: Force is a push or a pull.
   - Correct: B (`7`)
2. Which red flags are on that car sentence?
   - A `5`: A journal you cannot find, and a result that does not match a meter-stick lab.
   - B `1`: The word lever.
   - C `8`: The lab used a fulcrum.
   - D `4`: Textbooks discuss force.
   - Correct: A (`5`)
3. Which card is a safe start for a lever definition?
   - A `9`: A comment that says levers are magic.
   - B `6`: An ad that says this crowbar replaces physics class.
   - C `3`: A textbook section, author and edition year, defining fulcrum, effort, and load.
   - D `2`: A bot paragraph with no source and a claim that 100 percent of levers in history worked the same way.
   - Correct: C (`3`)
4. The bot says: "A lever turns on a fulcrum. Moving the fulcrum closer to the load can make the load easier to lift. Our meter stick lifted a 5 N book. The same stick lifted 50,000 N." Which reading is right?
   - A `8`: The fulcrum sentence is the invented part.
   - B `4`: A 5 N book cannot be a real measurement.
   - C `6`: Any force number is a hallucination.
   - D `1`: The fulcrum idea can be checked in a textbook, but 50,000 N does not follow from this lab.
   - Correct: D (`1`)

### Room 2 — Hallucination Hunt (2864)

Print this report excerpt (71 words):

"The lab report argues that moving the fulcrum closer to the load made the book easier to lift. With the fulcrum at 30 cm, the effort was 8 N. With the fulcrum at 20 cm, the effort was 5 N. The load was the same book. The bot inserts two sentences: the soccer team won 3 to 1 on Friday, and the cafeteria served tacos. Neither sentence is about the lever."

1. Which evidence is relevant to the lever claim?
   - A `2`: Effort dropped from 8 N to 5 N when the fulcrum moved closer to the load.
   - B `8`: The soccer team won 3 to 1.
   - C `6`: The cafeteria served tacos.
   - D `4`: Friday is a weekday.
   - Correct: A (`2`)
2. Which sentence is irrelevant evidence?
   - A `5`: The load stayed the same book.
   - B `1`: The fulcrum moved from 30 cm to 20 cm.
   - C `8`: The soccer team won 3 to 1.
   - D `3`: Effort was measured in newtons.
   - Correct: C (`8`)
3. Why is the taco sentence a problem inside this argument?
   - A `9`: Tacos are always false.
   - B `6`: A menu item can be true and still not support the lever claim.
   - C `4`: Any extra sentence makes an argument stronger.
   - D `2`: Food facts are the best physics evidence.
   - Correct: B (`6`)
4. Which revision keeps the argument clean?
   - A `7`: Keep the score because winning sounds like success.
   - B `1`: Replace the newton data with the menu.
   - C `9`: Add two more unrelated scores so the report looks longer.
   - D `4`: Delete the soccer and taco sentences and keep the paired effort measurements.
   - Correct: D (`4`)

### Room 3 — Prompt Repair Bay (4197)

1. Which prompt is strongest?
   - A `8`: Explain levers.
   - B `4`: Write a lab conclusion for 8th grade. Claim, two data pairs, and one sentence on what would falsify the claim. 130 words. No unrelated facts.
   - C `1`: Make it sound smart.
   - D `9`: Add a sports score so it feels current.
   - Correct: B (`4`)
2. Which prompt is stronger for accuracy?
   - A `6`: Invent a record lift for our meter stick.
   - B `1`: Using only the 8 N and 5 N trials, state whether the fulcrum move supported the claim. Quote the numbers. Do not add outside events.
   - C `7`: Include the soccer score as proof.
   - D `3`: Write the conclusion in the teacher's voice and sign their name.
   - Correct: B (`1`)
3. Which constraint blocks irrelevant evidence?
   - A `2`: Make it longer.
   - B `5`: Mention Friday.
   - C `8`: Sound confident.
   - D `9`: If a sentence does not change the lever claim, leave it out.
   - Correct: D (`9`)
4. What is the responsible next step?
   - A `3`: Ask the bot to fabricate a second lab you did not run.
   - B `6`: Ask it to cite a journal you cannot find.
   - C `7`: Ask it to outline your conclusion, then check every number against the data table before you submit.
   - D `4`: Ask it to impersonate the textbook author.
   - Correct: C (`7`)

### Room 4 — Cite or Toss Desk (5328)

1. Which source can you cite for how a lever works?
   - A `5`: Textbook section on levers, author, edition, diagram of fulcrum distance.
   - B `3`: A soccer recap.
   - C `2`: A taco-menu PDF.
   - D `8`: A bot paragraph citing Lever Quarterly, vol. 99.
   - Correct: A (`5`)
2. The soccer score really happened at school. What do you do in this physics report?
   - A `1`: Cite it because the score is a real school fact.
   - B `7`: Cite it because it has a date.
   - C `3`: Toss it here. A real unrelated fact is still the wrong evidence.
   - D `9`: Cite it if you put it in the first sentence.
   - Correct: C (`3`)
3. Which citation should you toss?
   - A `6`: The textbook section you can open to the page.
   - B `4`: Your data table with units.
   - C `8`: A classmate's notes that restate the same two trials.
   - D `2`: "Lever Quarterly, vol. 99." You cannot find the journal, and the result does not match your lab.
   - Correct: D (`2`)
4. Which rule should the lab group post?
   - A `5`: A confident tone can replace a citation.
   - B `9`: Irrelevant facts count if they are true.
   - C `1`: Let the bot be the author of record.
   - D `8`: Keep evidence relevant, check that it is enough, cite it, and do not impersonate a source.
   - Correct: D (`8`)

## Scene state

| Room | Locked | Repaired |
|---|---|---|
| Glitch Gallery | Lab page with a sparking fake citation | Citation crossed out |
| Hallucination Hunt | Soccer clipping stapled into the data table | Clipping removed, newton pairs remain |
| Prompt Repair Bay | Prompt card that says "add a score" | Card replaced with the falsify-the-claim prompt |
| Cite or Toss Desk | Menu and textbook in one stack | Textbook in Cite, menu in Toss |

Celebration: lab door open, meter stick and data table on the bench. No chat window, no logos, no purple glow.

## Teacher PDF

AI Output Card Pack with the room 2 excerpt and room 1 cards.

## Content rules

- Exactly 4 challenges per room. 4 distinct digits per challenge. Room `code` is the correct digit sequence.
- No live AI. No chatbot links. No deepfakes of real people. School-safe topics only.
- ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 8th grade AI literacy escape room, irrelevant evidence, prompt writing, sources, RI.8.8, ISTE, no prep.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "The Prompt That Went Wrong" --grade "8th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, `standards_framework: ISTE`, images (`enabled: true`, `provider: cursor_grok`, `style: flat_educational_hybrid`).
Add unlock stills, videos, and `scene_prompts.py`. Accept hero, room1-4, celebration, and locked stills before QA.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/prompt-went-wrong-g8 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/prompt-went-wrong-g8/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
