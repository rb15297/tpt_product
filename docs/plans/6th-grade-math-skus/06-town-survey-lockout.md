# Agent Handoff — Town Survey Lockout (6.SP)

**Series:** 6th Grade Math Escape Rooms (Maple Creek Lockdown)
**Build this SKU only.** Do not scaffold or build other series products.

Copy the Mall Lockout shape. Do not copy its food court and kiosk items.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and the series design spec:
   `~/tpt_product/docs/superpowers/specs/2026-10-04-6th-grade-math-escape-series-design.md`
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Town Survey Lockout |
| Subtitle | 6th Grade Statistics and Data Displays Escape Room |
| Grade / Subject | 6th Grade / Math |
| Framework | CCSS-M |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `town-survey-lockout` |
| `seo.tpt_listing_title` | 6th Grade Statistics Digital Escape Room \| CCSS 6.SP |
| Theme | Maple Creek town hall survey office |
| Tagline | A rogue AI agent scrambled the town hall locks during civics and data day. Override each zone to reveal a code. The records room opens when the four codes are entered in order. |
| Suggested palette | Ink `#1A2F4A` / navy `#1E4D6B`, accent berry `#7A4E6A`, cream `#F4EFE4`, room5 `#4E3044` |
| Theme icons | Cards · Dots · Center · Spread · RecordsRoom |
| `hero_prompt_extra` | small town hall survey office navy berry survey cards dot plot box plot records room padlock kiosk screen garbled numbers |

Prop: survey cards and the plots printed on them. Do not add a second survey or rogue-agent character portrait.

One incident. The class is locked inside the town hall survey office during civics and data day because a rogue AI agent scrambled four zone locks. Use for late spring or state-test review. The listing title stays the SEO line above.

## Standards

**pe_strip (list):**

```yaml
pe_strip:
  - "6.SP"
  - "6.SP.A.1"
  - "6.SP.A.2"
  - "6.SP.A.3"
  - "6.SP.B.4"
  - "6.SP.B.5"
```

**standards_list:** `6.SP.A.1`, `6.SP.A.2`, `6.SP.A.3`, `6.SP.B.4`, `6.SP.B.5`

Standards stay in the teacher PDF and `pe_strip`. They do not appear in hero copy or stems.

## Room outline (5 x 4 challenges)

| Room | Name | Beat | Job |
|---|---|---|---|
| 1 | Cards | Briefing | Which survey question is statistical. Item 1 is already sorted. |
| 2 | Dots | Scale | The same town survey, a larger card set. Read a dot plot, then a histogram. |
| 3 | Center | Twist | An outlier shows up. Choose mean or median for that set. |
| 4 | Spread | Trap | IQR and mean absolute deviation. Three choices describe the wrong spread. |
| 5 | RecordsRoom | Transmission | One five-number summary, then the box plot and one claim. Item 4 is the four room codes in order. |

Author these four challenges. Rooms 1-4 are one step. Only room 5 chains. Use a small data set students can compute by hand. Students choose the card, the plot, or the claim. They do not build a graph on the site.

1. Cards: (1) "How old is the mayor?" is already marked as not statistical; "How many hours did each volunteer log?" is the match they confirm. (2) pick the statistical question from four town survey questions. (3) pick the question that is not statistical. (4) another statistical question about the volunteer logs. Wrong choices ask about one person, or ask for a single count that does not vary.
2. Dots: one survey, more cards. (1) a dot plot of 6 values, one dot already read; what is another value? (2) describe the shape of that dot plot. (3) read a histogram of a larger set of the same logs. (4) describe the shape of that histogram. Wrong choices name a gap that is not there, or read the bar height as the data value.
3. Center: the set is small, then one outlier card is added. (1) mean of 4, 5, 5, 6, with the sum already shown as 20. (2) median of that same set. (3) a card of 20 is added; which measure moves more? (4) which measure better describes the volunteers after that card? Wrong choices say the median is pulled to 20, or average the outlier in as if it were typical.
4. Spread: the stem asks which sentence describes the spread. Three choices name the wrong measure or only restate the range. (1) interquartile range of a small set. (2) mean absolute deviation of that set. (3) which sentence compares the two. (4) an outlier is added; which spread sentence is still fair? The comparison is in words. A station-note sentence may remind them that the range is not the interquartile range.
5. RecordsRoom, one log: (1) from the five-number summary, what is the median? (2) what is the interquartile range of that same summary? (3) which box plot matches that summary, and which claim does it support? (4) the override key is the Cards, Dots, Center, and Spread codes in that order.

Item 2 uses the summary from item 1. Item 3 uses both.

## Scene state

Same survey cards and plots in every still. Locked still shows the rogue agent scrambled the prop. Repaired still shows the zone cleared.

| Room | Locked | Repaired |
|---|---|---|
| Cards | Cards face down and scrambled | Cards sorted into two stacks |
| Dots | Dot plot with dots off the line | Dots seated on the values |
| Center | Two summary cards swapped | Mean and median cards on the right stacks |
| Spread | Spread cards overlapping | IQR and MAD cards separated |
| RecordsRoom | Records room door locked, plot blank | Door open, box plot showing on the top card |

Celebration art is the open records room and the class leaving town hall. Not a generic cheer.

## Content rules

- Exactly 5 rooms and 4 challenges per room. A-D choices with **4 distinct digits**. Room `code` is the correct digit sequence, not the math answer.
- Rooms 1-4 are one step. Only room 5 is multi-step.
- Room 5 item 4 is not new math. Its correct choice text is the four room codes in order. Distractors reorder them or change one digit. The stem says to reopen the room that does not match.
- Stems are survey-card problems. The trap room asks which sentence describes the spread. It does not ask the student to name the mistake.
- A hard stem may include one station-note sentence. Do not add hint-card levels or a sort widget.
- `theme_icons` is `Cards · Dots · Center · Spread · RecordsRoom`.
- Market as **one class period** (20 items).
- Define `colors.room5`. Do not leave the scaffold at four room colors.
- Sanitize fancy Unicode for fpdf2.
- Replace all scaffold `TODO` before QA.
- SEO tags: 6th grade statistics escape room, mean median, box plot, 6.SP, digital escape room.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Town Survey Lockout" --grade "6th Grade" --subject "Math"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, and images (`cursor_grok`, `flat_educational_hybrid`).
Add `colors.room5`. Add per-room `unlock_still_only`, `unlock_locked_still`, `unlock_still`, and `unlock_video`, plus `scene_prompts.py`.
Accept `hero_wide.png`, `scenes/{id}.png`, `room1.png` through `room5.png`, and locked unlock stills before QA. Locked and repaired stills show the same prop. Do not ship the card layout.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/town-survey-lockout (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/town-survey-lockout/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
