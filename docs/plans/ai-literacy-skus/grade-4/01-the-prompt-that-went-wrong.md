# Agent Handoff — The Prompt That Went Wrong (4th Grade)

**Series:** AI Literacy Escape Rooms, 4th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs in this grade.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | The Prompt That Went Wrong |
| Subtitle | 4th Grade AI Literacy Digital Escape Room |
| Grade / Subject | 4th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`; CCSS in the teacher guide only) |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `prompt-went-wrong-g4` |
| `seo.tpt_listing_title` | 4th Grade AI Literacy Digital Escape Room \| Spot Fake Facts |
| Theme | Spark Lab research hub (answer bot glitch) |
| Tagline | Spark Lab's answer bot broke loose! Spot fake facts, fix a short prompt, and sort sources before the glitch spreads! |
| Suggested palette | Ink `#1E293B`, electric `#0EA5E9`, caution `#F59E0B`, cream `#F8FAFC` |
| Theme icons | Glitch · Prompt · Source · Shield |
| `hero_prompt_extra` | school research lab friendly robot mascot spark cables warning lights blue amber slate no purple glow no chatbot logo no text |

Story name is cover-only. Listing title is the SEO line above.

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
  - "RI.4.8"
  - "W.4.8"
```

**standards_list:** ISTE 1.2 Digital Citizen, ISTE 1.3 Knowledge Constructor, CCSS RI.4.8, W.4.8 (teacher guide crosswalk only).

4th grade job: name a reason that supports a point. Passages stay under 80 words. Teacher guide says read the bot cards aloud if needed.

## Room outline (4 x 4 challenges)

| Room | Name | Code | Job |
|---|---|---|---|
| 1 | Glitch Gallery | 3816 | Spot an invented fact and a bad date |
| 2 | Hallucination Hunt | 4729 | Match a reason to a point in a short garden paragraph |
| 3 | Prompt Repair Bay | 5183 | Add audience and length to a vague prompt |
| 4 | Cite or Toss Desk | 6294 | Keep a named, dated source; toss a no-name card |

Author these items. Digits are the lock digits, not the "answer number" students write out. Room `code` is the correct digit sequence.

### Room 1 — Glitch Gallery (3816)

1. Four bot sentences about a science-fair volcano. Which sentence is an invented fact?
   - A `2`: Lava is hot melted rock.
   - B `3`: A scientist named Dr. Zibble Q. Spark proved in 2024 that volcanoes are filled with grape jelly.
   - C `8`: People should stand far back from an active volcano.
   - D `1`: Hawaii has volcanoes.
   - Correct: B (`3`)
2. The card says: "Recycling began on March 32, 1999, when Mayor Inkton signed the world recycling law." Which red flag do you see?
   - A `8`: March 32 is not a real date.
   - B `4`: The card is too short.
   - C `6`: The card uses the word recycling.
   - D `2`: The card is printed on paper.
   - Correct: A (`8`)
3. Which card is safe to start a recycling report?
   - A `5`: A 2019 post by coolkid99 says recycling is illegal in every state.
   - B `9`: The Report of Nothing says 400 percent of trash becomes gold.
   - C `1`: A kids' page from a government science site says recycling means turning old materials into new things. Check the date before you cite it.
   - D `7`: Dr. Notaperson at the University of Madeup found that one bottle saves 10,000 forests.
   - Correct: C (`1`)
4. The bot says: "Our town library opened in 1842. It has 12 books. It won the 2099 World Library Prize." Which reading is right?
   - A `6`: An old opening year can be real, but 12 books and a 2099 prize do not fit that story.
   - B `4`: 1842 is a month, not a year.
   - C `8`: The word library is always a red flag.
   - D `2`: Every old date is fake.
   - Correct: A (`6`)

### Room 2 — Hallucination Hunt (4729)

Print this bot paragraph (45 words) on the card and on the site:

"The school garden helps students. Students water the beds every Monday. The class grew tomatoes and beans last spring. A chart in the hallway shows 40 tomatoes. The bot adds that the garden once grew a 900-pound pumpkin. The chart does not show a pumpkin."

1. The point is: students take care of the garden. Which reason supports that point?
   - A `4`: Students water the beds every Monday.
   - B `7`: The garden once grew a 900-pound pumpkin.
   - C `2`: The hallway is near the office.
   - D `9`: Tomatoes are red.
   - Correct: A (`4`)
2. Which claim is not supported by the paragraph?
   - A `1`: The class grew tomatoes.
   - B `6`: The class grew beans.
   - C `7`: The garden grew a 900-pound pumpkin.
   - D `3`: A chart shows 40 tomatoes.
   - Correct: C (`7`)
3. Why can the bot sound sure and still be wrong?
   - A `2`: It states the pumpkin fact in a sure voice even though the chart does not show it.
   - B `5`: It uses the word garden.
   - C `8`: It is printed in black ink.
   - D `4`: Short sentences are always true.
   - Correct: A (`2`)
4. Which red flag is in the pumpkin sentence?
   - A `9`: A huge number with no evidence on the chart.
   - B `1`: The word pumpkin.
   - C `3`: The paragraph has more than one sentence.
   - D `6`: Monday is a weekday.
   - Correct: A (`9`)

### Room 3 — Prompt Repair Bay (5183)

1. The vague prompt is "Write about dogs." Which rewrite is strongest for a 4th grade report?
   - A `5`: Write a 4-sentence paragraph for 4th graders about how dogs help people. Use only facts you can check.
   - B `1`: Write about dogs.
   - C `8`: Write a long story about every dog in the world with no limit.
   - D `3`: Dogs.
   - Correct: A (`5`)
2. What should you add to "Tell me about space"?
   - A `6`: Your favorite color.
   - B `1`: Who it is for (4th grade) and how long it should be (one paragraph).
   - C `9`: The word please five times.
   - D `4`: A request for secrets about real people.
   - Correct: B (`1`)
3. Which prompt is more likely to return checkable facts?
   - A `2`: Write something.
   - B `7`: Make up a fun fact.
   - C `8`: Explain one moon fact for a 4th grade science-fair poster. One paragraph. Facts only.
   - D `4`: Say anything about the moon in a silly voice.
   - Correct: C (`8`)
4. A classmate wrote "Do my homework." What is the responsible fix?
   - A `9`: Ask the bot to invent a citation.
   - B `6`: Ask for the whole essay with your name on it.
   - C `3`: Ask for a 4-bullet fact list you will read and check, then write your own sentences.
   - D `1`: Ask the bot to pretend it is your teacher.
   - Correct: C (`3`)

### Room 4 — Cite or Toss Desk (6294)

1. Which source can you cite for a bee report?
   - A `6`: Kids' encyclopedia page, author listed, year 2023, explains bee jobs with a diagram.
   - B `2`: A comment that says "bees are fake" with no name.
   - C `9`: A bot paragraph with no author and a made-up study name.
   - D `4`: A candy ad that says bees love this snack.
   - Correct: A (`6`)
2. A source has no author and no date. What should you do?
   - A `8`: Cite it because it is on a screen.
   - B `2`: Toss it or find a better source.
   - C `5`: Type your own name as the author.
   - D `7`: Use it if the font is large.
   - Correct: B (`2`)
3. Which question belongs on a 4th grade credibility check?
   - A `1`: Is the picture pretty?
   - B `3`: Did my friend share it?
   - C `9`: Who wrote it, and when?
   - D `6`: Is it the longest page?
   - Correct: C (`9`)
4. Which classroom rule is the responsible one?
   - A `8`: Copy the bot answer and put your name on it.
   - B `2`: Share a friend's password so the bot can see their files.
   - C `4`: Check facts before you share them, cite the source, and do not pretend to be someone else.
   - D `6`: Ask the bot to make up a quote from a real author.
   - Correct: C (`4`)

## Scene state

Same lab bench in every still. Locked still is broken. Repaired still shows the fix.

| Room | Locked | Repaired |
|---|---|---|
| Glitch Gallery | One answer card sparking, text unreadable | Cards filed, spark gone |
| Hallucination Hunt | Evidence chart missing a row | Chart row filled |
| Prompt Repair Bay | Vague prompt card crumpled | Rewritten prompt card clipped to the board |
| Cite or Toss Desk | Source cards in one messy pile | Cards sorted into Cite and Toss trays |

Celebration art: the lab door open, robot mascot holding a checked card. No chat window, no logos, no purple glow.

## Teacher PDF

Include an AI Output Card Pack: the room 2 paragraph and the four room-1 cards, printable, matching the site text. Teacher guide notes read-aloud for the paragraph.

## Content rules

- Exactly 4 challenges per room. Each challenge has 4 distinct digits. Room `code` is the correct digit sequence.
- No live AI. No links to ChatGPT, Gemini, Copilot, or account setup.
- School-safe topics only. No politics, no deepfakes of real people.
- Sanitize em dashes, smart quotes, ellipsis, and bullets to ASCII before PDF text.
- Replace every scaffold `TODO` before QA.
- SEO tags: 4th grade AI literacy escape room, digital citizenship, fake facts, prompt writing, sources, ISTE, RI.4.8, no prep.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "The Prompt That Went Wrong" --grade "4th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, `standards_framework: ISTE`, and images (`enabled: true`, `provider: cursor_grok`, `style: flat_educational_hybrid`).
Add per-room `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`, plus `scene_prompts.py`.
Accept hero, room1-4, celebration, and locked unlock stills before QA. Do not ship the card layout.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/prompt-went-wrong-g4 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/prompt-went-wrong-g4/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
