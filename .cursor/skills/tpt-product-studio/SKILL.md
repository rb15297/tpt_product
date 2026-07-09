---
name: tpt-product-studio
description: >
  Teachers Pay Teachers product research and planning pipeline — market research,
  Lavish HTML plan review (lavish-axi), opportunity ranking, and product_spec.yaml
  planning for a brand-new resource. Use when the user says "create a new TPT product",
  "run market research for TPT", "plan a new resource", or wants research-to-plan for
  a new listing. NOT for rebuilding an existing escape room — use
  tpt-escape-room-template for "run tpt workflow" / build+QA.
---

# TPT Product Studio

## Scope

This skill covers **research + planning** only. For escape rooms, hand off to
`tpt-escape-room-template` after Stage 2.

Before planning, read `~/tpt_product/MEMORY.md` and `~/tpt_product/PRODUCTS.md`
(or the active product's copies) so you do not repeat shipped titles.

## Forbidden

- Do NOT copy `*.py` between product folders — use `scaffold_new_product.py`
- Do NOT create or use `PRODUCT_SPEC.md` — plan into `product_spec.yaml` fields
- Do NOT patch hardcoded titles/grades/colors/filenames into `build_*.py`

---

## Stage 1: Market research (web)

Research with web tools:

1. Top-selling TPT categories (seasonal awareness)
2. Underserved niches with high demand, low competition
3. Pricing sweet spots by resource type
4. Premium-commanding formats (escape rooms, units, bundles)
5. Grade bands: oversaturated vs underserved
6. Seasonal trends for the current month

Deliver a ranked **TOP 5** with: idea, grade band, subject, format, estimated
price, rationale, competition (LOW/MEDIUM/HIGH). Exclude titles already in
`PRODUCTS.md`.

### Spring 2026 reference findings

- K–5 oversaturated; 6–8 underserved; 9–12 most underserved
- SEL is a top teacher concern (TPT educator survey)
- End-of-year (May–June) peak; test prep peaks April–May
- Premium formats: complete units ($10–16), escape rooms ($7–10), no-prep packs ($4–8)
- Dual format (print PDF + Google Slides) justifies $1–3 premium
- "No-prep, click-and-assign" remains a top teacher priority

---


---

## Stage 1.5: Lavish HTML plan (human review)

After Stage 1 (and before scaffolding), present the chosen plan as an interactive
HTML brief the human can annotate. Prefer **lavish-axi** when Node/`npx` is available.

### Steps

1. Write `docs/plans/<slug>-plan.html` under the template or new product folder
   (create `docs/plans/` if needed). Include: title options, grade/subject, price,
   standards/`pe_strip`, 4-room outline, SEO tags, competition rationale, and a
   clear Approve / Revise call-to-action.
2. Open for review:
   ```bash
   npx -y lavish-axi docs/plans/<slug>-plan.html
   ```
3. Poll for feedback until the human ends the session or approves:
   ```bash
   npx -y lavish-axi poll docs/plans/<slug>-plan.html
   ```
4. Apply revisions, rewrite the HTML if needed, reopen/poll again.
5. Only after approval: run Stage 2 handoff (`scaffold_new_product.py` + spec/content edits).

### Fallback (no Node / lavish unavailable)

Write the same brief as markdown in chat (or `docs/plans/<slug>-plan.md`) and wait
for explicit human approval before scaffolding. Do not skip the approval gate.

### Design notes for the HTML brief

- Self-contained HTML (CDN Tailwind/DaisyUI OK — `npx -y lavish-axi design` for the fallback kit).
- Match educational/TPT product energy; avoid generic purple-glow AI aesthetics.
- Keep one primary recommendation + 2–4 alternatives the human can pick.
- Open the `plan` playbook when using lavish: `npx -y lavish-axi playbook plan`

## Stage 2: Plan into the spec

Select the #1 opportunity. Plan into **`product_spec.yaml` fields** (not a
markdown spec file) plus a room/module outline:

- Full product title (catchy, searchable)
- Grade, subject, resource type, format, suggested price
- Learning objectives (7–10 measurable)
- Standards (NGSS/CCSS academic; ASCA/CASEL for SEL)
- Structure: for escape rooms, 4 rooms × 4 challenges with digit codes
- Design: color palette, theme icons, tagline
- SEO description and tags
- `pe_strip` as a **list** of PE codes (do not join)
- `output_files` filenames

### Escape room handoff

After planning **and human approval** (Lavish or markdown fallback):

1. From `~/tpt_product`, run `python3 scaffold_new_product.py "Title" --grade "..." --subject "..."`
2. Edit `product_spec.yaml` + `escape_room_content.py` in the new `~/tpt_productN`
3. Follow `tpt-escape-room-template` for the build chain:
   `python3 build_slides.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build`

Do not attempt a full custom build inside this skill.

---

## Durable pitfalls

1. Always use `python3`, not `python`
2. **fpdf2 Unicode** — sanitize em-dashes, smart quotes, ellipsis, bullets to ASCII before PDF text
3. **Dense PDF pages** — teacher guide standards/answer-key pages can overlap; visually verify after build
4. Prefer exactly **4 challenges per room**, each with 4 distinct choice digits; room `code` = correct-answer digit sequence
5. fpdf2 `ln=` DeprecationWarnings are harmless — ignore

---

## Pricing reference

| Type | Range |
|---|---|
| Single activity/worksheet | $2.95–$3.95 |
| Multi-activity no-prep pack | $4.95–$6.95 |
| Digital escape room | $7–$10 |
| Complete 2-week unit (print+digital) | $11.95–$15.95 |
| Year-long bundle | $20–$35+ |

---

## Completion summary

After research + plan (and handoff if escape room), report:

- Chosen title, grade, subject, format, suggested price
- Why this product (research rationale)
- Plan artifact path (`docs/plans/...`) and approval status (Lavish / markdown)
- Spec/content files edited (or scaffold path)
- Standards alignment and SEO tags
- Next step: build via `tpt-escape-room-template` if not already run
