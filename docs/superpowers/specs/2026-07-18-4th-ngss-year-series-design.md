# 4th Grade NGSS Escape Room Year Series

**Date:** 2026-07-18  
**Status:** Approved — Units 1–5 shipped & QA pass (`~/tpt_product8`, `~/tpt_product9`, `~/tpt_product10`, `~/tpt_product12`, `~/tpt_product11`)  
**Repo:** `~/tpt_product` (canonical template) · Unit 1 at `~/tpt_product8` · Unit 2 at `~/tpt_product9` · Unit 3 at `~/tpt_product10` · Unit 4 at `~/tpt_product12`

## Problem

Create a full-year 4th grade NGSS digital escape room line (Google Site delivery), mirroring the shipped 5th-grade series pattern, while matching the official NGSS 4th Grade **Topics Model** (five bundles). Build Unit 1 first; plan Units 2–5 and a year-bundle listing.

## Decisions

| Decision | Choice |
|---|---|
| Year structure | **5 SKUs** — one per Topics Model bundle + listing-only year bundle |
| Unit 1 topic | Structure, Function & Information Processing (`4-LS1-1`, `4-LS1-2`) |
| Unit 1 theme | Rainforest Observation Station |
| Unit 1 working title | Rainforest Sensor Lockdown |
| Series branding | Shared cover/naming system; **unique setting per unit** |
| Delivery | `delivery_format: google_site` (+ PDFs, recording sheet, thumbnails) |
| Existing Waves product | Bundle 4 rebuilt as `~/tpt_product12` (Google Site); `~/tpt_product2` retained as legacy PPTX (superseded) |
| Pricing | $8.99 each · year bundle ~$33.99 (~25% off $44.95) |
| Build order | Plan year → Lavish approve → scaffold/build Unit 1 only first |

## Year SKU map

| # | Working title | Topics Model bundle | Theme | Status |
|---|---|---|---|---|
| 1 | Rainforest Sensor Lockdown | Structure, Function & Information Processing | Rainforest Observation Station | **Shipped** (`~/tpt_product8`) |
| 2 | Energy Circuit Breakout | Energy (intro) + Information Transfer | Power / signal station | **Shipped** (`~/tpt_product9`) |
| 3 | Collision Energy Crisis | Energy & Collisions (`4-PS3`) | Test track / crash lab | **Shipped** (`~/tpt_product10`) |
| 4 | Waves Signal Lockdown — Waves & Information Transfer | Waves & tech for information (`4-PS4` / `4-ETS1`) | Signal relay station | **Shipped** (`~/tpt_product12`) — https://rb15297.github.io/waves-signal-lockdown/ |
| 5 | Earth Shapers Shutdown | Earth’s Systems (`4-ESS`) | Hazard / geology field station | **Shipped** (`~/tpt_product11`) — https://rb15297.github.io/earth-shapers-shutdown/ |
| — | 4th Grade NGSS Escape Room Bundle — Full Year | All five | Shared brand | Listing after Units 1–5 |

## Unit 1 content

**Title:** Rainforest Sensor Lockdown — Structure, Function & Information Processing  
**Standards:** `4-LS1-1`, `4-LS1-2` · `pe_strip`: `["4-LS1"]`  
**Format:** Google Site · **Price:** $8.99  
**Structure:** 4 rooms × 4 challenges · 4-digit room codes · master code from all four

| Room | Name | Focus | PE |
|---|---|---|---|
| 1 | Canopy Cameras | Animal external structures → survival / behavior | 4-LS1-1 |
| 2 | Root & Stem Lab | Plant structures → survival, growth, reproduction | 4-LS1-1 |
| 3 | Sensor Array | Senses take in different kinds of information | 4-LS1-2 |
| 4 | Response Hub | Brain processes info → different responses (synthesis) | 4-LS1-2 |

**Story:** Rainforest Observation Station sensors go dark; students restore each system using structure/function and sensory-processing knowledge.

**SEO title (draft):** `4th Grade NGSS Structure Function Escape Room - Rainforest Science Review`

**Palette direction:** deep canopy green + warm amber accent + misty light fills (distinct from Waves blue).

## Branding

- Series label: *4th Grade NGSS Escape Rooms*
- Title pattern: `[Catchy Lock Title] — [Topic Subtitle]` (same cadence as 5th grade)
- Shared cover layout system with per-unit color/icon sets
- Unit 1 icons: canopy · leaf · eye/sensor · radio tower

## Market notes (Stage 1 snapshot)

- **Demand:** Strong 4th-grade structure/function and adaptations review market on TPT; many print+digital escape rooms and 5E units for `4-LS1-1`.
- **Competition:** MEDIUM–HIGH for plant/animal structures escape rooms; thinner coverage for full **Topics Model year series** + Google Site self-paced unlock + rainforest station theme.
- **Differentiator:** Unit-depth 4×4 NGSS-aligned rooms, Google Site click-and-assign, year pacing matched to official Topics Model (5 SKUs), series branding consistent with shipped 5th-grade line.
- **Exclude:** Do not re-list template “Science Lab Lockdown” or duplicate Waves as Unit 1.

## Build gates

1. Approve Lavish brief: `docs/plans/4th-ngss-year-series-plan.html`
2. Scaffold Unit from `~/tpt_product` → next `~/tpt_productN` with Google Site delivery
3. Edit only `product_spec.yaml` + `escape_room_content.py`
4. Follow mandatory Sites chain in `tpt-escape-room-template` skill: Cursor Grok images →
   `build_sites.py` / PDFs / thumbnails / QA → GitHub Pages (`rb15297/<slug>`) →
   set `google_site_url` → rebuild PDFs → verify HTTP 200
5. Update `PRODUCTS.md` when a unit ships; year-bundle listing last

## Out of scope (Unit 1 pass)

- Full challenge authoring for Units 4–5 (Units 1–3 use Pages URLs above)
- TPT upload zip packaging beyond plan/listing docs

## Approval record

- Chat design §§1–4 approved 2026-07-18 (Approach 1; 5-unit Topics Model; rainforest Unit 1; shared brand / unique themes).
- Scaffold blocked until Lavish Stage 1.5 approve.
