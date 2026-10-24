# TPT Escape Room — Durable Agent Memory

Cursor-first studio for Teachers Pay Teachers (TPT) digital escape rooms.
Hermes skills/memory are optional/legacy for this workflow; prefer in-repo
`MEMORY.md`, `PRODUCTS.md`, and `.cursor/skills/`.

## Repo model

| Path | Role |
|---|---|
| `~/tpt_product` | Canonical **template** git repo (spec-driven v1.2). Not a separate SKU to re-ship blindly. |
| `~/tpt_productN` | Scaffolded product folders (snapshots + edits). Not necessarily their own git repos. |

Catalog of known products: **PRODUCTS.md** (update when a product ships).
Workflow skills: **`.cursor/skills/`** (`tpt-escape-room-template`, `tpt-product-studio`).

## Standard workflow

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Title" --grade "4th Grade" --subject "Science"
cd ~/tpt_productN
# Edit product_spec.yaml + escape_room_content.py
# delivery_format: pptx (default) or google_site
python3 build_slides.py   # or google_site chain below
python3 build_pdfs.py && python3 build_thumbnails.py   # thumbnails also writes TPT_Listing_Copy.md
python3 qa_check.py --post-build   # requires listing copy + other artifacts
```

1. **Scaffold** from template (do not manually `cp *.py` between folders).
2. **Edit** `product_spec.yaml` (metadata, `pe_strip`, colors, `delivery_format`, `output_files`) and
   `escape_room_content.py` (`ROOMS`, challenges, digits, codes, teacher notes).
3. **Build** slides *or* sites → PDFs → thumbnails (listing copy is written here every time).
4. **QA** with `qa_check.py --post-build` (content + TODO + hardcoded-spec scan + artifacts,
   including `output/TPT_Listing_Copy.md`).
5. **Drive PDF publish (ask after QA):** agent asks; on yes run
   `python3 ~/tpt_drive_publish/publish_to_drive.py .` from the product folder.
   Not part of the default build `&&` chain. See escape-room skill.
6. **TPT listing draft (ask after Drive):** after Drive succeeds, agent asks if
   ready; on yes run `~/tpt_listing_publish` via **CDP Chrome only**
   (`start-chrome-cdp` → `TPT_LISTING_CDP=… create-draft`). Do **not** use
   `login` + default Playwright browser — Google Drive OAuth rejects it
   ("browser may not be secure"). Agent fills form fields; human attaches Drive
   folder and clicks Submit/Publish if attach fails or for final review. Camp
   Sum Quest (`tpt_product41`) shipped listing this way (2026-09-27). See
   escape-room skill.

### google_site preference (always — Unit 1 / product8 pattern)

Do **not** treat image gen or hosting as optional for Sites products. Follow
`.cursor/skills/tpt-escape-room-template` (Google Site mandatory chain):

1. Spec: `images.enabled: true`, `provider: cursor_grok`, `style: flat_educational_hybrid`
2. Generate hero + one establishing still per room (`room1.png` through `roomN.png`,
   N = `len(ROOMS)`) + celebration + final via Cursor GenerateImage; accept to
   `assets/generated/accepted/`. For `scene_overlay`, that still shows one wooden
   tray holding a placeholder. Each clue is an edit of it: `build_tray_edit_prompt`
   with the room file as the reference image, swapping only the tray object to
   match the question. Do not copy one still onto every clue. Do not write a new
   full scene per clue.
   Unlock posters are not a separate generation. Copy `scenes/{n}D.png` onto
   `unlock-room{n}.png` and `unlock-locked-room{n}.png`. The human supplies
   the unlock videos.
3. `python3 build_sites.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build`
   (`build_thumbnails.py` also writes `output/TPT_Listing_Copy.md`; `build_sites.py` embeds
   rooms/celebration/final when accepted files exist)
4. Deploy `output/{site_dir}/` to public GitHub Pages `rb15297/<kebab-slug>/` with `.nojekyll`
   (student site only — no teacher PDFs). Examples: rainforest-sensor-lockdown,
   energy-circuit-breakout, collision-energy-crisis
5. Set `google_site_url: https://rb15297.github.io/<slug>/`, rebuild PDFs, re-QA, verify HTTP 200

Buyers get the Pages link only (do not ship the HTML pack in the TPT zip).

New-idea research/planning → `tpt-product-studio`, then hand off to
`tpt-escape-room-template` for scaffold/build. Rebuild-only → escape-room skill.

## Content rules (escape rooms)

- Room count follows **`len(ROOMS)`**. Grades 3–5 year series stay **4 rooms × 4 challenges**. Grade 6 Maple Creek Lockdown uses **5 rooms × 4 challenges**. A 5-room spec defines `colors.room5`; do not require `room5` on 4-room products.
- Seasonal / sub-plan **minis**: **1 room × 4 challenges** (same digit rules).
- Each challenge: choices A–D with **4 distinct digits**; room `code` = sequence of
  correct-answer digits. Listing copy and site pacing follow `len(ROOMS)`.
- `pe_strip` is a **list** of PE codes (e.g. `["4-PS4", "4-ETS1"]`). Join/separators
  belong in build scripts at render time — never pre-joined in the spec.
- Scaffold leaves `TODO:` in `pe_strip`; QA fails until replaced.
- Per-room `blurb` / `domain_label` / `preview_name` may be science defaults — update
  for non-science products.
- Put titles, colors, copyright, filenames in **spec**; challenges/codes in **content**.
  Build scripts only: `from product import PRODUCT`.
- Teacher Guide PDF always ends with a **Leave a Review** section
  (`delivery_copy.TPT_REVIEW_ASK`). Do not drop this closer.
- New scaffolds enable **answer shuffle** (`answer_shuffle.enabled: true` + date seed).
  `PRODUCT` load remaps letters so no correct letter appears more than twice per room.
  Author in natural order; bump `seed` only to re-roll. Template demo stays unshuffled.

## Hard rules

- **Never hardcode** product titles, grades, colors, or output filenames in `build_*.py`.
  `qa_check.py` / `qa_scan.py` fail on verbatim spec values in build scripts.
- Prefer **`python3`** (not `python`).
- **Sanitize fancy Unicode** for fpdf2 (em dash, smart quotes, ellipsis, bullets → ASCII).
  `ln=` DeprecationWarnings in fpdf2 are harmless — ignore.
- Do not use obsolete paths: `PRODUCT_SPEC.md`, `build_pptx.py`, `build_workbook.py`
  (legacy era). Current facade is `product_spec.yaml` + `escape_room_content.py`.

## Pricing defaults

- Digital escape room: **~$7–$10**
- Dual print + digital: +$1–$3 premium
- Multi-activity no-prep pack: ~$4.95–$6.95
- Complete unit (print+digital): ~$11.95–$15.95

## Market notes (Spring 2026 research)

- K–5 oversaturated; **middle school (6–8) underserved**; 9–12 most underserved.
- **SEL** is a top teacher concern (TPT educator survey).
- Dual **print + digital** commands a premium; **"no-prep / click-and-assign"** is #1 priority.
- Peak seasons: EOY May–June; test prep April–May.
- Before proposing a new SKU, check **PRODUCTS.md** so research does not repeat shipped ideas.

## Communication

Keep status concise: **title**, **artifacts produced**, **QA result** (pass/fail + key errors).
On QA failure: TODO leftovers after scaffold, or digit/code mismatch in content.


## Kun Chen stack (Cursor integration)

Adopt selectively — TPT content products are not high-PR software repos.

| Tool | Use for TPT |
|---|---|
| **lavish-axi** | HTML product briefs during `tpt-product-studio` (Stage 1.5). `npx -y lavish-axi`. |
| **no-mistakes** | Gate pushes on the **template** repo only (`~/tpt_product`). Runs `scripts/template_gate.sh`. |
| **treehouse** | Parallel worktrees when refactoring the template — not for every `tpt_productN`. |
| **firstmate / gnhf** | Later: multi-agent crew / overnight research batches. Cursor is the first mate for now. |
| **axi** | Design standard if we add CLIs; prefer AXI-style agent output over raw MCP dumps. |

See `docs/agentic-stack.md` for install and gate wiring.

## Pointers

- Shipped / known catalog → `PRODUCTS.md` (add a row when a product ships).
- Build & scaffold details → `.cursor/skills/tpt-escape-room-template`
- Market research & new-product planning → `.cursor/skills/tpt-product-studio`
- Human onboarding → `README.md`
