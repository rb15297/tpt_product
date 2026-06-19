# TPT Product Template

The canonical template for spec-driven TPT escape-room products. Each numbered
sibling `~/tpt_productN/` is a snapshot of this folder plus product-specific edits.

## Quick start: create a new product

```bash
cd ~/tpt_product
python scaffold_new_product.py "The Resilience Vault" --grade "4th Grade" --subject "SEL"
# → creates ~/tpt_productN/ with the new title

cd ~/tpt_productN
# 1. Edit product_spec.yaml: tagline, theme_icons, colors, standards_list, output_files
# 2. Edit escape_room_content.py: room names, intros, challenges, answers, digits, codes
python build_slides.py
python build_pdfs.py
python build_thumbnails.py
python qa_check.py
```

## File layout

| File | Role |
|---|---|
| `product_spec.yaml` | Single source of truth for product metadata. |
| `escape_room_content.py` | `ROOMS` (challenges, answers, codes) + `TEACHER_NOTES`. |
| `product.py` | Loader: combines spec + content into one `PRODUCT` object. |
| `build_slides.py` | Builds `.pptx` decks. Imports `PRODUCT`. |
| `build_pdfs.py` | Builds teacher guide, recording sheet, printable. Imports `PRODUCT`. |
| `build_thumbnails.py` | Builds TPT listing images. Imports `PRODUCT`. |
| `qa_check.py` | Validates content + scans build scripts for hardcoded spec values. |
| `qa_scan.py` | Implementation of the hardcoded-value scan. |
| `scaffold_new_product.py` | Creates the next `~/tpt_productN/`. |
| `output/` | Generated artifacts. Gitignored. |
| `tests/` | pytest test suite for `product.py`, `qa_scan.py`, `scaffold_new_product.py`. |

## How the spec is consumed

Build scripts never read `product_spec.yaml` directly. They only do:

```python
from product import PRODUCT

PRODUCT.title              # spec
PRODUCT.colors["accent"]   # spec
PRODUCT.rooms              # content
PRODUCT.master_code        # derived from content
PRODUCT.output_path("teacher_guide")  # spec-driven Path
```

If a field is missing from `product_spec.yaml`, `import product` raises
`ValueError` at the first build script that tries to use it. Loud failure
is intentional — the original bug being prevented was silent staleness.

## Don't do this

- Don't paste product titles, grades, colors, or filenames into `build_*.py` as
  string literals. `qa_check.py` runs a scan and will fail if any spec value
  appears verbatim in a build script.
- Don't add fields to `escape_room_content.py` that belong in the spec
  (titles, color palettes, copyright text). Put them in `product_spec.yaml`
  and add them to `product.py` if needed.

## Tests

```bash
pip install -r requirements.txt
pytest -v
```
