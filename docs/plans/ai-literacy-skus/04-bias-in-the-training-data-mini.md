# Agent Handoff — Bias in the Training Data Mini (AI Literacy)

**Do not scaffold this file.** It is the retired grades 4-8 band. Build `docs/plans/ai-literacy-skus/grade-N/04-bias-in-the-training-data-mini.md` instead.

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
| Title | Bias in the Training Data Mini |
| Subtitle | Algorithmic Bias Mini Escape for Grades 6-8 |
| Grade / Subject | Grades 6-8 / Digital Citizenship |
| Framework | ISTE |
| Price | $6.99 |
| Delivery | `google_site` (1 room x 4 locks) |
| Pages slug | `bias-in-the-training-data-mini` |
| `seo.tpt_listing_title` | AI Bias Mini Escape Room \| Training Data Fairness |
| Theme | Spark Lab dataset vault |
| Tagline | Spark Lab's picture sorter learned from a lopsided dataset — fix the fairness filters before the vault locks! |
| Suggested palette | Ink `#1E293B`, vault purple-gray `#475569`, fairness green `#22C55E` |
| Theme icons | Database · Scale · Image · Filter |

## Standards

```yaml
pe_strip:
  - "ISTE 1.2"
  - "ISTE 1.3"
```

## Room outline (1 x 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Dataset Vault | Four scenarios about training data gaps (weather photos missing snow, job titles skewed, languages underrepresented, one hobby over-sampled); pick the bias fix or the harmful outcome |

## Content rules

- **1 room**, 4 challenges; ~25-30 minutes.
- Age-appropriate bias examples only — no demographic stereotypes, no political topics.
- Explain bias as "missing or uneven examples in training data," not moral judgment of individuals.
- No live AI.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Bias in the Training Data Mini" --grade "Grades 6-8" --subject "Digital Citizenship"
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Ask before videos, Drive, and listing.
