---
name: tpt-overlay-upgrade
description: >
  Upgrade one shipped TPT Google Site year-series escape room to scene_overlay
  (full-bleed still + frosted pane, overlay unlocks, no hotspots). Use when the
  user says "upgrade next overlay", "upgrade product N to overlay", or
  "overlay upgrade workflow". Not for new SKUs, minis, Candlewick, PPTX,
  Adventure Trail, Drive, or TPT listings.
---

# Overlay upgrade (year-series Google Sites)

## When to use

| Intent | Skill |
|---|---|
| Upgrade one existing year-series Site to overlay | **this skill** |
| Build / QA / Pages mechanics | `tpt-escape-room-template` |
| New product from research | `tpt-product-studio` then escape-room template |

Read first:

- `~/tpt_product/docs/superpowers/specs/2026-09-17-year-series-overlay-upgrade-design.md`
- `~/tpt_product/docs/overlay_upgrade_queue.md`

## Hard gates

- One SKU per pass. Never start N+1 in the same pass.
- If `~/tpt_product/tests/test_build_sites.py` lacks `test_overlay_unlock_uses_locked_still_then_celebrate`, stop and land template overlay-unlock first. Do **not** deploy a numbered product in that pass.
- Skip: `tpt_product38` (Candlewick), `39`/`40` minis, PPTX, abandoned `3`, superseded Waves `tpt_product2`, Adventure Trail.
- Do not change puzzles, digits, codes, titles, slugs, or Pages repo names.
- No hotspots / `tries`. A–D stay in the pane.
- No Drive. No TPT listing. Ask for videos after Pages HTTP 200, then wait.
- Surgical port of overlay diffs. Do not overwrite `build_sites.py`. Do not `cp *.py` between `tpt_productN` folders.
- `python3`. Never hardcode title/grade/colors/filenames in `build_*.py`.
- Workspace may be `tpt_product2`; writes to `~/tpt_productN` need unrestricted permissions.
- No git commit unless the human asks.

## Pick the SKU

- Named folder if the human said “upgrade product N”.
- Else the first queue row with status `pending`.
- Confirm title + `google_site_url` from that product’s `product_spec.yaml`. Stop if `delivery_format` is not `google_site`.

## Per-SKU loop

Work in `~/tpt_productN`.

1. Port overlay challenge + overlay unlock diffs from `~/tpt_product` into this product’s `product.py`, `image_paths.py`, `build_sites.py`, `build_pdfs.py`, `qa_check.py`, and matching tests. Keep `site_hub: rooms`. For **finale full-bleed video**, also port the product 9 fixes in `build_sites.py` if the template lacks them (see **Finale page sizing** below); reference `~/tpt_product9/build_sites.py`.
2. In `product_spec.yaml` set `challenge_layout: scene_overlay`. Do not change `delivery_format`, `google_site_url`, `site_hub`, titles, colors, or `pe_strip`.
3. In `escape_room_content.py`, each room `n` (1–4) gets:
   - `unlock_still_only: true`
   - `unlock_locked_still: unlock-locked-room{n}.png`
   - `unlock_still: unlock-room{n}.png`
   - `unlock_video: unlock-room{n}.mp4` (reserved; copy only if the file exists)
   Keep every challenge id, prompt, choices, digits, answer, and room code.
   Add `scene_prompts.py` with `index_hero_wide_prompt()` (see an upgraded SKU such as `~/tpt_product6`). Do not add an unlock-image prompt.
4. **Art** (do not GenerateImage unlock stills — the human supplies unlock MP4s):
   - Copy existing `room{n}.png` → `assets/generated/accepted/scenes/{n}A.png` … `{n}D.png` (normalize 1280×720 RGB PNG), or call `copy_room_still_to_challenges`. This upgrade keeps art that already shipped. New products do not use this copy. They follow the escape-room skill: one wooden tray, then `build_tray_edit_prompt` with the room still as the reference. Generate room interiors here only when `room{n}.png` is missing.
   - GenerateImage **one overlay index hero** (`hero_wide.png`, 16:9): prompt from `image_prompts.build_index_hero_wide_prompt(PRODUCT)` (or `scene_prompts.index_hero_wide_prompt()`); reference `hero_square.png` + `room1.png`; left two-thirds busy, **quiet right third** for frosted pane; normalize to 1280×720 RGB. Do **not** reuse `hero_square.png` or center-crop for the overlay index.
   - **Unlock posters:** copy `scenes/{n}D.png` onto both `unlock-room{n}.png` and `unlock-locked-room{n}.png`. Same pixels. Do not GenerateImage a locked still or an unlocked-door still. Those files are the video poster and the still shown until `unlock-room{n}.mp4` exists.
   - Typical queue SKU: **1** GenerateImage call (`hero_wide`) when room stills already exist. Add room stills only when `room{n}.png` is missing. Do not add four unlock generations.
5. Build + QA:

```bash
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

On failure: do not deploy; do not start another SKU; report the error.

6. Deploy `output/{site_dir}/` only (`.nojekyll`, no PDFs) to existing `rb15297/<kebab-slug>`. Keep `.git`. Do not create a new repo.
7. Poll `curl -s -o /dev/null -w '%{http_code}' <google_site_url>` until `200`.
8. Set queue status `overlay live`, then `videos asked`.
9. Ask the human to drop into `assets/generated/accepted/`:
   - `unlock-room1.mp4` … `unlock-room4.mp4`
   - `final.mp4`
   Then **stop**.

## Video generation

Every unlock and finale video prompt must include: no children wearing headscarves, burkas, or hijabs; hair stays uncovered. Do not depict those coverings on any student. If a generated clip adds one, reject it and regenerate. Same rule as stills.

## Videos (later pass, after human says files are ready)

Do **not** run `~/tpt_product/scripts/update_site_videos.sh` (square 720×720).

Remux room unlock MP4s to overlay 1280×720 (pad is OK when the source is already widescreen):

```bash
FFMPEG="${HOME}/.local/bin/ffmpeg"
command -v ffmpeg >/dev/null && FFMPEG="$(command -v ffmpeg)"
"$FFMPEG" -y -i SRC -an -c:v libx264 -pix_fmt yuv420p \
  -vf "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2" \
  -t 6 -movflags +faststart DEST
chmod 644 DEST
```

For **square** unlock sources, use **crop-fill** instead of pad (same filter as finale below).

Then run **Finale page sizing** (assets + port check) before rebuild.

Rebuild site, redeploy student HTML, poll HTTP 200, set queue `videos live`. When the human confirms the SKU is finished, set queue `complete`. Missing video is not a first-deploy QA failure.

## Finale page sizing (check after videos drop)

Symptom: on `final.html` with all rooms unlocked, the celebration video appears as a **small square or strip inside black margins** on the `#111` body — not full-bleed behind the frosted pane. Fix is **three layers** (reference: product 9).

### 1. Assets (remove letterboxing in the files)

| File | Problem | Fix |
|---|---|---|
| `final.mp4` | Pad remux of a square/non-16:9 source bakes black bars into 1280×720 | Re-remux from `final-video.mp4` (or the human’s drop) with **crop-fill**, not pad |
| `final.png` | Often square (1024²) or 3:2 — wrong for overlay poster | Center-crop to 1280×720 RGB (`square_to_wide_hero` + `normalize_scene_png` from `image_paths.py`) |

```bash
FFMPEG="${HOME}/.local/bin/ffmpeg"
command -v ffmpeg >/dev/null && FFMPEG="$(command -v ffmpeg)"
"$FFMPEG" -y -i assets/generated/accepted/final-video.mp4 -an -c:v libx264 -pix_fmt yuv420p \
  -vf "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720" \
  -t 6 -movflags +faststart assets/generated/accepted/final.mp4
chmod 644 assets/generated/accepted/final.mp4
```

Asset fixes alone may not fill the screen — card-layout CSS can still shrink the `<video>`.

### 2. Display/layout in `build_sites.py` (what makes it fill the screen)

Card rules (`.final-scene { max-width: 520px }`, `.final-scene video { aspect-ratio: 1/1; max-height: 280px }`) leak into overlay finale. Port stronger overlay overrides from `~/tpt_product9/build_sites.py`:

- `.celebrate-scene[hidden], .final-scene[hidden] { display: none !important; }`
- `body.scene-overlay .scene-bg .final-scene` — `position: absolute; inset: 0; width/height/max-width/max-height: … !important`
- `body.scene-overlay .scene-bg .final-scene video` — `aspect-ratio: unset !important; object-fit: cover !important; width/height: 100% !important; max-height: none !important; background: transparent !important`

### 3. JS (`initFinal` in `_room_js()`)

Do **not** set the poster on `.scene-bg` and show a constrained `<video>` on top. Port product 9 behavior:

- On play: `sceneBg.style.backgroundImage = "none"`, then show/play full-bleed video
- On `prefers-reduced-motion` or `play()` failure: poster on `.scene-bg`, hide video figure
- Finale `<video>`: **no `autoplay`** (layout applies before playback)

### Verify before marking `videos live`

With all four rooms unlocked in sessionStorage, open `final.html`:

- Video fills the scene behind the frosted pane (no black pillarbox margins)
- Built `assets/styles.css` contains `aspect-ratio: unset !important` under overlay finale rules
- Built `assets/room.js` clears `backgroundImage` before `vid.play()`
- Built `final.html` finale `<video>` has no `autoplay`
- `final.mp4` and `final.png` are 1280×720

## QA when overlay is on

- `qa_check.py --post-build` exits 0
- Valid 1280×720 RGB PNG at `accepted/hero_wide.png` (overlay index background)
- Valid 1280×720 RGB PNG per challenge id under `accepted/scenes/`
- Challenge HTML: overlay still + pane; no challenge `<video>`
- Unlock HTML: locked still as initial scene (`data-locked-src`); success uses unlocked still or room video
- Shared `celebration.mp4` is not any room’s unlock media
- **Finale page sizing:** after videos drop, run the **Finale page sizing** checklist above; do not mark `videos live` if the finale video is letterboxed or capped at ~280px square
