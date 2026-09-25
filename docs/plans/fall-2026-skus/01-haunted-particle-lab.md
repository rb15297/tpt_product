# Agent Handoff — Haunted Particle Lab (5-PS1-1 mini)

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
| Title | Haunted Particle Lab |
| Subtitle | Halloween 5-PS1-1 Mini Escape — Particles vs Objects |
| Grade / Subject | 5th Grade / Science |
| Framework | NGSS |
| Price | $6.99 |
| Delivery | `google_site` (1 room × 4 locks) |
| Pages slug | `haunted-particle-lab` |
| Theme | Haunted lab shrink / potion before it explodes |
| Tagline | Shrink into the haunted lab — sort particles from objects and escape before the potion explodes! |
| Suggested palette | Eggplant `#2C1B3D`, pumpkin `#E07A1A`, lab green `#3BB273` |
| Theme icons | Flask · Particle · Potion · Lock |
| `hero_prompt_extra` | haunted science lab halloween pumpkin potion flask shrink students particles eggplant orange green no rogue AI |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "5-PS1"
  - "5-PS1-1"
```

**standards_list:** `5-PS1-1` (light dissolving support only; do not cover full 5-PS1-2/3/4)

## Room outline (1 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Potion Particle Bay | Particles vs objects; dissolving still there; gas spacing; SoR potion passage |

Locks: (1) particle vs object sort, (2) dissolving “disappeared?” model, (3) air-in-syringe / gas spacing, (4) ~120-word grade-level potion passage + main-idea digit.

## Content rules

- Exactly **1 room**, 4 challenges; A–D with **4 distinct digits**; room `code` = correct digit sequence.
- Compact stems; **25–35 minutes**.
- New puzzles only — do not reuse Matter Particle Lockdown or Tiny World Trek stems or the rogue-AI lab theme.
- Sanitize Unicode; replace all `TODO`.
- Listing must say print + Google Site twin.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Haunted Particle Lab" --grade "5th Grade" --subject "Science"
```

Set `delivery_format: google_site`, images enabled, SEO: Halloween science / 5-PS1-1 / no-prep October.

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
- Agent asks for celebration/final videos, then Drive, then listing (wait each time).
