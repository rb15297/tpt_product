# Spec-Driven TPT Product Workflow v1.1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Close the v1.0 final-review gaps (I1–I5): wire dead helpers, eliminate remaining hardcoded spec/content duplicates in PDF and thumbnail builders, and broaden the QA hardcoded-string scan.

**Architecture:** Extend `product_spec.yaml` + `escape_room_content.py` ROOMS with thumbnail-specific fields (`pe_strip`, per-room `blurb`/`domain_label`/`domain_icon`). Refactor `build_pdfs.py` to derive all brand colors from `PRODUCT.colors` via `hex_to_rgb_tuple`. Refactor `build_thumbnails.py` to read room labels/blurbs and the standards strip from `PRODUCT`. Expand `qa_scan.py` to scan all `*.py` files (with an allowlist) and grep additional spec needles including `output_files` values and tagline line 1.

**Tech Stack:** Python 3.11+, PyYAML, fpdf2, Pillow, pytest. Verification: `python3 -m pytest`, `python3 qa_check.py`, `pdftotext` diff (PDFs), `cmp` (PNGs).

**Design doc:** `docs/superpowers/specs/2026-06-19-spec-driven-tpt-product-workflow-design.md`

**Previous plan (v1.0):** `docs/superpowers/plans/2026-06-19-spec-driven-tpt-product-workflow.md`

**Working directory:** `/home/ross/tpt_product/` (on `master`, tagged `v1.0-spec-driven`)

**Baseline tag:** `v1.0-spec-driven` (21/21 tests passing)

---

## File map (v1.1)

| File | Role in v1.1 |
|------|----------------|
| `product_spec.yaml` | Add `pe_strip` top-level field |
| `product.py` | Load + validate `pe_strip`; expose on `Product` |
| `escape_room_content.py` | Add `blurb`, `domain_label`, `domain_icon` to each room dict |
| `build_pdfs.py` | Wire `hex_to_rgb_tuple`; fix `(43,58,75)` → `primary_dark`; dynamic deck list + tagline |
| `build_thumbnails.py` | Read domain strip, room cards, standards strip from spec/content |
| `qa_scan.py` | `SCAN_GLOB = "*.py"`; expanded needles |
| `tests/test_product.py` | Tests for `pe_strip` + room thumbnail fields |
| `tests/test_qa_hardcoded_scan.py` | TDD tests for expanded scan + non-tautological allowlist tests |

No new files beyond this list.

---

## Task A: Add thumbnail spec fields (`product_spec.yaml`, `product.py`, `escape_room_content.py`)

**Why first:** Tasks B–D depend on `PRODUCT.pe_strip` and per-room thumbnail metadata being loadable at import time.

**Files:**
- Modify: `product_spec.yaml` (add `pe_strip` after `standards_list`)
- Modify: `product.py` (`_REQUIRED_TOP_LEVEL`, `Product` dataclass, `_load`)
- Modify: `escape_room_content.py` (add 3 keys to each of 4 room dicts)
- Modify: `tests/test_product.py` (TDD for new fields)

### Step A.1: Write failing tests for new fields

Add to `tests/test_product.py`:

```python
def test_product_loads_pe_strip(isolated_product):
    import product
    assert hasattr(product.PRODUCT, "pe_strip")
    assert isinstance(product.PRODUCT.pe_strip, str)
    assert "5-PS1" in product.PRODUCT.pe_strip


def test_product_rooms_have_thumbnail_fields(isolated_product):
    import product
    for room in product.PRODUCT.rooms:
        assert "blurb" in room, f"room {room['number']} missing blurb"
        assert "domain_label" in room, f"room {room['number']} missing domain_label"
        assert "domain_icon" in room, f"room {room['number']} missing domain_icon"
```

Update `_write_spec` base dict to include:

```python
"pe_strip": "5-PS1 | 5-LS1",
```

Update `_write_content` minimal ROOMS entries to include:

```python
"blurb": "line1\nline2",
"domain_label": "D1",
"domain_icon": "X1",
```

- [ ] **Step A.1: Write failing tests** (code above)

- [ ] **Step A.2: Run tests to verify they fail**

```bash
cd /home/ross/tpt_product
python3 -m pytest tests/test_product.py::test_product_loads_pe_strip tests/test_product.py::test_product_rooms_have_thumbnail_fields -v
```

Expected: FAIL (`pe_strip` missing on Product; room keys missing)

- [ ] **Step A.3: Add `pe_strip` to `product_spec.yaml`**

Insert after `standards_list` block:

```yaml
pe_strip: "5-PS1  |  5-LS1  |  5-LS2  |  5-ESS1  |  5-ESS2  |  5-ESS3"
```

This is the exact string currently hardcoded in `build_thumbnails.py` line 232 (square cover standards strip).

- [ ] **Step A.4: Update `product.py`**

Add `"pe_strip"` to `_REQUIRED_TOP_LEVEL` list (after `"standards_list"`).

Add field to `Product` dataclass:

```python
    pe_strip: str
```

In `_load()`, pass through:

```python
        pe_strip=spec["pe_strip"],
```

- [ ] **Step A.5: Add thumbnail fields to each room in `escape_room_content.py`**

Add these three keys to **each** of the 4 room dicts (immediately after `"standard_label"` is a good anchor). Values reproduce current `build_thumbnails.py` hardcodes:

**Room 1** (`"number": 1`):

```python
        "domain_label": "Matter",
        "domain_icon": "PS1",
        "blurb": "Properties, Conservation\nof Mass, Chemical Changes",
```

**Room 2** (`"number": 2`):

```python
        "domain_label": "Ecosystems",
        "domain_icon": "LS",
        "blurb": "Plant Growth, Food Webs\nMatter Cycling",
```

Note: square cover domain strip uses `"Ecosystems"` (not `"Life"`). Wide preview card titles use the first word of `room["name"]` in Task C — that yields `"Life"` from `"Life Lab"`.

**Room 3** (`"number": 3`):

```python
        "domain_label": "Earth",
        "domain_icon": "ESS2",
        "blurb": "Earth's Spheres, Water\nDistribution, Resources",
```

**Room 4** (`"number": 4`):

```python
        "domain_label": "Space",
        "domain_icon": "ESS1",
        "blurb": "Star Brightness, Shadows\nSeasonal Constellations",
```

- [ ] **Step A.6: Run tests**

```bash
python3 -m pytest tests/test_product.py -v
python3 qa_check.py
```

Expected: all product tests PASS; `qa_check.py` exits 0.

- [ ] **Step A.7: Commit**

```bash
git add product_spec.yaml product.py escape_room_content.py tests/test_product.py
git commit -m "feat: add pe_strip and per-room thumbnail metadata to spec/content"
```

---

## Task B: Refactor `build_pdfs.py` — colors, deck filenames, tagline

**Why:** `hex_to_rgb_tuple` exists but is unused; ~45 raw RGB tuples remain; `(43,58,75)` is wrong (should be `primary_dark` = `(27,58,75)`); deck overview and tagline are hardcoded (I1–I3).

**Files:**
- Modify: `build_pdfs.py`

**Verification strategy:** Snapshot pre-refactor PDF text via `pdftotext`. Refactor. Rebuild. Diff. **Expected intentional diffs:**
1. Printable cover line 2: hardcoded `"Solve challenges in 4 rooms..."` → spec tagline line 2 `"Use your science knowledge..."` (I3 bug fix).
2. No other text diffs if `output_files` unchanged.
3. Color changes (`primary_dark` fix) are not visible in `pdftotext` output.

- [ ] **Step B.1: Confirm `pdftotext` available**

```bash
which pdftotext
```

Expected: `/usr/bin/pdftotext`

- [ ] **Step B.2: Build pre-refactor PDFs and snapshot text**

```bash
cd /home/ross/tpt_product
python3 build_pdfs.py
mkdir -p /tmp/pdf_v11_pre /tmp/pdf_v11_post
for f in output/Teacher_Guide_Answer_Key.pdf output/Student_Recording_Sheet.pdf output/Printable_Escape_Room_5th_Grade_NGSS.pdf; do
  pdftotext -layout "$f" "/tmp/pdf_v11_pre/$(basename "$f").txt"
done
ls -lh /tmp/pdf_v11_pre/
```

- [ ] **Step B.3: Add module-level color constants from `PRODUCT.colors`**

Immediately after `hex_to_rgb_tuple`, add:

```python
def _rgb(key: str) -> tuple[int, int, int]:
    return hex_to_rgb_tuple(PRODUCT.colors[key])

# Brand colors from spec
PRIMARY_DARK = _rgb("primary_dark")   # was wrongly (43, 58, 75) in many places
PRIMARY = _rgb("primary")             # (46, 134, 171)
ACCENT = _rgb("accent")               # (241, 143, 1)
SUCCESS = _rgb("success")             # (59, 178, 115)
TEXT_DARK = _rgb("text_dark")         # (26, 26, 46) — replaces (30, 30, 30)
TEXT_MEDIUM = _rgb("text_medium")     # (74, 74, 74) — replaces (80, 80, 80)
WHITE = (255, 255, 255)
# UI chrome grays not in spec — keep as named constants
GRAY_HEADER = (100, 100, 100)
GRAY_FOOTER = (150, 150, 150)
GRAY_MUTED = (120, 120, 120)
GRAY_LABEL = (50, 50, 50)
GRAY_SUB = (60, 60, 60)
```

- [ ] **Step B.4: Update `EscapeRoomPDF` helper defaults**

Change method signatures and bodies:

```python
    def section_title(self, text, r=None, g=None, b=None):
        if r is None:
            r, g, b = PRIMARY_DARK
        self.set_font('Helvetica', 'B', 16)
        self.set_text_color(r, g, b)
        ...

    def sub_title(self, text, r=None, g=None, b=None):
        if r is None:
            r, g, b = PRIMARY
        ...
```

Update `header()` to use `GRAY_HEADER`, `footer()` to use `GRAY_FOOTER`.
Update `body_text()` / `bullet_list()` to use `TEXT_DARK`.

- [ ] **Step B.5: Replace all inline `set_text_color` / `set_draw_color` / `set_fill_color` calls**

Use this mapping throughout `build_teacher_guide`, `build_recording_sheet`, `build_printable_version`:

| Old tuple | Replace with |
|-----------|--------------|
| `(43, 58, 75)` | `PRIMARY_DARK` |
| `(46, 134, 171)` | `PRIMARY` |
| `(241, 143, 1)` | `ACCENT` |
| `(59, 178, 115)` | `SUCCESS` |
| `(30, 30, 30)` | `TEXT_DARK` |
| `(80, 80, 80)` | `TEXT_MEDIUM` |
| `(50, 50, 50)` | `GRAY_LABEL` |
| `(60, 60, 60)` | `GRAY_SUB` |
| `(100, 100, 100)` | `GRAY_HEADER` |
| `(120, 120, 120)` | `GRAY_MUTED` |
| `(150, 150, 150)` | `GRAY_FOOTER` |
| `(255, 255, 255)` | `WHITE` |

For `section_title("Answer Key", r=59, g=178, b=115)` use `section_title("Answer Key", *SUCCESS)`.

Verify `hex_to_rgb_tuple` is now called (via `_rgb`) — no dead code.

- [ ] **Step B.6: Replace hardcoded deck filenames (I2)**

In `build_teacher_guide()`, replace the `pdf.body_text(...)` block at lines 193–196:

```python
    intro_deck = PRODUCT.output_files["intro_deck"]
    room_pat = PRODUCT.output_files["room_deck_pattern"]
    pdf.body_text(
        f"Includes four decks: {intro_deck} (title, how-to-play, Room 1), "
        f"{room_pat.format(n=2)}, {room_pat.format(n=3)}, and "
        f"{room_pat.format(n=4)} (Room 4 plus final unlock and credits)."
    )
```

- [ ] **Step B.7: Replace hardcoded tagline lines (I3)**

In `build_printable_version()`, replace lines 406–407:

```python
    for line in PRODUCT.tagline.splitlines():
        pdf.cell(0, 8, line, new_x="LMARGIN", new_y="NEXT", align='C')
```

Remove the two hardcoded `pdf.cell(...)` calls.

- [ ] **Step B.8: Build post-refactor PDFs and diff**

```bash
python3 build_pdfs.py
for f in output/Teacher_Guide_Answer_Key.pdf output/Student_Recording_Sheet.pdf output/Printable_Escape_Room_5th_Grade_NGSS.pdf; do
  pdftotext -layout "$f" "/tmp/pdf_v11_post/$(basename "$f").txt"
done
for f in Teacher_Guide_Answer_Key.pdf Student_Recording_Sheet.pdf Printable_Escape_Room_5th_Grade_NGSS.pdf; do
  echo "==== diff for $f ===="
  diff -u "/tmp/pdf_v11_pre/$f.txt" "/tmp/pdf_v11_post/$f.txt" || true
done
```

Expected:
- `Teacher_Guide` and `Student_Recording_Sheet`: **zero diff**
- `Printable`: one line changed (tagline line 2: spec text replaces stale hardcode)

If Teacher Guide differs, investigate — deck overview string must match pre-refactor byte-for-byte when filenames unchanged.

- [ ] **Step B.9: Run full test suite + QA**

```bash
python3 -m pytest -v
python3 qa_check.py
```

Expected: 23/23 tests PASS (21 existing + 2 from Task A); QA OK.

- [ ] **Step B.10: Commit**

```bash
git add build_pdfs.py
git commit -m "refactor: build_pdfs.py uses PRODUCT colors, output_files, and tagline"
```

---

## Task C: Refactor `build_thumbnails.py` — spec/content-driven labels

**Why:** Domain strip, room preview cards, and standards strip still hardcode science-specific strings (I4).

**Files:**
- Modify: `build_thumbnails.py`

**Verification strategy:** Byte-identical PNG output via `cmp` against pre-refactor copies.

- [ ] **Step C.1: Snapshot pre-refactor thumbnails**

```bash
cd /home/ross/tpt_product
python3 build_thumbnails.py
mkdir -p /tmp/png_v11_pre
cp output/TPT_Cover_Square_1200x1200.png output/TPT_Preview_Wide_1920x1080.png output/TPT_Thumbnail_600x600.png /tmp/png_v11_pre/
```

- [ ] **Step C.2: Replace domain strip in `build_square_cover()`**

Delete hardcoded `domains` and `domain_icons` lists (lines 195–197). Replace the loop body to read from `PRODUCT.rooms`:

```python
    for i, room in enumerate(PRODUCT.rooms):
        x = start_x + i * (box_w + 30)
        draw_rounded_rect(draw, [x, strip_y + 10, x + box_w, strip_y + 58], 8, domain_colors[i])
        draw_centered_text(draw, room["domain_label"], strip_y + 18, font_domain, COLORS["white"], x * 2 + box_w)
```

Keep `domain_colors = [COLORS["room1"], COLORS["room2"], COLORS["room3"], COLORS["room4"]]`.

- [ ] **Step C.3: Replace standards strip in `build_square_cover()`**

Replace line 232:

```python
    draw_centered_text(draw, PRODUCT.pe_strip, 745, font_std, COLORS["near_white"], w)
```

- [ ] **Step C.4: Replace wide-preview standards line**

Replace lines 315–316:

```python
    pe_wide = "Covers: " + PRODUCT.pe_strip.replace("  |  ", " | ")
    draw.text((60, 360), pe_wide, font=font_std, fill=COLORS["near_white"])
```

Verify: `"5-PS1  |  5-LS1  |  ...".replace("  |  ", " | ")` → `"5-PS1 | 5-LS1 | ..."` matching current wide format.

- [ ] **Step C.5: Replace room preview cards in `build_wide_preview()`**

Delete hardcoded `rooms` list (lines 337–342). Replace loop:

```python
    for i, room in enumerate(PRODUCT.rooms):
        preview_name = f"Room {room['number']}: {room['name'].split()[0]}"
        color = COLORS[room["color"]]
        desc = room["blurb"]
        row = i // 2
        col = i % 2
        ...
        draw.text((cx + 15, cy + 15), preview_name, font=font_room, fill=COLORS["white"])
        lines = desc.split('\n')
        ...
```

Using `room["name"].split()[0]` preserves current wide-preview titles (`Matter`, `Life`, `Earth`, `Space`) while square strip uses `domain_label` (`Ecosystems` for room 2).

- [ ] **Step C.6: Build post-refactor thumbnails and byte-compare**

```bash
python3 build_thumbnails.py
for f in TPT_Cover_Square_1200x1200.png TPT_Preview_Wide_1920x1080.png TPT_Thumbnail_600x600.png; do
  echo "==== cmp $f ===="
  cmp "/tmp/png_v11_pre/$f" "output/$f" && echo "IDENTICAL" || echo "DIFFER"
done
```

Expected: all three `IDENTICAL`.

- [ ] **Step C.7: Full rebuild — verify all 10 artifacts**

```bash
python3 build_slides.py
python3 build_pdfs.py
python3 build_thumbnails.py
ls -1 output/
```

Expected 10 files:
- 4 `.pptx` decks
- 3 `.pdf`
- 3 `.png`

- [ ] **Step C.8: Run tests + QA**

```bash
python3 -m pytest -v
python3 qa_check.py
```

Expected: all tests PASS; QA OK.

- [ ] **Step C.9: Commit**

```bash
git add build_thumbnails.py
git commit -m "refactor: build_thumbnails.py uses PRODUCT pe_strip and room thumbnail fields"
```

---

## Task D: Expand `qa_scan.py` — broader glob + more needles (TDD)

**Why:** `SCAN_GLOB = "build_*.py"` never scans `product.py`/`escape_room_content.py`, making allowlist tests tautological (I5). Needles miss `output_files`, grade/subject/framework, tagline line 1 (I2/I3 regression gap).

**Files:**
- Modify: `qa_scan.py`
- Modify: `tests/test_qa_hardcoded_scan.py`

- [ ] **Step D.1: Write failing tests for expanded scan**

Add to `tests/test_qa_hardcoded_scan.py`. Update `fake_workspace` fixture spec to include `pe_strip`:

```python
        pe_strip: "5-PS1 | 5-LS1",
```

Add new tests:

```python
def test_scan_fails_on_hardcoded_output_filename(fake_workspace):
    """output_files values like intro_deck filename must not appear verbatim in scripts."""
    from qa_scan import scan_workspace
    (fake_workspace / "build_pdfs.py").write_text('path = "Intro.pptx"\n')
    violations = scan_workspace(fake_workspace)
    assert any("Intro.pptx" in v for v in violations)


def test_scan_fails_on_hardcoded_grade(fake_workspace):
    from qa_scan import scan_workspace
    (fake_workspace / "build_slides.py").write_text('g = "5th Grade"\n')
    violations = scan_workspace(fake_workspace)
    assert any("5th Grade" in v for v in violations)


def test_scan_fails_on_hardcoded_tagline_first_line(fake_workspace):
    from qa_scan import scan_workspace
    (fake_workspace / "build_pdfs.py").write_text('x = "t"\n')  # tagline is "t" in fixture — use longer
    # Override spec with multiline tagline for this test
    spec_text = (fake_workspace / "product_spec.yaml").read_text()
    spec_text = spec_text.replace('tagline: "t"', 'tagline: "First line here\\nsecond"\n')
    (fake_workspace / "product_spec.yaml").write_text(spec_text)
    (fake_workspace / "build_pdfs.py").write_text('x = "First line here"\n')
    violations = scan_workspace(fake_workspace)
    assert any("First line here" in v for v in violations)


def test_scan_flags_non_allowlisted_py_files(fake_workspace):
    """*.py glob must scan files outside build_*.py pattern."""
    from qa_scan import scan_workspace
    (fake_workspace / "orphan_helper.py").write_text('"Forbidden Title 12345"\n')
    violations = scan_workspace(fake_workspace)
    assert any("orphan_helper.py" in v for v in violations)


def test_scan_ignores_product_py_itself(fake_workspace):
    """product.py is allowed to contain spec values (it constructs them)."""
    from qa_scan import scan_workspace
    (fake_workspace / "product.py").write_text('title = "Forbidden Title 12345"\n')
    violations = scan_workspace(fake_workspace)
    assert violations == []


def test_scan_ignores_escape_room_content(fake_workspace):
    """escape_room_content.py may legitimately contain narrative text."""
    from qa_scan import scan_workspace
    (fake_workspace / "escape_room_content.py").write_text(
        'narrative = "Forbidden Title 12345"\n'
    )
    violations = scan_workspace(fake_workspace)
    assert violations == []
```

Replace the existing tautological `test_scan_ignores_product_py_itself` and `test_scan_ignores_escape_room_content` with the versions above (they now create actual `*.py` files that would be scanned).

- [ ] **Step D.2: Run new tests to verify they fail**

```bash
python3 -m pytest tests/test_qa_hardcoded_scan.py::test_scan_fails_on_hardcoded_output_filename \
  tests/test_qa_hardcoded_scan.py::test_scan_fails_on_hardcoded_grade \
  tests/test_qa_hardcoded_scan.py::test_scan_fails_on_hardcoded_tagline_first_line \
  tests/test_qa_hardcoded_scan.py::test_scan_flags_non_allowlisted_py_files -v
```

Expected: FAIL (scan doesn't catch these yet; orphan file not scanned)

- [ ] **Step D.3: Implement expanded `qa_scan.py`**

Change:

```python
SCAN_GLOB = "*.py"
```

Replace `_needles`:

```python
def _needles(spec: dict) -> list[str]:
    """Strings whose verbatim appearance in Python scripts indicates a hardcoded duplicate."""
    needles = [
        spec["title"],
        spec["subtitle"],
        spec["short_title"],
        spec["grade"],
        spec["subject"],
        spec["standards_framework"],
    ]
    # First line of tagline only (multi-line taglines shouldn't force full-string match)
    tagline_first = spec["tagline"].splitlines()[0]
    if tagline_first:
        needles.append(tagline_first)
    # All output artifact filenames
    for val in spec["output_files"].values():
        if isinstance(val, str) and val:
            needles.append(val)
    return needles
```

Update `scan_workspace` glob loop:

```python
    for path in sorted(root.glob(SCAN_GLOB)):
        if path.name in ALLOWED_FILES:
            continue
        if path.name.startswith("test_") or path.name.endswith("_test.py"):
            continue
        ...
```

Skip `tests/` directory files if any appear at root — the glob is `root.glob("*.py")` so only top-level `.py` files. No change needed unless tests are copied to root (they aren't).

Update module docstring to reflect `*.py` scan scope.

- [ ] **Step D.4: Run all qa scan tests**

```bash
python3 -m pytest tests/test_qa_hardcoded_scan.py -v
```

Expected: all PASS.

- [ ] **Step D.5: Run full suite + QA check (must catch I2/I3 if reintroduced)**

```bash
python3 -m pytest -v
python3 qa_check.py
```

Expected: all tests PASS; hardcoded scan OK; QA exits 0.

Verify scan would fail on stale hardcodes — quick sanity:

```bash
python3 -c "
from qa_scan import scan_workspace
from pathlib import Path
v = scan_workspace(Path('.'))
print('violations:', len(v))
for x in v[:5]: print(x)
"
```

Expected: `violations: 0`

- [ ] **Step D.6: Commit**

```bash
git add qa_scan.py tests/test_qa_hardcoded_scan.py
git commit -m "feat: broaden qa_scan to all *.py with expanded spec needles"
```

---

## Final verification (after all 4 tasks)

- [ ] **Run complete verification**

```bash
cd /home/ross/tpt_product
python3 -m pytest -v
python3 qa_check.py
rm -rf output && python3 build_slides.py && python3 build_pdfs.py && python3 build_thumbnails.py
ls -1 output/ | wc -l
```

Expected: tests PASS (≥25); QA OK; exactly 10 output files.

- [ ] **Optional tag**

```bash
git tag v1.1-spec-driven
```

---

## Self-review checklist

| Requirement | Task |
|-------------|------|
| I1: wire `hex_to_rgb_tuple`, fix `(43,58,75)` | B |
| I2: dynamic deck filenames from `output_files` | B (+ scan catches in D) |
| I3: tagline via `splitlines()` | B (+ scan catches in D) |
| I4: thumbnail domains/blurbs/pe_strip from spec/content | A + C |
| I5: broaden scan glob, fix tautology tests | D |
| Each task own commit | A, B, C, D |
| `qa_check.py` exits 0 every task | all |
| 10 output artifacts on clean rebuild | C final + final verification |

No placeholders. All code blocks contain implementable content.
