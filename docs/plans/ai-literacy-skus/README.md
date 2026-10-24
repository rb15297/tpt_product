# AI Literacy SKU Handoffs

Self-contained briefs for **independent** escape-room builds. Each file is meant for a **new agent**. One grade and one SKU per agent.

The series is five grade listings (4th through 8th), not one grades 4-8 product. Each grade has its own stems, room codes, standards, and Pages slug.

## How to build one SKU

Start a new Cursor agent and paste:

```text
Build the AI literacy escape room using only
~/tpt_product/docs/plans/ai-literacy-skus/grade-N/0N-<slug>.md
and the tpt-escape-room-template skill. Do not build other SKUs.
```

Build order inside a grade: **01 flagship first**. Minis 02-04 only if the human asks after that flagship is live. Do not scaffold every grade at once.

## Grades

| Grade | Reading job | Flagship slug | Rooms |
|---|---|---|---|
| [grade-4](grade-4/01-the-prompt-that-went-wrong.md) | RI.4.8 name a reason that supports a point | `prompt-went-wrong-g4` | Glitch Gallery 3816, Hallucination Hunt 4729, Prompt Repair Bay 5183, Cite or Toss Desk 6294 |
| [grade-5](grade-5/01-the-prompt-that-went-wrong.md) | RI.5.8 match a reason to its point | `prompt-went-wrong-g5` | 9418, 8253, 1476, 3628 |
| [grade-6](grade-6/01-the-prompt-that-went-wrong.md) | RI.6.8 supported vs unsupported claims | `prompt-went-wrong-g6` | 5294, 7163, 4381, 8527 |
| [grade-7](grade-7/01-the-prompt-that-went-wrong.md) | RI.7.8 relevant and sufficient evidence | `prompt-went-wrong-g7` | 3648, 9172, 2856, 6419 |
| [grade-8](grade-8/01-the-prompt-that-went-wrong.md) | RI.8.8 irrelevant evidence inside an argument | `prompt-went-wrong-g8` | 7531, 2864, 4197, 5328 |

Each grade folder also has:

| File | Title | Price |
|---|---|---|
| `02-bot-or-not-mini.md` | Bot or Not Mini | $6.99 |
| `03-cite-or-toss-mini.md` | Cite or Toss Mini | $6.99 |
| `04-bias-in-the-training-data-mini.md` | Bias in the Training Data Mini | $6.99 |

Flagship price is $8.99. A grade bundle listing (~$24.99) waits until that grade's four SKUs have shipped. No mega-room.

## Series docs

- Plan brief: `../ai-literacy-escape-series-plan.html`
- Design spec: `../../superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`

The four files in this folder's root (`01` through `04` without a grade) are the old grades 4-8 band. Do not scaffold them.

## Safety rule (all SKUs)

**No live student AI accounts.** Every "AI output" is a pre-written printable card or static site text. Students analyze samples. They do not generate with ChatGPT or similar tools in class.
