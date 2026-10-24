# Agent Handoff — The Prompt That Went Wrong (5th Grade)

**Series:** AI Literacy Escape Rooms, 5th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs in this grade.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | The Prompt That Went Wrong |
| Subtitle | 5th Grade AI Literacy Digital Escape Room |
| Grade / Subject | 5th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`; CCSS in the teacher guide only) |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `prompt-went-wrong-g5` |
| `seo.tpt_listing_title` | 5th Grade AI Literacy Digital Escape Room \| Match the Evidence |
| Theme | Spark Lab research hub (answer bot glitch) |
| Tagline | Spark Lab's answer bot mixed up the newspaper story! Match each reason to its point, fix the prompt, and sort the sources! |
| Suggested palette | Ink `#1E293B`, teal `#0D9488`, caution `#F59E0B`, cream `#F8FAFC` |
| Theme icons | Glitch · Prompt · Source · Shield |
| `hero_prompt_extra` | school research lab newspaper desk friendly robot teal amber slate warning lights no purple glow no chatbot logo no text |

Story name is cover-only. Listing title is the SEO line above.

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
  - "RI.5.8"
  - "W.5.8"
```

**standards_list:** ISTE 1.2, ISTE 1.3, CCSS RI.5.8, W.5.8 (teacher guide only).

5th grade job: tell which reason supports which point. Passages stay under 100 words.

## Room outline (4 x 4 challenges)

| Room | Name | Code | Job |
|---|---|---|---|
| 1 | Glitch Gallery | 9418 | Spot a fake study and a bad statistic |
| 2 | Hallucination Hunt | 8253 | Match reasons to two different points |
| 3 | Prompt Repair Bay | 1476 | Add audience and format |
| 4 | Cite or Toss Desk | 3628 | Check that evidence matches the claim |

### Room 1 — Glitch Gallery (9418)

1. Which planet-poster sentence is an invented fact?
   - A `6`: A 2021 kids' science page says Mars is a rocky planet.
   - B `9`: Dr. Lumen Park's study "Jelly Orbits" (published nowhere) says Mars is made of strawberry jam.
   - C `4`: Earth takes about 365 days to orbit the sun.
   - D `1`: The moon is smaller than Earth.
   - Correct: B (`9`)
2. The card says: "The recycling club collected 250 percent of the school's trash on February 30." Which red flag is strongest?
   - A `4`: February 30 is not a date, and 250 percent of all the trash cannot be collected from the same trash.
   - B `5`: The card mentions recycling.
   - C `8`: Percent signs are always fake.
   - D `3`: Clubs cannot collect anything.
   - Correct: A (`4`)
3. Which card is safe to use for a moon fact?
   - A `7`: coolkid99 writes that the moon is closer than the playground.
   - B `2`: The Report of Nothing says the moon was built in 2010.
   - C `1`: A museum kids' page, author listed, 2020, says the moon reflects sunlight.
   - D `6`: An ad says Moon Cereal makes you taller.
   - Correct: C (`1`)
4. The bot says the school newspaper started in 1998, has one reader, and won the 2088 World News Cup. Which reading is right?
   - A `8`: 1998 can be a real start year, but one reader and a 2088 prize fight the rest of the card.
   - B `1`: Every year before 2000 is fake.
   - C `5`: The word newspaper is a red flag.
   - D `9`: 2088 is fine because it is a big number.
   - Correct: A (`8`)

### Room 2 — Hallucination Hunt (8253)

Print this paragraph (80 words):

"The school newspaper ran a story with two points. Point A: the recycling club cut cafeteria trash. The reason for Point A is a four-week count: week 1 had 20 bags and week 4 had 12 bags. Point B: students kept the count themselves. The reason for Point B is that club members wrote the tally, not the bot. The bot then added that the club won a national prize in 1890. The newspaper story does not mention a prize."

1. Which reason supports Point A (trash went down)?
   - A `8`: Week 1 had 20 bags and week 4 had 12 bags.
   - B `2`: Club members wrote the tally.
   - C `5`: The club won an 1890 prize.
   - D `3`: Newspapers are printed on paper.
   - Correct: A (`8`)
2. Which reason supports Point B (students kept the count)?
   - A `1`: Week 4 had fewer bags.
   - B `2`: Club members wrote the tally, not the bot.
   - C `6`: 1890 is a year.
   - D `9`: The story has two points.
   - Correct: B (`2`)
3. Which sentence supports neither point?
   - A `4`: The bag count.
   - B `7`: The student tally.
   - C `5`: The club won a national prize in 1890.
   - D `1`: Point A is about trash.
   - Correct: C (`5`)
4. Why is the prize line a problem even though it sounds sure?
   - A `3`: The story never gives a reason or a source for that prize.
   - B `8`: 1890 is a small number.
   - C `6`: A sure voice means the fact was checked.
   - D `4`: Points cannot have reasons.
   - Correct: A (`3`)

### Room 3 — Prompt Repair Bay (1476)

1. Vague prompt: "Write about planets." Which rewrite is strongest?
   - A `1`: Write a 5-sentence news blurb for 5th graders about one Mars fact. Facts only. End with the source you would check.
   - B `4`: Write about planets.
   - C `7`: Write everything known about space.
   - D `6`: Planets are cool. Say that.
   - Correct: A (`1`)
2. Two prompts. Which is stronger for a science poster?
   - A `9`: Tell me stuff.
   - B `4`: List three checkable moon facts in a bulleted list for a 5th grade poster. No made-up numbers.
   - C `2`: Make the poster funny and wrong on purpose.
   - D `8`: Do the poster for me and sign my name.
   - Correct: B (`4`)
3. What did the stronger prompt add?
   - A `3`: A joke.
   - B `5`: A request to invent a scientist.
   - C `7`: Audience (5th grade), format (list), and a facts-only limit.
   - D `1`: More exclamation points.
   - Correct: C (`7`)
4. Which prompt asks the bot to do your thinking for you?
   - A `2`: Give me three questions I can research in the library.
   - B `8`: Show a sample sentence I will rewrite in my own words.
   - C `6`: Write my whole article and put my name on it.
   - D `9`: List words I should define before I draft.
   - Correct: C (`6`)

### Room 4 — Cite or Toss Desk (3628)

1. Claim: the club's trash bags went from 20 to 12. Which card's evidence matches that claim?
   - A `3`: The newspaper tally table printed with the story, dated May 2024, counted by the club.
   - B `6`: An ad for trash bags.
   - C `2`: A bot line about an 1890 prize.
   - D `8`: A comment with no name that says "trash is bad."
   - Correct: A (`3`)
2. A page has an author and a date, but the only fact is about soccer. You are writing about recycling. What do you do?
   - A `1`: Cite it. It has an author.
   - B `6`: Toss it for this report. The evidence is about a different point.
   - C `4`: Cite the soccer score as proof the bags went down.
   - D `9`: Change the author to the club's name.
   - Correct: B (`6`)
3. Which source fails the evidence check?
   - A `5`: Encyclopedia entry on recycling, author and year, explains what a tally is.
   - B `1`: Class data table that matches the numbers in the story.
   - C `2`: Bot paragraph that cites "Journal of Madeup Results, page 9999."
   - D `7`: Teacher-provided worksheet that shows the same bag counts.
   - Correct: C (`2`)
4. Which rule should the newspaper staff post?
   - A `4`: If a quote sounds sure, skip the source.
   - B `1`: Paste the bot story under a student's byline.
   - C `9`: Share the editor's password with the bot.
   - D `8`: Match each fact to a source, and do not invent a person who said it.
   - Correct: D (`8`)

## Scene state

| Room | Locked | Repaired |
|---|---|---|
| Glitch Gallery | Planet poster with a jam stain and a spark | Poster cleaned and labeled |
| Hallucination Hunt | Two point cards with strings crossed | Strings tied to the matching reasons |
| Prompt Repair Bay | Blank prompt slip | Slip shows audience and list format |
| Cite or Toss Desk | Soccer clipping mixed into the recycling file | Soccer clipping in Toss, tally in Cite |

Celebration: open lab door, robot holding a matched reason card. No chat window, no logos, no purple glow.

## Teacher PDF

AI Output Card Pack with the room 2 paragraph and room 1 cards. Note that 5th graders match a reason to a point, not only "true or false."

## Content rules

- Exactly 4 challenges per room. 4 distinct digits per challenge. Room `code` is the correct digit sequence.
- No live AI. No chatbot links. School-safe topics only.
- ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 5th grade AI literacy escape room, match evidence, RI.5.8, prompt writing, sources, ISTE, no prep.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "The Prompt That Went Wrong" --grade "5th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, `standards_framework: ISTE`, images (`enabled: true`, `provider: cursor_grok`, `style: flat_educational_hybrid`).
Add unlock stills, videos, and `scene_prompts.py`. Accept hero, room1-4, celebration, and locked stills before QA.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/prompt-went-wrong-g5 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/prompt-went-wrong-g5/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
