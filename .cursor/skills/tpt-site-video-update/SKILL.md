---
name: tpt-site-video-update
description: >
  Remux celebration/final unlock videos, rebuild the Google Site pack, and
  deploy to GitHub Pages. End-of-build step for google_site products after the
  human adds MP4s. Use when the user says "site video update", "product N is
  ready", "room N is ready" (meaning product N), "videos are ready", "add unlock
  videos", or confirms videos after the escape-room build asked for them.
---

# TPT Site Video Update

Run only after the human confirms unlock videos are in place (or explicitly
asks for a site video update). The escape-room build skill asks them first;
this skill does the remux + deploy.

## Prerequisites

In `~/tpt_productN/assets/generated/accepted/`:

| Role | Accepted filenames (any one) |
|---|---|
| Celebration | `celebration-video.mp4`, `ceebration-video.mp4`, or `celebration.mp4` |
| Final | `final-video.mp4`, `final-ideo.mp4`, or `final.mp4` |
| Posters | `celebration.png` + `final.png` (`.jpg` ok — script converts) |

Also required in `product_spec.yaml`:

- `delivery_format: google_site`
- `google_site_url: https://rb15297.github.io/<kebab-slug>/` (no `TODO`)

## Run (preferred)

```bash
~/tpt_product/scripts/update_site_videos.sh --deploy ~/tpt_productN
# or from the product folder:
cd ~/tpt_productN && ~/tpt_product/scripts/update_site_videos.sh --deploy
```

Omit `--deploy` to remux + rebuild only (no Pages push).

The script:

1. Remuxes to clean **720×720 H.264**, strips audio/cover, `faststart`, ≤6s
2. Writes `accepted/celebration.mp4` + `accepted/final.mp4`
3. Ensures `build_sites.py` has video wiring (copies from template if missing)
4. Runs `python3 build_sites.py`
5. With `--deploy`: replaces Pages repo contents, commits with prior author
   env vars (no `git config`), pushes, polls until videos are HTTP 200

## Agent checklist

1. Resolve product folder (`~/tpt_productN` from “product N” / “room N”)
2. Confirm both source videos exist; if not, stop and report what’s missing
3. Run the script with `--deploy` (request approval for the Pages push)
4. Reply with the live URL: `https://rb15297.github.io/<slug>/`

Do **not** invent a new remux pipeline — use the script.

## Related

- Full google_site build chain (asks for videos after live Pages): `tpt-escape-room-template`
- Template script: `~/tpt_product/scripts/update_site_videos.sh`
