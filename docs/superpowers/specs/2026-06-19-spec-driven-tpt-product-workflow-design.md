# Spec-Driven TPT Product Workflow

**Date:** 2026-06-19
**Status:** Draft, awaiting user review

## Problem

The template at `~/tpt_product/` is supposed to be copied to `~/tpt_productN/` to create each new TPT product. The intent: edit one or two spec files in the new folder, run the build scripts, ship the product.

In practice: build scripts contain hardcoded duplicates of values that also live in `escape_room_content.py` (titles, color hex codes, grade text, output paths, standards lists, room icon rows). When a new product is scaffolded by copy-and-edit, the human updates `escape_room_content.py` but the hardcoded literals in `build_slides.py`, `build_pdfs.py`, `build_thumbnails.py` stay stale. Result: "the same product with different names."

The fix: a single source of truth that the build scripts cannot bypass.

## Goals

1. Build scripts contain zero product-specific literals — only layout/structure logic.
2. Adding a new product is a documented, scripted operation (`scaffold_new_product.py`), not a copy-and-pray dance.
3. Missing or malformed spec values fail loudly at import time, not silently in the generated artifacts.
4. A QA gate detects future regressions where someone adds a hardcoded title back into a build script.

## Non-Goals

- Supporting product types other than escape rooms.
- A web UI or interactive editor for `product_spec.yaml`.
- Versioning or migration of older `tpt_productN/` folders (they are independent snapshots).
- Generating SEO copy or TPT listing pages (the spec captures the data; rendering it is future work).

## Architecture

### File layout (canonical template at `~/tpt_product/`)

```
~/tpt_product/
├── product_spec.yaml         # NEW. Top-level product metadata (pure YAML).
├── escape_room_content.py    # KEPT, trimmed. ROOMS + TEACHER_NOTES only.
├── product.py                # NEW. Facade loader. Exposes PRODUCT.
├── build_slides.py           # REFACTORED. `from product import PRODUCT`.
├── build_pdfs.py             # REFACTORED. Same.
├── build_thumbnails.py       # REFACTORED. Same.
├── qa_check.py               # REFACTORED. Uses PRODUCT. Adds hardcoded-title scan.
├── scaffold_new_product.py   # NEW. Creates ~/tpt_productN/.
├── README.md                 # NEW (short). How to create a new product.
└── output/                   # generated artifacts (gitignored)
```

Every numbered descendant `~/tpt_productN/` is a snapshot of this template plus product-specific edits.

### Data flow

```
product_spec.yaml ──┐
                    ├─► product.py (_load + _validate) ─► PRODUCT (frozen dataclass)
escape_room_content.py ─┘                                            │
                                                                     │
                          ┌──────────────────┬────────────────┬──────┴───────┐
                          ▼                  ▼                ▼              ▼
                   build_slides.py    build_pdfs.py   build_thumbnails.py  qa_check.py
                          │                  │                │              │
                          └──────────────────┴────────┬───────┴──────────────┘
                                                      ▼
                                                  output/*.pptx
                                                  output/*.pdf
                                                  output/*.png
```

### `product_spec.yaml` schema

Pure YAML. Schema validated at import time by `product.py::_validate`. Concrete example using current product values:

```yaml
title: "Science Escape Room: 5th Grade NGSS Test Prep Review"
subtitle: "The Science Lab Lockdown"
short_title: "Science Lab Lockdown"
tagline: |
  A rogue AI has locked down the school science lab!
  Use your science knowledge to solve challenges and escape!

grade: "5th Grade"
subject: "Science"
standards_framework: "NGSS"
standards_list:
  - "5-PS1-1, 5-PS1-2, 5-PS1-3, 5-PS1-4"
  - "5-LS1-1, 5-LS2-1"
  - "5-ESS1-1, 5-ESS1-2, 5-ESS2-1, 5-ESS2-2, 5-ESS3-1"

theme_icons: "🧪 Matter  •  🌿 Life  •  🌍 Earth  •  🚀 Space"
emoji_prefix: "🔬"

colors:
  primary_dark: "1B3A4B"
  primary: "2E86AB"
  primary_light: "A3D5FF"
  accent: "F18F01"
  accent2: "C73E1D"
  success: "3BB273"
  bg_light: "F5F5F5"
  bg_white: "FFFFFF"
  text_dark: "1A1A2E"
  text_medium: "4A4A4A"
  room1: "6C63FF"
  room2: "2ECC71"
  room3: "E67E22"
  room4: "2980B9"

output_dir: "output"
output_files:
  intro_deck: "Intro_And_Room1.pptx"
  room_deck_pattern: "Room{n}.pptx"
  teacher_guide: "Teacher_Guide_Answer_Key.pdf"
  recording_sheet: "Student_Recording_Sheet.pdf"
  printable: "Printable_Escape_Room_5th_Grade_NGSS.pdf"
  thumbnail_square: "TPT_Cover_Square_1200x1200.png"
  thumbnail_preview: "TPT_Preview_Wide_1920x1080.png"
  thumbnail_small: "TPT_Thumbnail_600x600.png"

copyright_year: 2026
copyright_text: "© 2026 All rights reserved. For classroom use only. Not for redistribution."

seo:
  tpt_title: "5th Grade NGSS Science Escape Room - Test Prep Review Game"
  tpt_keywords: ["NGSS", "5th grade science", "escape room", "test prep", "review game"]
```

### `escape_room_content.py` after trim

Stays the same in spirit but loses the spec-y top-of-file constants. Remaining contents:

- `ROOMS` — list of room dicts (number, name, icon, color key, standard_label, intro, challenges, code).
- `TEACHER_NOTES` — setup/time/materials/differentiation.

Deleted from this file (now in `product_spec.yaml` or computed in `product.py`):

- `PRODUCT_TITLE`, `PRODUCT_SUBTITLE`, `TAGLINE` → spec.
- `MASTER_CODE` → computed in `product.py` from `ROOMS`.
- `COLORS` → spec.

### `product.py` facade

A single `PRODUCT` object that build scripts import. Frozen dataclass so build scripts cannot mutate. Validation runs at import time and raises `ValueError` for missing fields. Includes path helpers (`output_path(key)`, `room_deck_path(n)`) so build scripts never concatenate path strings.

The full module is approximately 80 lines. Key contract:

```python
from product import PRODUCT

PRODUCT.title              # str
PRODUCT.colors["accent"]   # str (hex without #)
PRODUCT.rooms              # list of room dicts
PRODUCT.master_code        # str, computed from ROOMS
PRODUCT.output_path("teacher_guide")  # Path
PRODUCT.room_deck_path(2)  # Path → output/Room2.pptx
```

### Build-script refactor pattern

Every build script gets the same surgery:

1. Add `from product import PRODUCT` at the top.
2. Remove imports of constants that now live in the spec (`PRODUCT_TITLE`, `COLORS`, `MASTER_CODE`, etc. from `escape_room_content`).
3. Replace every hardcoded literal that duplicates a spec/content value with the corresponding `PRODUCT.<attr>` reference.
4. Replace hardcoded `os.path.expanduser("~/tpt_product/output")` with `PRODUCT.output_dir` and `PRODUCT.output_path(key)`.
5. For PDF builders that need RGB tuples, add a tiny helper `hex_to_rgb_tuple(h)` so `PRODUCT.colors[...]` (hex strings) can be reused.
6. For `build_slides.py` choice-color array: derive from room colors (`[PRODUCT.colors[f"room{i+1}"] for i in range(4)]`) instead of a separate hardcoded list, so they stay in sync if the room palette changes.

### `qa_check.py` extensions

Existing checks (digit/answer consistency, master code) keep working with `PRODUCT.rooms` and `PRODUCT.master_code`.

Two new checks:

1. **Output existence**: after a build, every filename listed in `spec.output_files` must exist on disk under `output/`. Run this in CI mode (`python qa_check.py --post-build`).
2. **Hardcoded title scan**: load `product_spec.yaml`, then read each `build_*.py` file as plain text and search for the *string values* of `title`, `subtitle`, and `short_title` (e.g. the literal text `"The Science Lab Lockdown"`). The substring `PRODUCT.title` is fine — it's only a regression if the actual title text appears verbatim inside a `.py` file other than `product.py`. Same for grade, subject, and any filename listed in `output_files`. Any hit → fail with the file:line. This catches the original bug class: someone copies the template, edits the YAML, but pastes the old title back into a build script as a string literal.

### `scaffold_new_product.py`

Usage:

```bash
cd ~/tpt_product
python scaffold_new_product.py "The Resilience Vault" \
    --slug resilience-vault \
    --grade "4th Grade" \
    --subject "SEL"
```

Behavior:

1. Scan `~/` for `tpt_productN`, pick `N = max + 1` (or `1` if only `tpt_product` exists).
2. `shutil.copytree(SRC, DST, ignore=shutil.ignore_patterns("output", "__pycache__", ".git", "docs"))`.
3. Load destination `product_spec.yaml`, overwrite `title`/`subtitle`/`short_title` (and `grade`/`subject` if flags provided), keep everything else as inherited starting point.
4. Leave `escape_room_content.py` intact (rooms inherited; human edits in place).
5. Print next steps.

The script is approximately 80 lines: `argparse`, `shutil.copytree(ignore=...)`, `yaml.safe_load + edit + yaml.safe_dump`, a few `print`s.

## Migration plan

Done in this order; each step is independently testable.

1. Add `product_spec.yaml` to `~/tpt_product/` with values extracted from current `escape_room_content.py` + build scripts.
2. Add `product.py` (loader + validation) without yet changing the build scripts.
3. Trim `escape_room_content.py` to `ROOMS` + `TEACHER_NOTES` only.
4. Refactor in order: `qa_check.py`, `build_slides.py`, `build_pdfs.py`, `build_thumbnails.py`.
5. After **each** build-script refactor, regenerate the artifact and diff against the pre-refactor artifact:
   - `.pdf`: `pdftotext A.pdf - | diff - <(pdftotext B.pdf -)` for textual diff.
   - `.pptx`: `unzip -p A.pptx ppt/slides/slide1.xml | diff - <(unzip -p B.pptx ppt/slides/slide1.xml)` for each slide.
   - `.png`: `cmp` for byte-identical, or visual inspection (geometry should not change).
   - The refactor is pure → outputs must be visually indistinguishable (textual diffs may contain whitespace/ordering noise but no content changes).
6. Add `scaffold_new_product.py`.
7. Add the hardcoded-title scan in `qa_check.py` and verify it passes.
8. Write `README.md`.

## Testing strategy

- **Regression**: pre/post artifact diff after each script refactor (Step 5 above). This is the primary safety net.
- **`qa_check.py`**: runs as a gate after every build. Failing exit code blocks "good to ship."
- **Loader validation**: omit a required field from `product_spec.yaml` and confirm `import product` raises `ValueError` listing the missing field.
- **Scaffold smoke test**: run `scaffold_new_product.py "Test Product"`, cd into the new folder, run all build scripts + qa_check, confirm clean exit. Then delete the test folder.

## Error handling philosophy

Fail loudly at import time. The bug being fixed is silent staleness; the cure is loud failure.

- Missing spec field → `ValueError` from `_validate` with the missing key name.
- Unknown color key referenced by content → `KeyError` from dict access.
- Missing room data → `KeyError` from `ROOMS`.
- No silent fallbacks. No "default to last product's value." If you removed a field, you should know about it.

## Open questions

None blocking. The following are deliberate non-decisions (deferred to a future iteration):

- Whether `scaffold_new_product.py` should also git-init the new folder.
- Whether to validate room counts against `theme_icons` automatically.
- Whether `output_files.printable` should be templated from `slug` automatically rather than hand-edited.
