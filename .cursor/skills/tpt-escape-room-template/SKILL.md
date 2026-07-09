---
name: tpt-escape-room-template
description: >
  Spec-driven TPT escape room build and scaffold workflow at ~/tpt_product/.
  Builds PPTX/PDF/thumbnail artifacts from product_spec.yaml and
  escape_room_content.py. Use when the user says "run tpt workflow",
  "run escape room workflow", "build escape room", "rebuild tpt product",
  "scaffold", or wants to generate/regenerate escape room artifacts.
---

# TPT Escape Room Template

## When to use

| Intent | Skill |
|---|---|
| Build / rebuild / scaffold escape room | **this skill** |
| Market research + brand-new product idea | `tpt-product-studio` |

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

## Prerequisites (once)

```bash
cd ~/tpt_product
pip install -r requirements.txt
```

Dependencies: `python-pptx`, `fpdf2`, `Pillow`, `PyYAML`, `pytest`. Always use `python3`.

## Build workflow

From the product directory:

```bash
cd ~/tpt_product   # or ~/tpt_productN
python3 build_slides.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

**Success:** `qa_check.py --post-build` exits 0 and prints `QA OK — content consistent. ... All output artifacts present.`

On QA failure: check for leftover `TODO` placeholders after scaffold, or digit/code mismatches in `escape_room_content.py`.

## New product workflow

```bash
cd ~/tpt_product
python3 scaffold_new_product.py "Product Title" --grade "5th Grade" --subject "Science"

cd ~/tpt_productN   # path printed by scaffold
# Edit product_spec.yaml — replace TODO in pe_strip, tagline, theme_icons, colors
# Edit escape_room_content.py — rooms, challenges, preview_name, blurb, domain_label

python3 build_slides.py && python3 build_pdfs.py && python3 build_thumbnails.py && python3 qa_check.py --post-build
```

Scaffold sets `pe_strip` to a `TODO:` list — QA fails until replaced.

## What to edit

| File | Contains |
|---|---|
| `product_spec.yaml` | title, subtitle, colors, `pe_strip` (list), standards, output filenames |
| `escape_room_content.py` | `ROOMS` (challenges, digits, codes), `TEACHER_NOTES`, per-room `preview_name` |
| `build_*.py` | layout only — imports `from product import PRODUCT` |

Never hardcode titles, grades, or filenames in build scripts. `qa_scan.py` / `qa_check.py` enforce this.

## Output artifacts (`output/`)

- `Intro_And_Room1.pptx`, `Room2.pptx`, `Room3.pptx`, `Room4.pptx`
- `Teacher_Guide_Answer_Key.pdf`, `Student_Recording_Sheet.pdf`, `Printable_Escape_Room_*.pdf`
- `TPT_Cover_Square_1200x1200.png`, `TPT_Preview_Wide_1920x1080.png`, `TPT_Thumbnail_600x600.png`

Filenames come from `product_spec.yaml` → `output_files`.

## Pedagogy

- One PPTX deck per room (Room 1 includes title + instructions; Room 4 includes final unlock + credits)
- Per room: intro → all challenges → one teacher check-in slide → room code slide
- Teacher gives one digit per student-chosen answer; students test the digit string on the code slide
- Each challenge: `digits: {"A": "4", "B": "1", ...}` (4 distinct digits); room `code` = correct-answer digit sequence
- Prefer exactly **4 challenges per room**

## Pitfalls (do NOT)

- Do NOT copy `*.py` between `tpt_productN` folders — use `scaffold_new_product.py`
- Do NOT use `build_pptx.py`, `build_workbook.py`, or `PRODUCT_SPEC.md` — obsolete
- Do NOT patch hardcoded titles into `build_*.py` — use `product_spec.yaml`
- Do NOT join `pe_strip` in the spec — it is a **list**; separators are chosen at render time

## Optional verification

```bash
cd ~/tpt_product && pytest -q
```

Report tersely: product title from `PRODUCT.subtitle`, artifact list, QA result.
