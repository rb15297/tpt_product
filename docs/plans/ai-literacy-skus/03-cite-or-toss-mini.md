# Agent Handoff — Cite or Toss Mini (AI Literacy)

**Do not scaffold this file.** It is the retired grades 4-8 band. Build `docs/plans/ai-literacy-skus/grade-N/03-cite-or-toss-mini.md` instead.

**Series:** AI Literacy Escape Rooms  
**Build this SKU only.** Do not scaffold or build other series products.

**Phase 2 mini** — ship after flagship unless the human overrides.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff + `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build google_site chain, deploy Pages, update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Cite or Toss Mini |
| Subtitle | Source Credibility Triage Mini Escape |
| Grade / Subject | Grades 4-8 / Digital Citizenship |
| Framework | ISTE + CCSS ELA crosswalk |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `cite-or-toss-mini` |
| `seo.tpt_listing_title` | Media Literacy Mini Escape Room \| Cite or Toss Sources |
| Theme | Spark Lab citation desk |
| Tagline | The research deadline is tonight! Sort four suspicious sources into CITE or TOSS before Spark Lab locks the library! |
| Suggested palette | Ink `#1E293B`, library teal `#0D9488`, stamp red `#DC2626` |
| Theme icons | Book · Link · Calendar · Checkmark |

## Standards

```yaml
pe_strip:
  - "ISTE 1.3"
  - "RI.6.8"
  - "RI.7.8"
  - "W.6.8"
```

## Room outline (1 x 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Citation Desk | Four source cards (kid encyclopedia, dated blog, AI paragraph with no author, peer-reviewed abstract snippet simplified); pick cite vs toss using author/date/evidence/purpose |

## Content rules

- **1 room**, 4 challenges; ~25-30 minutes.
- Use simplified source metadata labels students can scan quickly.
- No live AI. No real URLs that could break — describe sources on cards.
- Do not reuse flagship Room 4 stems verbatim.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Cite or Toss Mini" --grade "Grades 4-8" --subject "Digital Citizenship"
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before videos, Drive, and listing.
