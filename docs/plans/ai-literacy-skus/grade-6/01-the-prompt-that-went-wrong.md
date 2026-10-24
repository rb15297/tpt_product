# Agent Handoff — The Prompt That Went Wrong (6th Grade)

**Series:** AI Literacy Escape Rooms, 6th grade  
**Build this SKU only.** Do not scaffold other grades or other SKUs in this grade.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | The Prompt That Went Wrong |
| Subtitle | 6th Grade AI Literacy Digital Escape Room |
| Grade / Subject | 6th Grade / Digital Citizenship |
| Framework | ISTE (`standards_framework: ISTE`; CCSS in the teacher guide only) |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `prompt-went-wrong-g6` |
| `seo.tpt_listing_title` | 6th Grade AI Literacy Digital Escape Room \| Fix the Prompt |
| Theme | Spark Lab research hub (answer bot glitch) |
| Tagline | Spark Lab's answer bot padded the water-cycle board! Separate supported claims, repair the prompt, and triage the sources! |
| Suggested palette | Ink `#1E293B`, electric `#0EA5E9`, caution `#F59E0B`, cream `#F8FAFC` |
| Theme icons | Glitch · Prompt · Source · Shield |
| `hero_prompt_extra` | school science fair water cycle board friendly robot blue amber slate warning lights no purple glow no chatbot logo no text |

Story name is cover-only. Listing title is the SEO line above.

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
  - "RI.6.8"
  - "W.6.8"
```

**standards_list:** ISTE 1.2, ISTE 1.3, CCSS RI.6.8, W.6.8 (teacher guide only).

6th grade job: separate claims that have reasons from claims that do not. Prompt repairs name topic, audience, constraints, and format.

## Room outline (4 x 4 challenges)

| Room | Name | Code | Job |
|---|---|---|---|
| 1 | Glitch Gallery | 5294 | Invented study, impossible date, unsafe statistic |
| 2 | Hallucination Hunt | 7163 | Supported vs unsupported claims in one summary |
| 3 | Prompt Repair Bay | 4381 | Topic, audience, constraints, format |
| 4 | Cite or Toss Desk | 8527 | Author, date, evidence, purpose |

### Room 1 — Glitch Gallery (5294)

1. Which science-fair sentence is an invented fact?
   - A `5`: The Spark Journal of Imaginary Weather, dated 2025, says the water cycle was invented by a robot in 2001.
   - B `2`: A kids' earth-science page says water evaporates when it is heated.
   - C `9`: Clouds are made of tiny water drops.
   - D `4`: Rain falls when drops get heavy.
   - Correct: A (`5`)
2. Which red flag is on this card: "See page 400 of our 12-page booklet. Study date: April 31."?
   - A `8`: The card is about water.
   - B `2`: A 12-page booklet has no page 400, and April 31 is not a date.
   - C `6`: Evaporation is a vocabulary word.
   - D `9`: Science fairs use project boards.
   - Correct: B (`2`)
3. Which card is a safe place to start a water fact?
   - A `1`: User rainking says oceans are made of soda.
   - B `7`: A bot line says 1000 percent of rain falls upward.
   - C `9`: A government kids' water page, dated, says most of Earth's water is in the oceans. Open that page before you cite a number.
   - D `3`: Dr. Notaperson says one cloud holds a swimming pool for the whole state, with no source.
   - Correct: C (`9`)
4. The bot says: "The water cycle has four common steps: evaporation, condensation, precipitation, and collection. Our class cloud held 14 million gallons. The fair is on Friday." Which reading is right?
   - A `4`: The four step names can be checked in a textbook, but 14 million gallons for a class cloud is an invented statistic.
   - B `6`: Friday is not a day.
   - C `8`: Every step name is fake.
   - D `1`: A science fair cannot study water.
   - Correct: A (`4`)

### Room 2 — Hallucination Hunt (7163)

Print this summary (112 words):

"Spark Lab's bot wrote this for the science fair. The water cycle moves water from place to place. Heat from the sun evaporates water from puddles and lakes. Water vapor cools and condenses into clouds. When drops get heavy, they fall as precipitation. Our class measured a puddle for three days. Day 1 was 4 cm deep. Day 2 was 2 cm deep. Day 3 was 1 cm deep. The chart is on the project board. The bot also says the puddle lost 90 percent of its water in one hour and that this proves every drought in the state. The chart does not show a one-hour loss or a state drought."

1. Which claim does the chart support?
   - A `7`: The puddle was 4 cm, then 2 cm, then 1 cm across three days.
   - B `1`: The puddle lost 90 percent in one hour.
   - C `6`: This proves every drought in the state.
   - D `3`: The sun is a planet.
   - Correct: A (`7`)
2. Which claim is not supported?
   - A `4`: Heat from the sun evaporates water.
   - B `1`: The puddle lost 90 percent of its water in one hour.
   - C `8`: Day 3 was 1 cm deep.
   - D `5`: Precipitation is water falling.
   - Correct: B (`1`)
3. Why can the drought sentence sound correct and still be wrong?
   - A `2`: It uses the word water.
   - B `9`: It is the last sentence.
   - C `6`: It jumps from one puddle chart to every drought, and nothing in the summary supports that jump.
   - D `3`: Charts are always wrong.
   - Correct: C (`6`)
4. Which pair of red flags is in the unsupported sentences?
   - A `3`: A precise percent the chart does not show, and a claim much bigger than the evidence.
   - B `8`: The words day and chart.
   - C `5`: The summary has more than two sentences.
   - D `1`: Evaporation is mentioned.
   - Correct: A (`3`)

### Room 3 — Prompt Repair Bay (4381)

1. Vague prompt: "Write about water." Which rewrite is strongest?
   - A `4`: Explain the water cycle for a 6th grade science-fair board. Four labeled steps. 120 words or fewer. Facts a textbook could support.
   - B `3`: Write about water.
   - C `8`: Write a fantasy where the puddle talks and invents new science.
   - D `1`: Water.
   - Correct: A (`4`)
2. Which addition is a constraint, not just a topic?
   - A `6`: The topic is water.
   - B `3`: Limit it to 120 words and only steps you can point to in a source.
   - C `9`: Add more adjectives.
   - D `2`: Ask for a surprise ending that changes the facts.
   - Correct: B (`3`)
3. Which prompt is stronger for accuracy?
   - A `5`: Tell me something cool about clouds.
   - B `2`: Make up a record rainfall for our town.
   - C `8`: Compare two sources on how clouds form. Name each source. Say if they agree. Audience: 6th grade. One paragraph.
   - D `7`: Write my board for me.
   - Correct: C (`8`)
4. What is missing from "Write a paragraph about condensation"?
   - A `9`: Nothing. It already has an audience and a limit.
   - B `4`: A password.
   - C `6`: Emojis.
   - D `1`: The audience, the length, and a rule to use checkable facts.
   - Correct: D (`1`)

### Room 4 — Cite or Toss Desk (8527)

1. Which source can you cite for the four step names?
   - A `8`: Earth-science textbook chapter, author and 2018 copyright, diagram of the water cycle.
   - B `5`: Anonymous comment: "droughts are fake."
   - C `2`: Bot paragraph with a made-up journal name.
   - D `7`: A bottled-water ad.
   - Correct: A (`8`)
2. What should you do with the bottled-water ad?
   - A `1`: Cite it because it uses the word water.
   - B `5`: Toss it for a science report. Its purpose is to sell, not to explain the cycle.
   - C `9`: Cite it if the logo looks familiar.
   - D `4`: Cite it and ignore the purpose.
   - Correct: B (`5`)
3. Which item should you toss for a condensation paragraph?
   - A `6`: Textbook diagram of condensation, with author and date.
   - B `3`: Class notes that define condensation after you read that textbook.
   - C `2`: A 2010 sports article about a rainy game, with no explanation of condensation.
   - D `9`: A museum cloud page, author listed, 2021.
   - Correct: C (`2`)
4. Which classroom rule should the fair team post?
   - A `4`: If the bot sounds confident, skip checking.
   - B `1`: Let the bot impersonate the textbook author.
   - C `8`: Post a friend's login so the bot can see their project.
   - D `7`: Verify the claim, cite the source, and keep private logins private.
   - Correct: D (`7`)

## Scene state

| Room | Locked | Repaired |
|---|---|---|
| Glitch Gallery | Project board sparking, one card unreadable | Board labeled, spark gone |
| Hallucination Hunt | Puddle chart with an extra invented row | Invented row crossed out |
| Prompt Repair Bay | Blank prompt slip | Slip lists topic, audience, limit, and format |
| Cite or Toss Desk | Ad mixed into the textbook pile | Ad in Toss, textbook in Cite |

Celebration: lab door open, robot next to a checked chart. No chat window, no logos, no purple glow.

## Teacher PDF

AI Output Card Pack: room 2 summary and room 1 cards, matching the site text.

## Content rules

- Exactly 4 challenges per room. 4 distinct digits per challenge. Room `code` is the correct digit sequence.
- No live AI. No chatbot links. School-safe topics only.
- ASCII in PDF text. Replace every scaffold `TODO`.
- SEO tags: 6th grade AI literacy escape room, hallucinations, prompt writing, sources, RI.6.8, ISTE, no prep.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "The Prompt That Went Wrong" --grade "6th Grade" --subject "Digital Citizenship"
cd ~/tpt_productN
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, `standards_framework: ISTE`, images (`enabled: true`, `provider: cursor_grok`, `style: flat_educational_hybrid`).
Add unlock stills, videos, and `scene_prompts.py`. Accept hero, room1-4, celebration, and locked stills before QA.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/prompt-went-wrong-g6 (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/prompt-went-wrong-g6/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
