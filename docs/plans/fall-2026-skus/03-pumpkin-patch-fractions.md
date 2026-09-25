# Agent Handoff — Pumpkin Patch Fractions (4.NF.A mini)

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
| Title | Pumpkin Patch Fractions |
| Subtitle | Harvest Fraction Equivalence Mini Escape |
| Grade / Subject | 4th Grade / Math |
| Framework | CCSS-M |
| Price | $6.99 |
| Delivery | `google_site` (1 room × 4 locks) |
| Pages slug | `pumpkin-patch-fractions` |
| Theme | Pumpkin museum / harvest festival |
| Tagline | Close the pumpkin museum before the harvest festival — pick the equivalent pumpkin for each lock! |
| Suggested palette | Forest green `#2D6A4F`, pumpkin `#E07A1A`, cream `#F7F1E8` |
| Theme icons | Pumpkin · Pie · Balance · Lock |
| `hero_prompt_extra` | pumpkin patch harvest museum pie charts equivalent fractions green orange cream no operations |

## Standards

**pe_strip (list):**
```yaml
pe_strip:
  - "4.NF"
  - "4.NF.A.1"
  - "4.NF.A.2"
```

**standards_list:** `4.NF.A.1`, `4.NF.A.2`

**Limits:** Denominators 2, 3, 4, 5, 6, 8, 10, 12. Equivalence and ordering only — not fraction operations.

## Room outline (1 × 4 challenges)

| Room | Name | Focus |
|---|---|---|
| 1 | Pumpkin Equivalence Barn | Equivalent pumpkins; pie charts; benchmarks; order three |

Locks: (1) equivalent-fraction pumpkin pick, (2) pie-chart = fraction match, (3) benchmark 0 / 1/2 / 1, (4) order three pumpkins.

## Content rules

- Exactly **1 room**, 4 challenges; A–D with **4 distinct digits**; room `code` = correct digit sequence.
- Compact stems; **~30 minutes**.
- Do not copy Fraction Balance Escape items. Do not market as 5th-grade operations.
- Sanitize Unicode; replace all `TODO`.

## Scaffold

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Pumpkin Patch Fractions" --grade "4th Grade" --subject "Math"
```

## Done when

- Post-build QA OK, Pages HTTP 200, PRODUCTS.md updated for this folder only.
