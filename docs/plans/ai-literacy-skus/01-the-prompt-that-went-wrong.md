# Agent Handoff — The Prompt That Went Wrong (AI Literacy flagship)

**Do not scaffold this file.** It is the retired grades 4-8 band. Build a grade handoff under `docs/plans/ai-literacy-skus/grade-4/` through `grade-8/` instead.

**Series:** AI Literacy Escape Rooms  
**Build this SKU only.** Do not scaffold or build other series products.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff and the series design spec:  
   `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`
3. Scaffold, author, build the google_site chain, deploy Pages, and update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | The Prompt That Went Wrong |
| Subtitle | Grades 4-8 AI Literacy Digital Escape Room |
| Grade / Subject | Grades 4-8 / Digital Citizenship |
| Framework | ISTE (+ CCSS ELA crosswalk in teacher guide) |
| Price | $8.99 |
| Delivery | `google_site` |
| Pages slug | `the-prompt-that-went-wrong` |
| `seo.tpt_listing_title` | AI Literacy Digital Escape Room \| Spot Hallucinations Fix Prompts |
| Theme | Spark Lab research hub (answer bot glitch) |
| Tagline | Spark Lab's answer bot broke loose! Spot fake facts, fix broken prompts, and sort sources before the glitch spreads! |
| Suggested palette | Ink `#1E293B`, electric `#0EA5E9`, caution `#F59E0B`, cream `#F8FAFC` |
| Theme icons | Glitch · Prompt · Source · Shield |
| `hero_prompt_extra` | school research lab holographic displays friendly robot mascot spark cables warning lights blue amber slate no purple glow no chatgpt logo no text |

## Standards

**pe_strip (list):**

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
  - "RI.6.8"
  - "RI.7.8"
  - "W.6.8"
```

**standards_list:** ISTE 1.2 Digital Citizen, ISTE 1.3 Knowledge Constructor, CCSS RI.6.8, RI.7.8, W.6.8 (crosswalk in teacher guide only)

## Room outline (4 x 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Glitch Gallery | Spot invented facts in printed "AI answer" cards (wrong dates, fake stats, made-up experts) |
| 2 | Hallucination Hunt | Match claims to evidence; identify the unsupported statement in a short bot paragraph |
| 3 | Prompt Repair Bay | Choose the best rewrite of vague prompts (add topic, audience, constraints, format) |
| 4 | Cite or Toss Desk | Triage snippets and sources: credible enough to cite vs toss (author, date, evidence, purpose) |

## Challenge design notes

- **Room 1:** Four cards labeled Bot Answer A–D. One contains a clearly invented fact (e.g., wrong year, fake study name). Digit = which card is unsafe to trust.
- **Room 2:** One ~120-word "bot summary" about a familiar school topic (volcanoes, recycling, local history). Four statements; one lacks support in the text.
- **Room 3:** Original prompt is vague ("Write about dogs"). Four rewrites; best adds audience + task + constraints (grade level, paragraph length, facts only).
- **Room 4:** Four mixed items (website snippet, AI paragraph, textbook line, social post). Pick which is cite-worthy for a research project.

Include **AI Output Card Pack** in teacher PDF: printable pages mirroring site stems so teachers can run offline or in pairs.

## Content rules

- Exactly 4 challenges per room. A-D choices with **4 distinct digits**. Room `code` is the correct digit sequence.
- **No live AI:** Pre-written samples only. No links to ChatGPT, Gemini, Copilot, or student account setup.
- Passages under ~150 words. Grades 4-5 may need read-aloud — note in teacher guide.
- School-safe scenarios only: science fair, book report, news for kids, history project. No deepfakes, politics, or impersonation lessons.
- Compact stems. Market as a **40-minute** advisory / library block.
- Sanitize fancy Unicode for fpdf2.
- Replace all scaffold `TODO` before QA.
- SEO tags: AI literacy escape room, digital citizenship, hallucination, prompt writing, source credibility, media literacy, ISTE, grades 4-8, no prep.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "The Prompt That Went Wrong" --grade "Grades 4-8" --subject "Digital Citizenship"
cd ~/tpt_productN   # use the folder scaffold creates
```

Set `delivery_format: google_site`, `challenge_layout: scene_overlay`, and images (`cursor_grok`, `flat_educational_hybrid`).
Add per-room unlock stills/videos and `scene_prompts.py`.
Accept hero, scenes, and locked unlock stills before QA. Do not ship the card layout.

## Build chain (mandatory)

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# Deploy output/{site_dir}/ to rb15297/the-prompt-that-went-wrong (.nojekyll, student site only)
# Set google_site_url: https://rb15297.github.io/the-prompt-that-went-wrong/
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before unlock videos, Drive publish, and the TPT listing draft.
