---
name: tpt-escape-room-template
description: >
  Spec-driven TPT escape room build and scaffold workflow at ~/tpt_product/.
  Builds PPTX or Google Site HTML packs plus PDF/thumbnail artifacts from
  product_spec.yaml and escape_room_content.py. Use when the user says
  "run tpt workflow", "run escape room workflow", "build escape room",
  "rebuild tpt product", "scaffold", "google site", "publish to Drive",
  "TPT listing", "draft listing", or wants to generate/regenerate escape
  room artifacts.
---

# TPT Escape Room Template

## When to use

| Intent | Skill |
|---|---|
| Build / rebuild / scaffold escape room | **this skill** |
| Market research + brand-new product idea | `tpt-product-studio` |
| Upgrade an existing year-series Site to overlay | `tpt-overlay-upgrade` |

## Canonical paths

```
~/tpt_product/          # template (do not treat as a numbered product)
~/tpt_product2/         # first scaffolded product
~/tpt_productN/         # subsequent products
```

Tagged release: `v1.2-spec-driven` in the template repo.

## Decide: build vs scaffold

| User intent | Action |
|---|---|
| Rebuild/regenerate current product | `cd` to the product folder, run build chain |
| New product from template | `scaffold_new_product.py`, then edit spec + content, then build |
| No folder specified | Default to `~/tpt_product` unless user names `tpt_productN` |
| "run tpt workflow" with no new title | **Build** existing folder — do not scaffold |
| Prompt asks for Google Site (not PowerPoint) | Set `delivery_format: google_site` in spec, then **mandatory** Sites workflow below |

## Delivery format

`product_spec.yaml` → `delivery_format`:

| Value | Student digital | Build step |
|---|---|---|
| `pptx` (default) | PPTX decks (Google Slides upload) | `build_slides.py` |
| `google_site` | Seller-hosted GitHub Pages URL | `build_sites.py` (skip slides) |

For `google_site` (Unit 1 / product8 pattern — **always**):

- Enable Cursor Grok scene images (`images.enabled: true`, `provider: cursor_grok`)
- Generate + accept hero / rooms / celebration / final before final QA
- Deploy student site pack to GitHub Pages under `rb15297/<kebab-slug>/`
- Set `google_site_url` to `https://rb15297.github.io/<slug>/` (no `TODO:`), rebuild PDFs
- `output_files.site_dir` (e.g. `escape_room_site`) holds the HTML pack under `output/`
- Buyers get the link via the teacher guide — do **not** ship the HTML pack in the TPT zip
- Unlock is self-paced (SHA-256 letter trail); no teacher digit handoff on the site

## Prerequisites (once)

```bash
cd ~/tpt_product
pip install -r requirements.txt
```

Dependencies: `python-pptx`, `fpdf2`, `Pillow`, `PyYAML`, `pytest`. Always use `python3`.

## Build workflow

**PPTX (default):**

```bash
cd ~/tpt_product   # or ~/tpt_productN
python3 build_slides.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# build_thumbnails.py always writes output/TPT_Listing_Copy.md (required by --post-build)
```

### Google Site (mandatory chain)

Reference implementation: `~/tpt_product8` (Rainforest Sensor Lockdown). Same pattern for Units 2–3:
`energy-circuit-breakout`, `collision-energy-crisis`.

After authoring `product_spec.yaml` + `escape_room_content.py`:

```bash
cd ~/tpt_productN

# 1. Spec images block (required for google_site)
# images:
#   enabled: true
#   style: flat_educational_hybrid
#   provider: cursor_grok
#   hero_prompt_extra: <theme keywords>

# 2. Generate images (Cursor GenerateImage / cursor_grok) → accept to assets/generated/accepted/
# 3. Build + QA (thumbnails also writes TPT listing copy)
python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build

# 4. Deploy output/{site_dir}/ to GitHub Pages (rb15297/<kebab-slug>), .nojekyll, student site only
# 5. Set google_site_url to https://rb15297.github.io/<slug>/ ; rebuild PDFs; re-QA; verify HTTP 200
python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build

# 6. Unlock videos — agent ASKS the human (do not skip; do not remux until they confirm)
```

**Success:** `qa_check.py --post-build` exits 0 and prints `QA OK — content consistent. ... All output artifacts present.` Live student URL returns HTTP 200. Listing file must be present.

### Site unlock videos (ask after live Pages — then wait)

After a **successful** `google_site` deploy (live URL HTTP 200) and post-build QA,
the agent **must stop and ask** the human to add unlock videos. Do **not** invent
videos, skip this prompt, or start remux/deploy until they say the files are ready.

**Prompt the human with something like:**

> Site is live at `<google_site_url>`. When you’re ready, drop these into
> `assets/generated/accepted/` then tell me (e.g. “product N is ready”):
> - `celebration-video.mp4` (or `celebration.mp4`)
> - `final-video.mp4` (or `final.mp4`)
> Posters `celebration.png` / `final.png` should already be there from image gen.

Then wait. When they confirm (or say “product N is ready” / “videos are ready”),
follow **`tpt-site-video-update`** (`~/tpt_product/scripts/update_site_videos.sh --deploy`).

If videos are already present at ask-time, say so and ask whether to run the
update now. If they decline, leave stills-only unlocks and move on.

### Publish PDFs to Google Drive (ask after QA — then wait)

**Not** part of the default `&&` build chain. After a **successful** post-build QA
(and for `google_site`: live Pages URL set + PDFs rebuilt), the agent **must ask**
whether to publish `output/*.pdf` to Google Drive. Do **not** upload until the
human approves (yes / “publish to Drive” / similar). If they decline or defer,
skip and move on.

**Prompt the human with something like:**

> PDFs are ready in `output/`. Publish them to Google Drive now?
> (Creates a link-shared folder named from the product subtitle.)

Order relative to unlock videos: ask for **videos** first (if `google_site`),
then ask for **Drive**, then (after Drive succeeds) ask for **TPT listing
draft** — prefer videos → Drive → listing so the close-out is clear.

Standalone tool: `~/tpt_drive_publish` (OAuth Desktop client; token at
`~/.config/tpt-drive/token.json`). Folder name = product `subtitle`; uploads
all `output/*.pdf` to a new Drive-root folder; shares anyone-with-link (viewer).

```bash
cd ~/tpt_productN   # product just built
# optional preview:
python3 ~/tpt_drive_publish/publish_to_drive.py . --dry-run
# live (only after human approval):
python3 ~/tpt_drive_publish/publish_to_drive.py .
```

Print the share link in the reply. Re-run fails if this app already created a
same-named folder (rename/remove that Drive folder first). Setup notes:
`~/tpt_drive_publish/README.md`.

**After Drive publish succeeds:** immediately follow
[Draft TPT listing](#draft-tpt-listing-ask-after-drive--then-wait) — ask the
human; do not start the listing browser until they say yes.

### Draft TPT listing (ask after Drive — then wait)

**Not** part of the default `&&` build chain. After a **successful** Google
Drive PDF publish (`publish_to_drive.py` printed a share link), the agent
**must stop and ask** whether to draft the Teachers Pay Teachers Online
Resource listing now. Do **not** open the listing browser or run
`create-draft` until the human approves (yes / “draft the listing” / “run
listing” / similar). If they decline or defer, skip and move on.

If Drive was skipped, do **not** prompt for listing in the same close-out
(listing attach needs that Drive folder). They can ask later once Drive exists.

**Prompt the human with something like:**

> Drive folder is live: `<share link>`. Ready to draft the TPT listing now?
> (Chrome via CDP fills the create-product form and attaches this Drive folder.
> You still click Submit / Publish.)

Standalone tool: `~/tpt_listing_publish` (Playwright + CDP to real Chrome).
Uses `output/TPT_Listing_Copy.md`, `product_spec.yaml`, listing images, and
optional `tpt_listing.yaml`. Folder to attach = product `subtitle` (same as
Drive). **Never** click Submit/Publish.

```bash
cd ~/tpt_listing_publish
# 1) Start real Chrome with remote debugging (reuse profile if already up):
.venv/bin/python publish_listing.py start-chrome-cdp
# Human: ensure Google + TPT are signed in that window, then continue
#    (Enter / touch ~/.config/tpt-listing/continue)

# 2) Fill draft fields:
TPT_LISTING_CDP=http://127.0.0.1:9222 \
  .venv/bin/python publish_listing.py create-draft ~/tpt_productN

# 3) Attach Drive folder (account chooser → subtitle folder → Select).
#    Prefer the CDP + frame_locator flow documented in ~/tpt_listing_publish/README.md.
#    Wait for visible picker (w/h > 200) before selecting the folder.
```

After the draft+attach succeeds, tell the human the form is ready and they
should review and **Submit** in Chrome. Setup notes:
`~/tpt_listing_publish/README.md`.

### TPT listing copy (title + description) — every build

`build_thumbnails.py` always calls `build_listing.py` and writes `output/TPT_Listing_Copy.md`
(optional `output_files.listing_copy` override). Scaffold copies `build_listing.py` with the
template. Post-build QA **requires** the listing file. Not shipped in the student site.
Re-run alone with `python3 build_listing.py` if you only need to refresh copy.

**Title pattern:**

```
No-Prep Digital Escape Room Site – {grade} {subject}: {short descriptive theme/topic text}
```

Theme is derived from subtitle/tagline/short_title (or `seo.tpt_listing_theme` override). Example: `… 3rd Grade Math: Multiplication & Division Mission Control`.

**Description skeleton:** hook from tagline → 16 {NGSS|CCSS}-aligned challenges + four room topics → `Four Themed Rooms:` with `Name — blurb` lines → station/use lines → hosted site blurb (do **not** say “GitHub Pages”) → What’s Included → `{Science|Math} type:` + `Standards:` (`standards_list` joined with ` · `).

On QA failure: check for leftover `TODO` placeholders after scaffold, missing accepted images when `images.enabled`, or digit/code mismatches in `escape_room_content.py`.

#### Image assets (generate + accept)

Use Cursor **GenerateImage** with prompts from `image_prompts.py` (`build_hero_prompt`, `build_room_prompt`, `build_celebration_prompt`, `build_final_prompt`). No text/logos/UI in art. No students wearing headscarves, burkas, or hijabs. Stage/accept into `assets/generated/accepted/` (normalize RGB PNG + meta via `image_paths` helpers — same as product8).

| Asset | Aspect | After `build_sites.py` |
|---|---|---|
| `hero_square.png` | 1:1 | TPT thumbnails via `build_thumbnails.py` |
| `room1.png` … `room4.png` | 16:9 | `output/.../assets/rooms/room{N}.png` on each room intro |
| `celebration.png` | 1:1 | `assets/celebration.png` on unlock success |
| `final.png` | 1:1 | `assets/final.png` on final win card |

Template `build_sites.py` already copies accepted art when present — do not reimplement embedding.

#### GitHub Pages deploy (student site only)

Slug = kebab-case product title (examples: `rainforest-sensor-lockdown`, `energy-circuit-breakout`, `collision-energy-crisis`).

```bash
SITE_SRC="$PWD/output/escape_room_site"   # or PRODUCT.output_files.site_dir
REPO_DIR="/tmp/<slug>-pages"
USER="rb15297"
REPO_NAME="<kebab-slug>"

rm -rf "$REPO_DIR"
mkdir -p "$REPO_DIR"
cp -a "$SITE_SRC"/. "$REPO_DIR"/
touch "$REPO_DIR/.nojekyll"
# short README: student site only — no teacher PDFs / answer keys

cd "$REPO_DIR"
git init -b main
git add -A
git commit -m "Publish student site for GitHub Pages."

gh repo create "$USER/$REPO_NAME" --public --source=. --remote=origin --push
# or: push to existing repo / clone + replace contents (keep .git)

gh api -X POST "repos/$USER/$REPO_NAME/pages" \
  -f build_type=legacy -f source[branch]=main -f source[path]=/ \
  || gh api -X PUT "repos/$USER/$REPO_NAME/pages" \
  -f build_type=legacy -f source[branch]=main -f source[path]=/
```

Then in the product folder:

1. Set `google_site_url: https://rb15297.github.io/<slug>/` in `product_spec.yaml`
2. `python3 build_pdfs.py && python3 qa_check.py --post-build`
3. Poll `curl -s -o /dev/null -w '%{http_code}' https://rb15297.github.io/<slug>/` until `200`

Teacher materials stay out of the public Pages repo. Do not put digit maps or answer keys in student HTML/JS.

## New product workflow

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Product Title" --grade "5th Grade" --subject "Science"

cd ~/tpt_productN   # path printed by scaffold
# Edit product_spec.yaml — replace TODO in pe_strip, tagline, theme_icons, colors
# Edit escape_room_content.py — rooms, challenges, preview_name, blurb, domain_label

# pptx default (thumbnails writes listing copy; QA requires it):
python3 build_slides.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
# google_site: follow mandatory Google Site chain above (images → build → Pages → URL → rebuild PDFs/thumbnails)
```

Scaffold sets `pe_strip` to a `TODO:` list — QA fails until replaced. Default `delivery_format` is `pptx`.

## What to edit

| File | Contains |
|---|---|
| `product_spec.yaml` | title, subtitle, colors, `pe_strip` (list), `delivery_format`, `google_site_url`, `images`, standards, output filenames |
| `escape_room_content.py` | `ROOMS` (challenges, digits, codes), `TEACHER_NOTES`, per-room `preview_name` |
| `build_*.py` | layout only — imports `from product import PRODUCT` |
| `delivery_copy.py` | Shared pedagogy strings for slides vs site |

Never hardcode titles, grades, or filenames in build scripts. `qa_scan.py` / `qa_check.py` enforce this.

## Output artifacts (`output/`)

**Shared:** PDFs + TPT thumbnails (filenames from `output_files`).

**Listing:** `TPT_Listing_Copy.md` — written by `build_thumbnails.py` via `build_listing.py` every build; required by `--post-build` QA.

**pptx:** intro + room decks (`.pptx`).

**google_site:** `{site_dir}/index.html`, per-room pages, `unlock.html`, `final.html`, `assets/` (incl. rooms/celebration/final when accepted images exist).

## Pedagogy

**PPTX:** one deck per room; intro → challenges → teacher check-in → room code; teacher gives one digit per chosen letter.

**Google Site:** intro → challenges → unlock (hashed letter trail, auto success/fail) → next room; digit maps stay in the teacher PDF only.

- Each challenge: `digits: {"A": "4", "B": "1", ...}` (4 distinct digits); room `code` = correct-answer digit sequence
- Prefer exactly **4 challenges per room**. Year-series products use 4 rooms; seasonal minis may use **1 room × 4 challenges**.

## Pitfalls (do NOT)

- Do NOT copy `*.py` between `tpt_productN` folders — use `scaffold_new_product.py`
- Do NOT use `build_pptx.py`, `build_workbook.py`, or `PRODUCT_SPEC.md` — obsolete
- Do NOT patch hardcoded titles into `build_*.py` — use `product_spec.yaml`
- Do NOT join `pe_strip` in the spec — it is a **list**; separators are chosen at render time
- Do NOT put cleartext answers, digit maps, or explanations into the student site HTML/JS
- Do NOT ship a `google_site` product without Cursor Grok accepted images, GitHub Pages deploy, and a live `google_site_url`
- Do NOT put teacher PDFs / answer keys in the public Pages repo
- Do NOT auto-run Drive publish — ask after successful QA, wait for human approval
- Do NOT auto-run TPT listing draft — ask after Drive publish succeeds, wait for human approval; never click Submit/Publish

## Optional verification

```bash
cd ~/tpt_product && pytest -q
```

Report tersely: product title from `PRODUCT.subtitle`, `delivery_format`, artifact list, Pages URL, QA result.
