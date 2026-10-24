# Agent Handoff — Bot or Not Mini (AI Literacy)

**Do not scaffold this file.** It is the retired grades 4-8 band. Build `docs/plans/ai-literacy-skus/grade-N/02-bot-or-not-mini.md` instead.

**Series:** AI Literacy Escape Rooms  
**Build this SKU only.** Do not scaffold or build other series products.

**Phase 2 mini** — ship only after flagship `01-the-prompt-that-went-wrong` is live unless the human overrides.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff + `~/tpt_product/docs/superpowers/specs/2026-10-04-ai-literacy-escape-series-design.md`.
3. Scaffold, author, build google_site chain, deploy Pages, update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Bot or Not Mini |
| Subtitle | AI vs Human Writing Detection Mini Escape |
| Grade / Subject | Grades 4-8 / Digital Citizenship |
| Framework | ISTE |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `bot-or-not-mini` |
| `seo.tpt_listing_title` | AI Literacy Mini Escape Room \| Bot or Not Writing Clues |
| Theme | Spark Lab inbox scanner |
| Tagline | Spark Lab flagged four mystery paragraphs — decide which ones sound human and which ones sound like a bot! |
| Suggested palette | Ink `#1E293B`, mint `#14B8A6`, caution `#F59E0B` |
| Theme icons | Inbox · Magnifier · Paragraph · Stamp |

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
  - "RI.6.8"
```

## Room outline (1 x 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Inbox Scanner Bay | Four short paragraphs on kid-friendly topics; locks test generic tone, missing specifics, repetitive structure, and overly perfect grammar |

## Content rules

- **1 room**, 4 challenges; distinct digits; ~25-30 minutes.
- No live AI. All paragraphs are author-written samples styled as "suspect" text.
- Do not reuse flagship Room 1 stems verbatim.
- Sanitize Unicode; replace all `TODO`.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Bot or Not Mini" --grade "Grades 4-8" --subject "Digital Citizenship"
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before videos, Drive, and listing.
