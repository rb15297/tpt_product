# Agent Handoff — Feast Kitchen Energy Escape (4-PS3 / 5-PS3 mini)

**Series:** Fall 2026 seasonal minis  
**Build this SKU only.** Do not scaffold or build other catalog products.

## Cold-start instructions

1. Read `~/tpt_product/MEMORY.md`, `~/tpt_product/PRODUCTS.md`, and `.cursor/skills/tpt-escape-room-template/SKILL.md`.
2. Follow this handoff + the catalog brief:  
   `~/tpt_product/docs/plans/fall-2026-seasonal-catalog-plan.html`
3. Scaffold, author, build google_site chain, deploy Pages, update PRODUCTS.md for **this folder only**.

## Product identity

| Field | Value |
|---|---|
| Title | Feast Kitchen Energy Escape |
| Subtitle | Thanksgiving Energy Transfer Mini — 30 Minutes |
| Grade / Subject | 4th Grade / Science |
| Framework | NGSS |
| Price | $6.99 |
| Delivery | `google_site` (1 room × 4 locks) |
| Pages slug | `feast-kitchen-energy-escape` |
| Theme | Feast kitchen sunlight to table |
| Tagline | Restore the feast energy path from sunlight to the table before the Wednesday bell! |
| Suggested palette | Cranberry `#8B2E2E`, harvest gold `#D4A017`, cream `#F7F1E8` |
| Theme icons | Sun · Plant · Oven · Table |
| `hero_prompt_extra` | thanksgiving feast kitchen sunlight plants oven table energy path autumn harvest no collision |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "4-PS3"
  - "5-PS3"
```

**standards_list:** `4-PS3-2`, `5-PS3-1` (food-web heat/light only; no collision stems)

## Room outline (1 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Feast Energy Kitchen | Sun-to-plant; plate food web; heat vs light; broken path |

Locks: (1) sun-to-plant start, (2) food-web arrow on the feast plate, (3) heat vs light in the kitchen, (4) which path is broken.

## Content rules

- Exactly **1 room**, 4 challenges; A–D with **4 distinct digits**; room `code` = correct digit sequence.
- **30–40 minute hard cap.** Market as a Wednesday-before-break / sub-plan activity.
- Do not retell Ecosystem Energy Escape or Energy Circuit Breakout.
- Sanitize Unicode; replace all `TODO`.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Feast Kitchen Energy Escape" --grade "4th Grade" --subject "Science"
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
