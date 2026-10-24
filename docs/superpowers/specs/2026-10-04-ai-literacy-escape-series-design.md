# AI Literacy Escape Room Series — Design Spec

**Date:** 2026-10-04  
**Status:** Plan locked. Grade handoffs written 2026-10-04. Flagships for grades 4–8 are complete. Minis stay deferred — one new agent per SKU.  
**Related:** `docs/plans/ai-literacy-escape-series-plan.html`, `docs/plans/ai-literacy-skus/grade-4/` through `grade-8/`

## Stage 1 research note

- **Category:** AI literacy / digital citizenship digital escape rooms, grades 4–8.
- **Competition:** LOW. TPT has Common Sense lesson packs, AI prompt guides, and generic digital citizenship worksheets. Almost no hosted Google Site escapes with printed AI-output cards and no live student AI accounts.
- **Gap:** Teachers need responsible-AI instruction that fits advisory, ELA, library/media, and computer lab blocks. Differentiator: gamified 4×4 escape, self-paced hosted site, print + digital twin, **zero live AI required in class**.
- **Price:** $8.99 flagship · $6.99 minis · bundle listing ~$24.99 after flagship + 3 minis ship.
- **Trend fit:** TPT 2026 AI literacy trend; ISTE Digital Citizen 1.2; Common Sense AI guidance; CCSS ELA reading-information crosswalk.
- **Exclude:** No AI literacy SKU in `PRODUCTS.md`. Do not require student ChatGPT accounts. Do not ship generic "what is AI?" trivia without critical evaluation tasks.

## Decisions

| Decision | Choice |
|---|---|
| Lineup | 1 flagship + 3 optional minis per grade (Topics Model for four AI literacy pillars) |
| Grade split | Separate handoffs for grades 4, 5, 6, 7, and 8. Do not ship one Grades 4-8 listing. |
| Themes | Shared Spark Lab setting; each SKU has its own accent |
| Delivery | `google_site` with `challenge_layout: scene_overlay` |
| Pacing | Flagship: 4 rooms × 4 challenges, ~40–45 min. Minis: 1 room × 4 locks, ~25–30 min |
| Build order | Inside one named grade: 01 The Prompt That Went Wrong, then minis 02-04 if that flagship's sell-through warrants |
| Bundle | One listing-only bundle per grade after that grade's four SKUs ship; no mega-room |
| Safety | Printed AI-output cards only — teachers print sample "bot answers"; students analyze, never generate |
| This phase | Plan artifacts only — no scaffolds until a SKU is named |

## SKU lineup

Same four titles in every grade. Slugs gain a grade suffix (`prompt-went-wrong-g4`, `bot-or-not-mini-g6`). Handoffs live in `docs/plans/ai-literacy-skus/grade-N/`.

| Grade | Reading standard | Flagship handoff | Status |
|---|---|---|---|
| 4 | RI.4.8, W.4.8 | `docs/plans/ai-literacy-skus/grade-4/01-the-prompt-that-went-wrong.md` | Complete 2026-10-15 (`~/tpt_product45`) |
| 5 | RI.5.8, W.5.8 | `docs/plans/ai-literacy-skus/grade-5/01-the-prompt-that-went-wrong.md` | Complete 2026-10-19 (`~/tpt_product46`) |
| 6 | RI.6.8, W.6.8 | `docs/plans/ai-literacy-skus/grade-6/01-the-prompt-that-went-wrong.md` | Complete 2026-10-21 (`~/tpt_product47`) |
| 7 | RI.7.8, W.7.8 | `docs/plans/ai-literacy-skus/grade-7/01-the-prompt-that-went-wrong.md` | Complete 2026-10-23 (`~/tpt_product48`) |
| 8 | RI.8.8, W.8.8 | `docs/plans/ai-literacy-skus/grade-8/01-the-prompt-that-went-wrong.md` | Complete 2026-10-24 (`~/tpt_product49`) |

| # | Title | Focus |
|---|---|---|
| 1 | The Prompt That Went Wrong | Full AI literacy (hallucinations, prompts, sources). 4 rooms. $8.99 |
| 2 | Bot or Not Mini | Detect AI-style vs human-written snippets. 1 room. $6.99 |
| 3 | Cite or Toss Mini | Source credibility triage. 1 room. $6.99 |
| 4 | Bias in the Training Data Mini | Missing or uneven training examples. 1 room. $6.99 |

The root files `docs/plans/ai-literacy-skus/01-` through `04-` are the retired grades 4-8 band. Do not scaffold them.

Grade 4-5 passages stay short enough to read aloud. Grade 6 separates supported from unsupported claims. Grade 7 judges relevance and sufficiency. Grade 8 cuts evidence that can be true and still irrelevant. Bias minis use missing examples (weather, hobbies, formats, school places). No demographic stereotypes.

## Standards framework

Primary: **ISTE Standards for Students 2024** (Digital Citizen 1.2, Knowledge Constructor 1.3).  
Crosswalk (teacher guide only): that grade's CCSS ELA reading-information standard and, on the flagship and cite mini, the matching writing-research standard (RI.4.8 with W.4.8 through RI.8.8 with W.8.8).

**pe_strip:** copy the YAML list from the grade handoff. Do not put two grades' codes on one product. Do not join codes in the spec. Teacher guide explains ISTE + CCSS mapping; `standards_framework: ISTE` in spec.

Grade 6 flagship example:

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
  - "RI.6.8"
  - "W.6.8"
```

## Learning objectives (flagship)

1. Distinguish invented facts from verifiable claims in AI-style output samples.
2. Name at least three hallucination red flags (fake citations, wrong dates, invented statistics, confident tone without evidence).
3. Explain in one sentence why AI can sound correct while being wrong.
4. Rewrite a vague prompt by adding topic, audience, constraints, and desired format.
5. Choose the stronger of two prompts for accuracy and usefulness.
6. Evaluate a source using author, date, evidence, and purpose.
7. Sort claims into cite-worthy vs toss using a simple credibility checklist.
8. State one classroom rule for responsible AI use (verify, cite, privacy, no impersonation).

## Content rules (all SKUs)

- Exactly 4 challenges per room (flagship) or 4 locks (mini). Choices A–D use 4 distinct code digits. Room `code` is the digit sequence of correct answers, not a written response.
- **No live AI:** All "AI outputs" are pre-written printable cards in the teacher PDF and static text on the site. Never link students to ChatGPT, Gemini, or similar tools.
- Stems use middle-school-readable language; grades 4–5 may need teacher read-aloud for longer passages — keep passages under ~150 words.
- Scenarios stay secular and school-appropriate: research projects, science fair, news article, book report — no politics, no deepfakes of real people, no romance.
- Edit only `product_spec.yaml` and `escape_room_content.py` after scaffold.
- Never copy `*.py` between product folders. Scaffold from `~/tpt_product`.
- `pe_strip` is a YAML list.
- Listing title pattern: `[Grade band] + [skill] + Digital Escape Room | AI Literacy [hook]`, ≤80 characters. Story names are cover-only. Set `seo.tpt_listing_title`.
- Sanitize em dashes, smart quotes, ellipsis, and bullets to ASCII before PDF text.
- Shared brand colors: ink `#1E293B`, electric `#0EA5E9`, caution `#F59E0B`, cream `#F8FAFC`. Avoid purple-glow "AI slop" aesthetics in art prompts.
- Set `challenge_layout: scene_overlay` before the first build.
- Each room needs unlock stills and videos per escape-room skill. Add `scene_prompts.py`.
- Images: `enabled: true`, `provider: cursor_grok`, `style: flat_educational_hybrid`. No logos, no chat UI screenshots, no real AI product branding in art.

## Independent build protocol

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Read only the assigned handoff under `docs/plans/ai-literacy-skus/grade-N/`.
3. From `~/tpt_product`, run `python3 scaffold_new_product.py "<Exact Title>" --grade "<N>th Grade" --subject "Digital Citizenship"`. Use the grade string in that handoff.
4. In the new folder, set `delivery_format: google_site` and replace every scaffold `TODO`.
5. Generate and accept hero, room1–4, celebration, and final images.
6. `python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build`
7. Deploy the student site only to `rb15297/<slug>/` with `.nojekyll`.
8. Set `google_site_url`, rebuild PDFs and thumbnails, re-QA, verify HTTP 200.
9. Ask before videos, Drive, and the TPT draft. Update `PRODUCTS.md` for this folder only.
10. Do not scaffold other series SKUs.

### Suggested prompt for a new agent

```text
Build the AI literacy escape room using only
~/tpt_product/docs/plans/ai-literacy-skus/grade-6/01-the-prompt-that-went-wrong.md
and the tpt-escape-room-template skill. Do not build other SKUs.
```
