# Year-series overlay upgrade workflow

**Date:** 2026-09-17  
**Status:** approved  
**Repo:** `~/tpt_product` (canonical template)  
**Does not ship a new SKU.** Upgrades existing Google Site year-series rooms one at a time.

## Problem

Candlewick Castle (`~/tpt_product38`) uses a full-bleed scene behind a frosted question pane, and the same overlay on unlock/finale (locked still, then unlocked still or MP4). Every other shipped year-series Google Site still uses the centered card layout. Those product folders were snapshotted before overlay builders existed, so `challenge_layout: scene_overlay` is not a one-line flip.

## Goal

A Cursor skill plus a queue so an agent can upgrade **one** shipped year-series Google Site at a time to:

- Overlay **challenge** pages (full-bleed still + frosted right pane, A–D in the pane)
- Overlay **unlock and finale** pages (locked still on load; success swaps to unlocked still, or that room’s MP4 when present)
- Existing Pages slug, puzzles, digits, codes, and `site_hub: rooms`

After live Pages + QA, the agent asks for that SKU’s unlock MP4s and stops. No Drive publish. No TPT listing change.

## Non-goals

- Letter hotspots, try-lines, or `tries[]` on the scene
- Rebuilding minis (`~/tpt_product39`, `~/tpt_product40`), Candlewick (`~/tpt_product38`), PPTX products, abandoned folders (`~/tpt_product3`, superseded `~/tpt_product2` Waves), or Adventure Trail
- Changing puzzle text, answers, digits, room codes, master codes, titles, slugs, or GitHub Pages repo names
- Making `scene_overlay` the unguarded default for new scaffolds (`card` remains default)
- Publishing PDFs to Drive or drafting/updating TPT listings unless the human asks in that session
- Inventing MP4s
- Running more than one SKU’s upgrade+QA+deploy in a single pass
- Overwriting a product’s entire `build_sites.py` with a raw template copy
- Copying `*.py` between `tpt_productN` folders

## Decisions

| Decision | Choice |
|---|---|
| Approach | Skill + one-SKU pipeline (not a bulk upgrade script, not re-scaffold) |
| Layout | Candlewick overlay questions + overlay unlocks; **no** hotspots |
| Queue | All shipped Google Site year-series (33 SKUs). Skip minis, PPTX, abandoned, Candlewick |
| Pace | One SKU through QA and Pages, then stop |
| First deploy | Locked still → unlocked still. Then ask for MP4s |
| Close-out | Pages only |
| Challenge art | One still per room, copied onto that room’s four challenge IDs |
| Unlock art | Four locked stills (`unlock-locked-room{n}.png`); `unlock-room{n}.png` copied from locked (poster placeholder — no second GenerateImage) |
| Videos | Human-dropped `unlock-room{n}.mp4` and `final.mp4`; remux like Candlewick overlay videos |
| Default layout | `card` stays default; overlay is opt-in per spec |

## Eligible queue (start here unless the human names a SKU)

Product-number order. Status lives in `docs/overlay_upgrade_queue.md`.

| Folder | Title | Pages |
|---|---|---|
| `~/tpt_product4` | Matter Particle Lockdown | https://rb15297.github.io/matter-particle-lockdown/ |
| `~/tpt_product5` | Ecosystem Energy Escape | https://rb15297.github.io/ecosystem-energy-escape/ |
| `~/tpt_product6` | Earth Systems Shutdown | https://rb15297.github.io/earth-systems-shutdown/ |
| `~/tpt_product7` | Solar System Gravity Lock | https://rb15297.github.io/solar-system-gravity-lock/ |
| `~/tpt_product8` | Rainforest Sensor Lockdown | https://rb15297.github.io/rainforest-sensor-lockdown/ |
| `~/tpt_product9` | Energy Circuit Breakout | https://rb15297.github.io/energy-circuit-breakout/ |
| `~/tpt_product10` | Collision Energy Crisis | https://rb15297.github.io/collision-energy-crisis/ |
| `~/tpt_product11` | Earth Shapers Shutdown | https://rb15297.github.io/earth-shapers-shutdown/ |
| `~/tpt_product12` | Waves Signal Lockdown | https://rb15297.github.io/waves-signal-lockdown/ |
| `~/tpt_product13` | Mystery of the Moving Museum | https://rb15297.github.io/mystery-of-the-moving-museum/ |
| `~/tpt_product14` | Life Cycle Rescue | https://rb15297.github.io/life-cycle-rescue/ |
| `~/tpt_product15` | Fossil Forest Escape | https://rb15297.github.io/fossil-forest-escape/ |
| `~/tpt_product16` | Weather Station Lockdown | https://rb15297.github.io/weather-station-lockdown/ |
| `~/tpt_product17` | Tectonic Vault Lockdown | https://rb15297.github.io/tectonic-vault-lockdown/ |
| `~/tpt_product19` | Microscopic Jungle Expedition | https://rb15297.github.io/microscopic-jungle-expedition/ |
| `~/tpt_product20` | Orbit Escape | https://rb15297.github.io/orbit-escape/ |
| `~/tpt_product21` | Multiplication Mission Lockdown | https://rb15297.github.io/multiplication-mission-lockdown/ |
| `~/tpt_product22` | Place Value Power Plant | https://rb15297.github.io/place-value-power-plant/ |
| `~/tpt_product23` | Fraction Number Line Escape | https://rb15297.github.io/fraction-number-line-escape/ |
| `~/tpt_product24` | Area and Measure Breakout | https://rb15297.github.io/area-measure-breakout/ |
| `~/tpt_product25` | Shape Attribute Vault | https://rb15297.github.io/shape-attribute-vault/ |
| `~/tpt_product26` | Comparison Code Lockdown | https://rb15297.github.io/comparison-code-lockdown/ |
| `~/tpt_product27` | Million Digit Power Plant | https://rb15297.github.io/million-digit-power-plant/ |
| `~/tpt_product28` | Fraction Balance Escape | https://rb15297.github.io/fraction-balance-escape/ |
| `~/tpt_product29` | Fraction Factory Breakout | https://rb15297.github.io/fraction-factory-breakout/ |
| `~/tpt_product30` | Measure and Angle Breakout | https://rb15297.github.io/measure-angle-breakout/ |
| `~/tpt_product31` | Expression Code Lockdown | https://rb15297.github.io/expression-code-lockdown/ |
| `~/tpt_product32` | Decimal Place Power Plant | https://rb15297.github.io/decimal-place-power-plant/ |
| `~/tpt_product33` | Decimal Ops Breakout | https://rb15297.github.io/decimal-ops-breakout/ |
| `~/tpt_product34` | Fraction Sum Escape | https://rb15297.github.io/fraction-sum-escape/ |
| `~/tpt_product35` | Fraction Factor Factory | https://rb15297.github.io/fraction-factor-factory/ |
| `~/tpt_product36` | Volume Measure Vault | https://rb15297.github.io/volume-measure-vault/ |
| `~/tpt_product37` | Coordinate Shape Lock | https://rb15297.github.io/coordinate-shape-lock/ |

Queue members are 4 rooms × 4 challenges (`1A`–`4D`). Room count in builders still follows `len(ROOMS)`.

## Architecture

```
~/tpt_product  (template)
  1. Overlay unlock/finale in build_sites.py (gated on scene_overlay)
  2. Tests for locked still → unlocked still / room video
  3. Skill tpt-overlay-upgrade + docs/overlay_upgrade_queue.md

Human: "upgrade next overlay" or "upgrade product N to overlay"

~/tpt_productN  (one folder)
  surgical port → spec flag → unlock keys → GenerateImage stills
  → build_sites + build_pdfs + build_thumbnails + qa_check --post-build
  → deploy output/{site_dir}/ to existing rb15297/<slug>
  → HTTP 200 → ask for MP4s → STOP
```

**Template is the source of overlay behavior.** Product folders receive a surgical port of overlay challenge + overlay unlock diffs (the same rule used for product 38): keep product-specific hub copy, colors via `PRODUCT`, and any local forks. Do not `cp` the whole `build_sites.py` from the template onto a numbered product.

Un-upgraded products omit `challenge_layout` or leave it `card`. Their live Pages stay on the card layout until their queue row runs.

## Template overlay unlock (one-time, before the queue)

When `PRODUCT.challenge_layout == "scene_overlay"`:

- Unlock and finale pages use the same full-bleed still + frosted pane as challenges (`max-width: none` on the scene; no stacked 360px celebration thumb).
- Unlock **load** background is `unlock_locked_still` if that accepted file exists; else `rooms/room{n}.png`; else the first challenge scene still.
- On success, JS replaces the scene with `unlock_still` (image) or plays `unlock_video` covering the scene. Do not play shared `celebration.mp4` when the room has `unlock_still_only: true`.
- Finale load uses `final.png` (or the last room’s unlocked still if final poster is missing). Success plays `final.mp4` when present, else shows `final.png`.
- No `.scene-hotspot`. Caption CSS may exist for other products; year-series upgrades do not add `tries` or scene captions.
- Scene caption max-width stays 50% if caption CSS is present (Candlewick letter).

`card` products must not emit overlay-unlock CSS/JS. Existing `unlock_still_only` still-in-figure behavior on card layouts stays as it is today.

Reference implementation: `~/tpt_product38/build_sites.py` (`_locked_unlock_bg`, `_room_unlock_video`, `_celebrate_html`, overlay unlock JS). Port that behavior into `~/tpt_product/build_sites.py` with tests; then port diffs into each queue SKU.

## Per-SKU content and spec

In `product_spec.yaml`:

```yaml
challenge_layout: scene_overlay
```

Do not change `delivery_format`, `google_site_url`, `site_hub`, titles, colors, or `pe_strip`.

In `escape_room_content.py`, each room dict gains (n = room number 1–4):

```yaml
unlock_still_only: true
unlock_locked_still: unlock-locked-room{n}.png
unlock_still: unlock-room{n}.png
unlock_video: unlock-room{n}.mp4
```

`unlock_video` is a reserved filename. Copy the MP4 into the site pack only when `assets/generated/accepted/unlock-room{n}.mp4` exists. Missing video is not a QA failure on the first deploy.

Do not add `tries` or hotspot coordinates. Keep every challenge `id`, `prompt`, choices, `digits`, `answer`, and room `code`.

## Assets

All stills: real PNG, 1280×720 RGB. Reject JPEG bytes named `.png`. Normalize with Pillow (same helpers as overlay QA). No text, logos, or UI in art. Style: `flat_educational_hybrid`, `provider: cursor_grok`. GenerateImage prompts from a per-product `scene_prompts.py` (create if missing): one prompt per room interior (when not copied from existing `room{n}.png`), one locked unlock per room. **Do not** GenerateImage `unlock-room{n}.png` — copy `unlock-locked-room{n}.png` to `unlock-room{n}.png` after normalize. That file is the video poster and still-only fallback; the human-supplied unlock MP4 is the real “door open” moment. Unlock and finale video prompts must say: no children wearing headscarves, burkas, or hijabs; hair stays uncovered. Reject and regenerate a clip that adds one.

Room stills show that room’s setting with objects grounded (not floating). Locked unlock stills show the lock closed on the same lab layout as the room challenge art.

| File | Role |
|---|---|
| `assets/generated/accepted/scenes/1A.png` … `1D.png` | Same pixels; room 1 challenge background |
| `scenes/2A.png` … `2D.png` | Room 2 (same pattern for rooms 3–4) |
| `unlock-locked-room1.png` … `room4.png` | Unlock page load (locked door) |
| `unlock-room1.png` … `room4.png` | **Copy of locked still** — poster / pre-video fallback only |
| `hero_wide.png` | **GenerateImage** 16:9 overlay index still (1280×720); quiet right third for frosted pane; reference `hero_square.png` + `room1.png`; do not center-crop square hero |
| existing `room{n}.png`, `hero_square.png`, `celebration.png`, `final.png` | Keep square hero for TPT thumbnails; overlay index uses `hero_wide.png` |

Unique GenerateImage count per SKU: **9 max** (1 hero_wide + 4 room scenes + 4 locked unlock) when room scenes must be generated; **5** for typical queue SKUs that already have `room1.png` … `room4.png` (copy those to challenge IDs, generate hero_wide + locked unlock). Never generate a separate “unlocked door” still. Do not center-crop `hero_square.png` for overlay index — regenerate native 16:9 `hero_wide.png`. Challenge IDs receive copies, not 16 unique gens.

Human video drop (after Pages 200), into `assets/generated/accepted/`:

- `unlock-room1.mp4` … `unlock-room4.mp4`
- `final.mp4`

Remux for overlay: 1280×720 H.264, muted, `+faststart`, ≤6s. Do **not** use `~/tpt_product/scripts/update_site_videos.sh` (square 720×720 celebration/final). Room unlock MP4s may use pad when the source is already widescreen; **final.mp4 must use crop-fill** (`scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720`) — pad letterboxes square sources and causes a small video in black margins on `final.html`. Center-crop `final.png` to 1280×720 for the overlay poster. After remux, apply the **finale page sizing** checklist in `tpt-overlay-upgrade` (assets + overlay CSS overrides + `initFinal` JS from product 9), rebuild site, redeploy student HTML, poll HTTP 200, mark queue `videos live`. Ask and wait before remux.

## Skill and queue files

Create `~/tpt_product/.cursor/skills/tpt-overlay-upgrade/SKILL.md`. Mirror the skill into the Cursor workspace copy at `~/tpt_product2/.cursor/skills/tpt-overlay-upgrade/SKILL.md` so agents in that workspace see it.

Trigger phrases: “upgrade next overlay”, “upgrade product N to overlay”, “overlay upgrade workflow”.

The skill must:

1. Read this spec and `docs/overlay_upgrade_queue.md`.
2. Refuse to upgrade two SKUs in one pass.
3. If template overlay-unlock tests are not in `~/tpt_product` yet, do that work first and **not** deploy a numbered product in the same pass.
4. Name the SKU (next `pending` row, or the folder the human named).
5. Follow the per-SKU loop below.
6. Point build/QA/Pages details at `tpt-escape-room-template` (do not duplicate the whole Sites chain).
7. After Pages 200, **ask and wait** for videos. Do not prompt Drive or TPT listing.

Queue file `~/tpt_product/docs/overlay_upgrade_queue.md`: one row per eligible SKU. Status values: `pending`, `overlay live`, `videos asked`, `videos live`, `complete`. Set `complete` when overlay deploy and unlock videos are live and the human confirms the SKU is done. Update the row when that SKU’s step completes.

## Per-SKU loop

Work in `~/tpt_productN`. If the Cursor workspace is `tpt_product2`, writes outside that folder need unrestricted permissions. Use `python3`. Never hardcode title, grade, colors, or filenames in `build_*.py`.

1. **Port** overlay challenge + overlay unlock diffs into `product.py`, `image_paths.py`, `build_sites.py`, `build_pdfs.py`, `qa_check.py`, and the matching tests. Keep `site_hub: rooms` behavior.
2. **Spec + content** as above.
3. **Art** — copy each room still onto four challenge IDs; generate four locked unlock stills; copy each locked still to `unlock-room{n}.png` (poster placeholder); accept/normalize under `assets/generated/accepted/`. Do not GenerateImage unlocked-door stills.
4. **Build + QA** from the product folder:

   ```bash
   python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
   ```

5. **Deploy** `output/{site_dir}/` only (student site, `.nojekyll`, no PDFs) to the existing `rb15297/<kebab-slug>` repo. Keep `.git`. Do not create a new repo or change the slug.
6. **Verify** `curl` HTTP 200 on `google_site_url`.
7. **Queue:** `overlay live`, then `videos asked`.
8. **Ask** the human to drop `unlock-room1.mp4` … `unlock-room4.mp4` and `final.mp4` into `assets/generated/accepted/`, then wait.
9. **Stop.** Do not start another SKU.

On build or QA failure: do not deploy; do not start another SKU; report the error.

## QA (overlay on)

- `qa_check.py --post-build` exits 0.
- Valid 1280×720 RGB PNG at `accepted/scenes/{id}.png` for every challenge id.
- Challenge HTML: overlay still + pane; no challenge `<video>`.
- Unlock HTML: locked still as the initial scene background (`data-locked-src` or equivalent); success path swaps to unlocked still or room video.
- Shared `celebration.mp4` is not the room-3 (or any room) unlock media.
- **Finale page sizing:** with all rooms unlocked, `final.html` video fills the scene (no black pillarbox / ~280px square cap). Requires crop-fill `final.mp4`, 1280×720 `final.png`, overlay CSS `aspect-ratio: unset !important` on finale video, product 9 `initFinal` (clear `.scene-bg` poster before play; no finale `autoplay`). See `tpt-overlay-upgrade` skill **Finale page sizing** section.
- Listing copy and PDFs exist because post-build QA requires them; they are not uploaded in this workflow.

## Testing (template, before queue)

- Overlay unlock uses locked still then celebrate/unlocked still (read CSS/JS in the test, no NameError).
- When `unlock_video` is accepted, success uses that video, not `celebration.mp4`.
- `unlock_still_only` skips shared celebration video.
- `card` layout tests still match today’s centered card HTML (no overlay CSS).
- Product `challenge_layout` enum: default `card`; `scene_overlay` loads; unknown value errors.

Per upgraded SKU: existing product tests plus overlay/unlock key assertions (`unlock_still_only` true, reserved video names, four locked stills present).

## Hard rules

- `pe_strip` remains a YAML list.
- Student site: no cleartext answers, digit maps, or explanations.
- No teacher PDFs in the Pages repo.
- No git commit unless the human asks. Many numbered products are not git repos.
- Do not git-init a worktree from template HEAD as a substitute for a product folder.
- Videos ask, then wait. Drive/listing stay out of this workflow.

## Out of scope later (not this spec)

If overlay should become the default for **new** scaffolds, that is a separate spec. This workflow only upgrades the queue and teaches the template to emit overlay unlocks when the flag is on.
