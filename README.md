# TPT Product Template

The canonical template for spec-driven TPT escape-room products. Each numbered
sibling `~/tpt_productN/` is a snapshot of this folder plus product-specific edits.

## Quick start: create a new product

```bash
cd ~/tpt_product
python scaffold_new_product.py "The Resilience Vault" --grade "4th Grade" --subject "SEL"
# → creates ~/tpt_productN/ with the new title

cd ~/tpt_productN
# 1. Edit product_spec.yaml:
#      - Replace scaffold TODO in pe_strip (list of PE codes, e.g. ["4-LS1", "4-PS3"])
#      - tagline, theme_icons, colors, standards_list, output_files
# 2. Edit escape_room_content.py:
#      - Per room: name, preview_name, domain_label, blurb, intro,
#        challenges, answers, digits, codes
python build_slides.py
python build_pdfs.py
python build_thumbnails.py
python qa_check.py --post-build
```

`scaffold_new_product.py` copies the template (including `.cursor/` rules/skills,
`MEMORY.md`, and `PRODUCTS.md`) and overwrites title fields. It also sets
`pe_strip` to a `TODO:` placeholder list — `qa_check.py` fails until you replace
it. Per-room `blurb`, `domain_label`, and `preview_name` in
`escape_room_content.py` are science-specific defaults; update them for non-science
products.

## File layout

| File | Role |
|---|---|
| `product_spec.yaml` | Single source of truth for product metadata. |
| `escape_room_content.py` | `ROOMS` (challenges, answers, codes) + `TEACHER_NOTES`. |
| `product.py` | Loader: combines spec + content into one `PRODUCT` object. |
| `build_slides.py` | Builds `.pptx` decks. Imports `PRODUCT`. |
| `build_pdfs.py` | Builds teacher guide, recording sheet, printable. Imports `PRODUCT`. |
| `build_thumbnails.py` | Builds TPT listing images. Imports `PRODUCT`. |
| `qa_check.py` | Validates content, TODO placeholders, hardcoded-spec scan; `--post-build` checks output files exist. |
| `qa_scan.py` | Implementation of the hardcoded-value scan. |
| `scaffold_new_product.py` | Creates the next `~/tpt_productN/` (copies `.cursor/` rules/skills). |
| `MEMORY.md` | Durable Cursor agent preferences (workflow, content rules, pricing). |
| `PRODUCTS.md` | Catalog of known products — update when a product ships. |
| `.cursor/rules/` | Always-apply Cursor rules for this template. |
| `.cursor/skills/` | Project skills: `tpt-escape-room-template`, `tpt-product-studio`. |
| `output/` | Generated artifacts. Gitignored. |
| `scripts/template_gate.sh` | Template validation: pytest + qa_check (for humans, Cursor, no-mistakes). |
| `docs/agentic-stack.md` | How Lavish / no-mistakes / treehouse fit this repo. |
| `docs/plans/` | Lavish HTML (or markdown) product briefs awaiting approval. |
| `tests/` | pytest test suite for `product.py`, `qa_check.py`, `qa_scan.py`, `scaffold_new_product.py`. |


## Cursor (preferred over Hermes)

Open `~/tpt_product` (or a scaffolded `~/tpt_productN`) in Cursor Agent mode.

- **Rules:** `.cursor/rules/tpt.mdc` always applies (spec-first, no hardcoded titles).
- **Skills:** `tpt-product-studio` (research/plan + Lavish HTML brief) → `tpt-escape-room-template` (scaffold/build/QA).
- **Memory:** read `MEMORY.md` + `PRODUCTS.md` before proposing or scaffolding a new product.
- Scaffold copies `.cursor/` into each new `tpt_productN` so the same guidance travels with the product.
- **Template gate:** `./scripts/template_gate.sh` (`pytest` + `qa_check.py`) before claiming template changes done.
- **Agentic stack:** Lavish + optional no-mistakes — see `docs/agentic-stack.md`.

Example prompts: "run tpt workflow", "create a new TPT escape room for 6th grade SEL".

## How the spec is consumed

Build scripts never read `product_spec.yaml` directly. They only do:

```python
from product import PRODUCT

PRODUCT.title              # spec
PRODUCT.colors["accent"]   # spec (hex string, no #)
PRODUCT.pe_strip           # spec (list of PE-code strings; joined at render time)
PRODUCT.rooms              # content
PRODUCT.rooms[0]["preview_name"]  # content (short label for thumbnail cards)
PRODUCT.master_code        # derived from content
PRODUCT.output_path("teacher_guide")  # spec-driven Path
```

`pe_strip` is a **list** (e.g. `["5-PS1", "5-LS1"]`). Build scripts choose
separators when joining — square thumbnails use `"  |  "`, wide preview uses
`" | "`. This keeps separator choice out of the spec.

If a field is missing from `product_spec.yaml`, `import product` raises
`ValueError` at the first build script that tries to use it. Loud failure
is intentional — the original bug being prevented was silent staleness.

## QA gate

```bash
python qa_check.py              # content + TODO + hardcoded-spec scan
python qa_check.py --post-build # above + verify every output_files artifact exists
```

Run `--post-build` after `build_slides.py`, `build_pdfs.py`, and
`build_thumbnails.py` to confirm nothing failed silently.

## Don't do this

- Don't paste product titles, grades, colors, or filenames into `build_*.py` as
  string literals. `qa_check.py` runs a scan and will fail if any spec value
  appears verbatim in a build script.
- Don't add fields to `escape_room_content.py` that belong in the spec
  (titles, color palettes, copyright text). Put them in `product_spec.yaml`
  and add them to `product.py` if needed.
- Don't ship a scaffolded product without replacing `TODO:` placeholders in
  `pe_strip` and per-room fields (`qa_check.py` blocks this).

## Tests

```bash
pip install -r requirements.txt
pytest -v
```
