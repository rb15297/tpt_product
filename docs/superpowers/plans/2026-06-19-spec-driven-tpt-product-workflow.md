# Spec-Driven TPT Product Workflow Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make every TPT product script data-driven from a single `product_spec.yaml` + `escape_room_content.py`, eliminate hardcoded duplicates, and add a `scaffold_new_product.py` for spinning off `~/tpt_productN/` folders.

**Architecture:** A `product.py` facade loads `product_spec.yaml` and `escape_room_content.py` into one frozen `PRODUCT` dataclass. Every build script imports `PRODUCT` only. A QA scan in `qa_check.py` greps build scripts for the literal title/subtitle text and fails if a hardcoded duplicate is reintroduced.

**Tech Stack:** Python 3.11+, PyYAML, python-pptx, fpdf2, Pillow, pytest. No new heavyweight dependencies.

**Spec:** `docs/superpowers/specs/2026-06-19-spec-driven-tpt-product-workflow-design.md`

**Working directory for all tasks:** `/home/ross/tpt_product/`

---

## Task 0: One-time setup (git, requirements, pytest, tests dir)

**Why first:** Subsequent tasks assume `git`, `pytest`, `requirements.txt`, and `tests/` exist. This task creates them once.

**Files:**
- Create: `requirements.txt`
- Create: `.gitignore`
- Create: `tests/__init__.py`
- Create: `tests/conftest.py`

- [ ] **Step 0.1: Initialize git repo**

```bash
cd /home/ross/tpt_product
git init
git config user.email "you@example.com"   # only if `git config user.email` is unset; check first
git config user.name  "You"                # only if `git config user.name` is unset; check first
```

Skip the `git config` lines if `git config --global user.email` already prints something.

- [ ] **Step 0.2: Create `.gitignore`**

```
output/
__pycache__/
*.pyc
.pytest_cache/
.venv/
```

- [ ] **Step 0.3: Create `requirements.txt`**

```
python-pptx>=1.0.2
fpdf2>=2.8.7
Pillow>=10.2.0
PyYAML>=6.0.1
pytest>=8.0.0
```

- [ ] **Step 0.4: Install pytest**

```bash
pip install pytest
```

Expected: pytest installs successfully. Verify with `pytest --version`.

- [ ] **Step 0.5: Create `tests/__init__.py` (empty file)**

```python
```

- [ ] **Step 0.6: Create `tests/conftest.py`**

```python
"""Make the product root importable from tests/."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
```

- [ ] **Step 0.7: Commit baseline**

```bash
git add .gitignore requirements.txt tests/__init__.py tests/conftest.py \
        build_slides.py build_pdfs.py build_thumbnails.py qa_check.py \
        escape_room_content.py docs/
git commit -m "chore: baseline existing template + add git/test scaffolding"
```

---

## Task 1: Add `product_spec.yaml`

**Files:**
- Create: `product_spec.yaml`

The values below are extracted verbatim from the current `escape_room_content.py` and build scripts so nothing changes functionally yet.

- [ ] **Step 1.1: Create `product_spec.yaml`**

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

- [ ] **Step 1.2: Verify YAML parses**

```bash
python3 -c "import yaml; print(list(yaml.safe_load(open('product_spec.yaml')).keys()))"
```

Expected: prints a list including `title`, `colors`, `output_files`, `seo`, etc. No exception.

- [ ] **Step 1.3: Commit**

```bash
git add product_spec.yaml
git commit -m "feat: add product_spec.yaml as single source of truth"
```

---

## Task 2: Add `product.py` facade loader (TDD)

**Files:**
- Create: `product.py`
- Create: `tests/test_product.py`

- [ ] **Step 2.1: Write failing tests for the loader**

Create `tests/test_product.py`:

```python
"""Tests for the product.py facade loader."""
import shutil
from pathlib import Path

import pytest
import yaml


def _write_spec(tmp_path: Path, overrides: dict | None = None) -> Path:
    """Build a minimal valid spec at tmp_path/product_spec.yaml, with overrides applied."""
    base = {
        "title": "Test Title",
        "subtitle": "Test Subtitle",
        "short_title": "Test Short",
        "tagline": "line1\nline2",
        "grade": "5th Grade",
        "subject": "Science",
        "standards_framework": "NGSS",
        "standards_list": ["A", "B"],
        "theme_icons": "X • Y",
        "emoji_prefix": "🔬",
        "colors": {"primary": "111111", "room1": "222222", "room2": "333333",
                   "room3": "444444", "room4": "555555"},
        "output_dir": "output",
        "output_files": {
            "intro_deck": "Intro.pptx",
            "room_deck_pattern": "Room{n}.pptx",
            "teacher_guide": "Teacher.pdf",
            "recording_sheet": "Student.pdf",
            "printable": "Print.pdf",
            "thumbnail_square": "Sq.png",
            "thumbnail_preview": "Wide.png",
            "thumbnail_small": "Small.png",
        },
        "copyright_year": 2026,
        "copyright_text": "© 2026",
        "seo": {"tpt_title": "T", "tpt_keywords": ["k1"]},
    }
    if overrides:
        base.update(overrides)
    spec_path = tmp_path / "product_spec.yaml"
    spec_path.write_text(yaml.safe_dump(base))
    return spec_path


def _write_content(tmp_path: Path) -> Path:
    """Write a minimal escape_room_content.py with 2 rooms."""
    src = '''
ROOMS = [
    {"number": 1, "name": "R1", "icon": "X", "color": "room1",
     "standard_label": "S1", "intro": "intro1",
     "challenges": [
         {"id": "1A", "standard": "s", "practice": "p", "crosscut": "c",
          "question": "q?", "choices": ["A","B","C","D"], "answer": "A",
          "answer_idx": 0, "digits": {"A":"1","B":"2","C":"3","D":"4"},
          "explanation": "e"}
     ],
     "code": "1"},
    {"number": 2, "name": "R2", "icon": "Y", "color": "room2",
     "standard_label": "S2", "intro": "intro2",
     "challenges": [
         {"id": "2A", "standard": "s", "practice": "p", "crosscut": "c",
          "question": "q?", "choices": ["A","B","C","D"], "answer": "B",
          "answer_idx": 1, "digits": {"A":"5","B":"6","C":"7","D":"8"},
          "explanation": "e"}
     ],
     "code": "6"},
]

TEACHER_NOTES = {"setup_time": "5m", "activity_time": "30m",
                 "grouping": "pairs", "materials_digital": [],
                 "materials_print": [],
                 "differentiation": {"struggling": [], "advanced": []}}
'''
    path = tmp_path / "escape_room_content.py"
    path.write_text(src)
    return path


@pytest.fixture
def isolated_product(tmp_path, monkeypatch):
    """Set up an isolated product folder with spec + content, importable as `product`."""
    _write_spec(tmp_path)
    _write_content(tmp_path)
    # Copy real product.py into the isolated folder
    real_product = Path(__file__).resolve().parents[1] / "product.py"
    shutil.copy(real_product, tmp_path / "product.py")

    monkeypatch.syspath_prepend(str(tmp_path))
    # Drop any cached import from prior tests
    import sys
    for mod in ("product", "escape_room_content"):
        sys.modules.pop(mod, None)
    yield tmp_path
    for mod in ("product", "escape_room_content"):
        sys.modules.pop(mod, None)


def test_product_loads_all_fields(isolated_product):
    import product
    p = product.PRODUCT
    assert p.title == "Test Title"
    assert p.subtitle == "Test Subtitle"
    assert p.short_title == "Test Short"
    assert p.grade == "5th Grade"
    assert p.subject == "Science"
    assert p.colors["primary"] == "111111"
    assert p.standards_list == ["A", "B"]
    assert p.copyright_year == 2026


def test_product_master_code_computed_from_rooms(isolated_product):
    import product
    assert product.PRODUCT.master_code == "1-6"


def test_product_output_path_resolves(isolated_product):
    import product
    p = product.PRODUCT.output_path("teacher_guide")
    assert p.name == "Teacher.pdf"
    assert p.parent.name == "output"


def test_product_room_deck_path_formats_number(isolated_product):
    import product
    p = product.PRODUCT.room_deck_path(3)
    assert p.name == "Room3.pptx"


def test_product_rooms_and_teacher_notes_exposed(isolated_product):
    import product
    assert len(product.PRODUCT.rooms) == 2
    assert product.PRODUCT.rooms[0]["name"] == "R1"
    assert product.PRODUCT.teacher_notes["setup_time"] == "5m"


def test_product_is_frozen(isolated_product):
    import product
    with pytest.raises(Exception):  # FrozenInstanceError or AttributeError
        product.PRODUCT.title = "mutated"


def test_loader_fails_on_missing_top_level_field(tmp_path, monkeypatch):
    spec = {"title": "x"}  # almost everything missing
    (tmp_path / "product_spec.yaml").write_text(yaml.safe_dump(spec))
    _write_content(tmp_path)
    real_product = Path(__file__).resolve().parents[1] / "product.py"
    shutil.copy(real_product, tmp_path / "product.py")

    monkeypatch.syspath_prepend(str(tmp_path))
    import sys
    for mod in ("product", "escape_room_content"):
        sys.modules.pop(mod, None)

    with pytest.raises(ValueError, match="missing required fields"):
        import product  # noqa: F401


def test_loader_fails_on_missing_output_file_key(tmp_path, monkeypatch):
    _write_spec(tmp_path, overrides={"output_files": {"intro_deck": "x.pptx"}})
    _write_content(tmp_path)
    real_product = Path(__file__).resolve().parents[1] / "product.py"
    shutil.copy(real_product, tmp_path / "product.py")

    monkeypatch.syspath_prepend(str(tmp_path))
    import sys
    for mod in ("product", "escape_room_content"):
        sys.modules.pop(mod, None)

    with pytest.raises(ValueError, match="output_files missing"):
        import product  # noqa: F401
```

- [ ] **Step 2.2: Run tests to verify they fail**

```bash
pytest tests/test_product.py -v
```

Expected: all 8 tests fail with `ModuleNotFoundError: No module named 'product'` (because we haven't created it yet).

- [ ] **Step 2.3: Implement `product.py`**

Create `product.py`:

```python
"""
Loader: combines product_spec.yaml + escape_room_content.py into one PRODUCT object.
Build scripts: `from product import PRODUCT` and use attributes only.
"""
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from escape_room_content import ROOMS, TEACHER_NOTES

PRODUCT_ROOT = Path(__file__).resolve().parent
_SPEC_PATH = PRODUCT_ROOT / "product_spec.yaml"

_REQUIRED_TOP_LEVEL = [
    "title", "subtitle", "short_title", "tagline", "grade", "subject",
    "standards_framework", "standards_list", "theme_icons", "emoji_prefix",
    "colors", "output_dir", "output_files", "copyright_year",
    "copyright_text", "seo",
]
_REQUIRED_OUTPUT_FILES = [
    "intro_deck", "room_deck_pattern", "teacher_guide",
    "recording_sheet", "printable", "thumbnail_square",
    "thumbnail_preview", "thumbnail_small",
]


@dataclass(frozen=True)
class Product:
    title: str
    subtitle: str
    short_title: str
    tagline: str
    grade: str
    subject: str
    standards_framework: str
    standards_list: list
    theme_icons: str
    emoji_prefix: str
    colors: dict
    output_dir: Path
    output_files: dict
    copyright_year: int
    copyright_text: str
    seo: dict
    rooms: list = field(repr=False)
    teacher_notes: dict = field(repr=False)
    master_code: str = ""

    def output_path(self, key: str) -> Path:
        """Resolve a logical output name (e.g. 'teacher_guide') to a full Path."""
        return self.output_dir / self.output_files[key]

    def room_deck_path(self, n: int) -> Path:
        pattern = self.output_files["room_deck_pattern"]
        return self.output_dir / pattern.format(n=n)


def _validate(spec: dict) -> None:
    """Fail loudly at import time if the spec is missing required fields."""
    missing = [k for k in _REQUIRED_TOP_LEVEL if k not in spec]
    if missing:
        raise ValueError(f"product_spec.yaml missing required fields: {missing}")
    missing_files = [k for k in _REQUIRED_OUTPUT_FILES if k not in spec["output_files"]]
    if missing_files:
        raise ValueError(f"product_spec.yaml output_files missing: {missing_files}")


def _load() -> Product:
    spec: dict[str, Any] = yaml.safe_load(_SPEC_PATH.read_text())
    _validate(spec)
    master_code = "-".join(r["code"] for r in ROOMS)
    output_dir = PRODUCT_ROOT / spec["output_dir"]
    output_dir.mkdir(parents=True, exist_ok=True)
    return Product(
        title=spec["title"],
        subtitle=spec["subtitle"],
        short_title=spec["short_title"],
        tagline=spec["tagline"],
        grade=spec["grade"],
        subject=spec["subject"],
        standards_framework=spec["standards_framework"],
        standards_list=list(spec["standards_list"]),
        theme_icons=spec["theme_icons"],
        emoji_prefix=spec["emoji_prefix"],
        colors=dict(spec["colors"]),
        output_dir=output_dir,
        output_files=dict(spec["output_files"]),
        copyright_year=int(spec["copyright_year"]),
        copyright_text=spec["copyright_text"],
        seo=dict(spec["seo"]),
        rooms=list(ROOMS),
        teacher_notes=dict(TEACHER_NOTES),
        master_code=master_code,
    )


PRODUCT = _load()
```

- [ ] **Step 2.4: Run tests to verify they pass**

```bash
pytest tests/test_product.py -v
```

Expected: all 8 tests PASS.

- [ ] **Step 2.5: Verify importing from real workspace still works**

```bash
python3 -c "from product import PRODUCT; print(PRODUCT.title, '|', PRODUCT.master_code)"
```

Expected: prints `Science Escape Room: 5th Grade NGSS Test Prep Review | 4729-538-6105-362`

- [ ] **Step 2.6: Commit**

```bash
git add product.py tests/test_product.py
git commit -m "feat: add product.py facade loader with validation + tests"
```

---

## Task 3: Trim `escape_room_content.py`

**Files:**
- Modify: `escape_room_content.py`

Remove constants that now live in `product_spec.yaml`. Keep only `ROOMS` and `TEACHER_NOTES`.

- [ ] **Step 3.1: Edit `escape_room_content.py` — remove lines 1–29**

Delete the docstring header through the entire `COLORS = {...}` dict (lines 1–29 of current file). The new file should start directly at the `ROOMS = [` declaration with a minimal docstring:

Replace the top of the file (lines 1–29 inclusive — the docstring, `PRODUCT_TITLE`, `PRODUCT_SUBTITLE`, `TAGLINE`, `MASTER_CODE`, and `COLORS` dict) with:

```python
"""
Escape room content: room definitions, challenges, answers, digits, codes,
plus teacher notes. Top-level product metadata (title, colors, filenames)
lives in product_spec.yaml.
"""
```

Leave `ROOMS = [` and everything below it untouched.

- [ ] **Step 3.2: Verify file still imports cleanly**

```bash
python3 -c "from escape_room_content import ROOMS, TEACHER_NOTES; print(len(ROOMS), 'rooms, master_code from product:', end=' '); from product import PRODUCT; print(PRODUCT.master_code)"
```

Expected: prints `4 rooms, master_code from product: 4729-538-6105-362`

- [ ] **Step 3.3: Run product tests again**

```bash
pytest tests/test_product.py -v
```

Expected: all 8 PASS.

- [ ] **Step 3.4: Verify the deleted symbols are really gone**

```bash
python3 -c "import escape_room_content as c; assert not hasattr(c, 'PRODUCT_TITLE'); assert not hasattr(c, 'COLORS'); assert not hasattr(c, 'MASTER_CODE'); print('OK: spec symbols removed')"
```

Expected: prints `OK: spec symbols removed`.

- [ ] **Step 3.5: Commit**

```bash
git add escape_room_content.py
git commit -m "refactor: remove spec constants from escape_room_content.py (now in product_spec.yaml)"
```

---

## Task 4: Refactor `qa_check.py` to use PRODUCT (no hardcoded-title scan yet)

**Files:**
- Modify: `qa_check.py`

The current file imports `ROOMS, MASTER_CODE` from `escape_room_content` — but we just removed `MASTER_CODE` from there. The build will be broken right now until we fix this.

- [ ] **Step 4.1: Capture a "golden" qa_check stdout for regression check**

Before changing `qa_check.py`, capture its previous output (we already have the old file in git via Task 0 commit; we can checkout-show it). Save expected output text:

```bash
# Expected output from the original qa_check.py (we know what it printed historically):
# "QA OK — content consistent. Deck slide counts: {...} (total N if joined)."
# We'll compare numerically below.
```

(No file action; this is a noting step.)

- [ ] **Step 4.2: Rewrite `qa_check.py`**

Replace the entire contents of `qa_check.py` with:

```python
#!/usr/bin/env python3
"""Validate escape room content and slide count expectations."""
from product import PRODUCT


def deck_slide_counts():
    """Slides per .pptx file from build_slides.main() sequential release."""
    rooms = PRODUCT.rooms
    # Title + instructions + [intro, N challenges, room check-in, room code]
    intro_r1 = 2 + 1 + len(rooms[0]["challenges"]) + 2
    out = {PRODUCT.output_files["intro_deck"]: intro_r1}
    for room in rooms[1:3]:
        deck_name = PRODUCT.output_files["room_deck_pattern"].format(n=room["number"])
        out[deck_name] = 1 + len(room["challenges"]) + 2
    r4 = rooms[3]
    deck_name = PRODUCT.output_files["room_deck_pattern"].format(n=r4["number"])
    out[deck_name] = 1 + len(r4["challenges"]) + 2 + 2
    return out


def combined_slide_count():
    """Total slides if all decks were concatenated (sanity check)."""
    return sum(deck_slide_counts().values())


def main():
    errors = []
    rooms = PRODUCT.rooms
    for room in rooms:
        expected_parts = []
        for ch in room["challenges"]:
            digits = ch.get("digits")
            ans = ch.get("answer")
            if digits is None or ans is None:
                errors.append(f"Challenge {ch['id']}: missing digits or answer")
                continue
            if set(digits.keys()) != {"A", "B", "C", "D"}:
                errors.append(
                    f"Challenge {ch['id']}: digits must have keys A, B, C, D exactly"
                )
            else:
                invalid = []
                for letter in "ABCD":
                    v = str(digits[letter])
                    if len(v) != 1 or not v.isdigit():
                        invalid.append(letter)
                if invalid:
                    errors.append(
                        f"Challenge {ch['id']}: invalid digit entries for choices {invalid}"
                    )
                vals = [str(digits[L]) for L in "ABCD"]
                if len(set(vals)) != 4:
                    errors.append(
                        f"Challenge {ch['id']}: digits for A-D must be four distinct "
                        f"single digits; got {vals}"
                    )
            if ans in digits:
                expected_parts.append(str(digits[ans]))
            else:
                errors.append(f"Challenge {ch['id']}: answer {ans!r} missing from digits")
        expected = "".join(expected_parts)
        if expected != room["code"]:
            errors.append(
                f"Room {room['number']}: digits for keyed correct answers "
                f"{expected!r} != room code {room['code']!r}"
            )
    joined = "-".join(r["code"] for r in rooms)
    if joined != PRODUCT.master_code:
        errors.append(
            f"MASTER_CODE {PRODUCT.master_code!r} != joined room codes {joined!r}"
        )

    for room in rooms:
        for ch in room['challenges']:
            if not (0 <= ch['answer_idx'] < len(ch['choices'])):
                errors.append(f"Challenge {ch['id']}: invalid answer_idx")
            letter = ch['answer']
            idx_letter = 'ABCD'[ch['answer_idx']] if ch['answer_idx'] < 4 else '?'
            if letter != idx_letter:
                errors.append(
                    f"Challenge {ch['id']}: answer {letter!r} vs idx letter {idx_letter!r}"
                )

    if errors:
        print("QA CHECK FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    decks = deck_slide_counts()
    total = combined_slide_count()
    print(f"QA OK — content consistent. Deck slide counts: {decks} (total {total} if joined).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

- [ ] **Step 4.3: Run `qa_check.py` and confirm clean exit**

```bash
python3 qa_check.py
```

Expected output (exact):

```
QA OK — content consistent. Deck slide counts: {'Intro_And_Room1.pptx': 9, 'Room2.pptx': 6, 'Room3.pptx': 7, 'Room4.pptx': 8} (total 30 if joined).
```

Exit code: 0.

- [ ] **Step 4.4: Commit**

```bash
git add qa_check.py
git commit -m "refactor: qa_check.py uses PRODUCT facade"
```

---

## Task 5: Refactor `build_slides.py`

**Files:**
- Modify: `build_slides.py`

Strategy: precompute artifact hashes BEFORE the refactor, refactor, regenerate, compare. The decks must be visually identical (text content must match exactly; only mutable metadata like timestamps may differ inside the .pptx zip).

- [ ] **Step 5.1: Build pre-refactor artifacts and snapshot their text content**

```bash
mkdir -p output
python3 build_slides.py
# Extract slide text from each deck for textual comparison
for f in output/Intro_And_Room1.pptx output/Room2.pptx output/Room3.pptx output/Room4.pptx; do
  python3 -c "from pptx import Presentation; p=Presentation('$f'); print('=== $f ===');\
import sys
for i,s in enumerate(p.slides):
    print(f'--- slide {i+1} ---')
    for shape in s.shapes:
        if shape.has_text_frame:
            for para in shape.text_frame.paragraphs:
                t = ''.join(r.text for r in para.runs) or para.text
                if t: print(repr(t))" > "/tmp/pre_$(basename $f).txt"
done
ls -lh /tmp/pre_*.txt
```

Expected: four `.txt` files in `/tmp` with extracted slide text. Each non-empty.

- [ ] **Step 5.2: Edit `build_slides.py` — replace `from escape_room_content` import**

In `build_slides.py`, change line 13:

```python
from escape_room_content import ROOMS, COLORS, PRODUCT_TITLE, PRODUCT_SUBTITLE, TAGLINE, MASTER_CODE
```

to:

```python
from product import PRODUCT

ROOMS = PRODUCT.rooms
COLORS = PRODUCT.colors
```

These two aliases let the rest of the file keep using `ROOMS` and `COLORS` without further edits. We will replace the four constant references (`PRODUCT_TITLE`, `PRODUCT_SUBTITLE`, `TAGLINE`, `MASTER_CODE`) in subsequent steps below.

- [ ] **Step 5.3: Replace `PRODUCT_TITLE` usage in title slide**

In `build_slides.py::build_title_slide`, find:

```python
                 "🔬 " + PRODUCT_TITLE + " 🔬",
```

Replace with:

```python
                 f"{PRODUCT.emoji_prefix} {PRODUCT.title} {PRODUCT.emoji_prefix}",
```

- [ ] **Step 5.4: Replace `PRODUCT_SUBTITLE` and `TAGLINE`**

In `build_slides.py::build_title_slide`, find:

```python
                 PRODUCT_SUBTITLE,
```

Replace with:

```python
                 PRODUCT.subtitle,
```

Then find:

```python
                 TAGLINE,
```

Replace with:

```python
                 PRODUCT.tagline,
```

- [ ] **Step 5.5: Replace hardcoded theme-icon row on title slide**

In `build_slides.py::build_title_slide`, find:

```python
    room_text = "🧪 Matter  •  🌿 Life  •  🌍 Earth  •  🚀 Space"
```

Replace with:

```python
    room_text = PRODUCT.theme_icons
```

- [ ] **Step 5.6: Replace hardcoded choice colors**

In `build_slides.py::build_challenge_slide`, find:

```python
    choice_colors = ["6C63FF", "2ECC71", "E67E22", "C73E1D"]
```

Replace with:

```python
    choice_colors = [
        PRODUCT.colors["room1"],
        PRODUCT.colors["room2"],
        PRODUCT.colors["room3"],
        PRODUCT.colors["accent2"],
    ]
```

**Important:** the original 4th color (`C73E1D`) is `accent2` (red), NOT `room4` (blue, `2980B9`). Choice colors and room colors serve different purposes — A/B/C/D being purple/green/orange/red is a deliberate "4 visually distinct answer choices" palette, independent of which room you're in. Do NOT use `PRODUCT.colors[f"room{i+1}"]` for the 4th slot, that would silently change choice D from red to blue on every challenge slide.

- [ ] **Step 5.7: Replace hardcoded room labels on final unlock slide**

In `build_slides.py::build_final_unlock_slide`, find:

```python
    room_labels = ["🧪 Room 1", "🌿 Room 2", "🌍 Room 3", "🚀 Room 4"]
    room_codes = [r["code"] for r in ROOMS]
    room_cs = ["room1", "room2", "room3", "room4"]
```

Replace with:

```python
    room_labels = [f"{r['icon']} Room {r['number']}" for r in ROOMS]
    room_codes = [r["code"] for r in ROOMS]
    room_cs = [r["color"] for r in ROOMS]
```

- [ ] **Step 5.8: Replace `MASTER_CODE` reference**

In `build_slides.py::build_final_unlock_slide`, find:

```python
                 MASTER_CODE, font_size=32, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)
```

Replace with:

```python
                 PRODUCT.master_code, font_size=32, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)
```

- [ ] **Step 5.9: Replace hardcoded escape message in final unlock**

In `build_slides.py::build_final_unlock_slide`, find:

```python
                 "🎊 CONGRATULATIONS! YOU ESCAPED THE SCIENCE LAB! 🎊\n"
                 "The rogue AI has been defeated and all experiments are saved!",
```

Replace with:

```python
                 f"🎊 CONGRATULATIONS! YOU ESCAPED {PRODUCT.short_title.upper()}! 🎊\n"
                 "The rogue AI has been defeated and all experiments are saved!",
```

(Note: the "rogue AI" line stays as a hardcoded narrative because it's a *story* string, not a spec value. If the user wants the narrative to also live in the spec, that's a future iteration — leave it for now.)

- [ ] **Step 5.10: Replace credits slide hardcoded subtitle + standards**

In `build_slides.py::build_credits_slide`, find:

```python
    add_text_box(slide, Inches(1), Inches(1.0), Inches(8), Inches(0.6),
                 "🔬 The Science Lab Lockdown 🔬",
                 font_size=28, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)

    add_text_box(slide, Inches(1), Inches(1.8), Inches(8), Inches(0.5),
                 "5th Grade NGSS Science Test Prep Escape Room",
                 font_size=18, color="primary_light", alignment=PP_ALIGN.CENTER)
```

Replace with:

```python
    add_text_box(slide, Inches(1), Inches(1.0), Inches(8), Inches(0.6),
                 f"{PRODUCT.emoji_prefix} {PRODUCT.subtitle} {PRODUCT.emoji_prefix}",
                 font_size=28, bold=True, color="bg_white", alignment=PP_ALIGN.CENTER)

    add_text_box(slide, Inches(1), Inches(1.8), Inches(8), Inches(0.5),
                 f"{PRODUCT.grade} {PRODUCT.standards_framework} {PRODUCT.subject} Test Prep Escape Room",
                 font_size=18, color="primary_light", alignment=PP_ALIGN.CENTER)
```

Then in the same function, replace the hardcoded standards list:

```python
    lines = [
        ("Standards Covered:", True, 16),
        ("5-PS1-1, 5-PS1-2, 5-PS1-3, 5-PS1-4", False, 14),
        ("5-LS1-1, 5-LS2-1", False, 14),
        ("5-ESS1-1, 5-ESS1-2, 5-ESS2-1, 5-ESS2-2, 5-ESS3-1", False, 14),
        ("5-PS2-1", False, 14),
        ("", False, 10),
        ("Thank you for your purchase!", True, 18),
        ("If you enjoyed this resource, please leave a review on TPT!", False, 14),
        ("", False, 10),
        ("© 2026 All rights reserved.", False, 12),
        ("For classroom use only. Not for redistribution.", False, 12),
    ]
```

Replace with:

```python
    lines = [("Standards Covered:", True, 16)]
    for s in PRODUCT.standards_list:
        lines.append((s, False, 14))
    lines.extend([
        ("", False, 10),
        ("Thank you for your purchase!", True, 18),
        ("If you enjoyed this resource, please leave a review on TPT!", False, 14),
        ("", False, 10),
        (PRODUCT.copyright_text, False, 12),
    ])
```

Note: the original had a stray `5-PS2-1` standard not present anywhere else (looks like a leftover from a prior product). Sourcing from `PRODUCT.standards_list` cleans this up. The copyright lines also collapse from 2 to 1 line — this is a deliberate normalization since the spec has one `copyright_text` field.

- [ ] **Step 5.11: Replace hardcoded output dir**

In `build_slides.py::main`, find:

```python
    out_dir = os.path.expanduser("~/tpt_product/output")
    os.makedirs(out_dir, exist_ok=True)
```

Replace with:

```python
    out_dir = PRODUCT.output_dir
```

(`PRODUCT.output_dir` is already a `Path` and was already created by the loader.)

Then find:

```python
    path_intro = os.path.join(out_dir, "Intro_And_Room1.pptx")
```

Replace with:

```python
    path_intro = out_dir / PRODUCT.output_files["intro_deck"]
```

And find:

```python
        out_name = f"Room{room['number']}.pptx"
        out_path = os.path.join(out_dir, out_name)
```

Replace with:

```python
        out_path = PRODUCT.room_deck_path(room["number"])
```

- [ ] **Step 5.12: Build post-refactor artifacts and diff against pre-refactor snapshots**

```bash
python3 build_slides.py
# Re-extract text from new decks
for f in output/Intro_And_Room1.pptx output/Room2.pptx output/Room3.pptx output/Room4.pptx; do
  python3 -c "from pptx import Presentation; p=Presentation('$f'); print('=== $f ===');\
import sys
for i,s in enumerate(p.slides):
    print(f'--- slide {i+1} ---')
    for shape in s.shapes:
        if shape.has_text_frame:
            for para in shape.text_frame.paragraphs:
                t = ''.join(r.text for r in para.runs) or para.text
                if t: print(repr(t))" > "/tmp/post_$(basename $f).txt"
done
for f in output/Intro_And_Room1.pptx output/Room2.pptx output/Room3.pptx output/Room4.pptx; do
  echo "==== diff for $(basename $f) ===="
  diff -u "/tmp/pre_$(basename $f).txt" "/tmp/post_$(basename $f).txt" || true
done
```

Expected diffs (and ONLY these):

- **Room4.pptx slide 7 (final unlock)**: escape message text changes from `'🎊 CONGRATULATIONS! YOU ESCAPED THE SCIENCE LAB! 🎊...'` to `'🎊 CONGRATULATIONS! YOU ESCAPED SCIENCE LAB LOCKDOWN! 🎊...'`. This is `PRODUCT.short_title.upper()` from Step 5.9.
- **Room4.pptx slide 8 (credits)**: one removed line `'5-PS2-1'` (stray standard cleaned up by sourcing from `PRODUCT.standards_list`) and the two copyright lines collapsed into one (`'© 2026 All rights reserved. For classroom use only. Not for redistribution.'`). These are intentional cleanups documented in Step 5.10.
- **All other slides**: zero diff lines.

If any *other* diff appears, stop and investigate before committing. (Visual-only changes won't show in text diffs, but spot-check the choice-color boxes on one challenge slide remain purple/green/orange/red after the refactor.)

- [ ] **Step 5.13: Run qa_check**

```bash
python3 qa_check.py
```

Expected: `QA OK — content consistent. Deck slide counts: {...} (total 30 if joined).`

- [ ] **Step 5.14: Commit**

```bash
git add build_slides.py
git commit -m "refactor: build_slides.py uses PRODUCT facade (no hardcoded titles/colors/paths)"
```

---

## Task 6: Refactor `build_pdfs.py`

**Files:**
- Modify: `build_pdfs.py`

Same playbook as Task 5: snapshot pre/post via `pdftotext`, refactor, diff.

- [ ] **Step 6.1: Confirm `pdftotext` is available**

```bash
which pdftotext || (echo "INSTALL: apt-get install -y poppler-utils" && exit 1)
```

If it isn't installed, run `sudo apt-get install -y poppler-utils`.

- [ ] **Step 6.2: Build pre-refactor PDFs and snapshot their text**

```bash
python3 build_pdfs.py
mkdir -p /tmp/pdf_pre /tmp/pdf_post
for f in output/Teacher_Guide_Answer_Key.pdf output/Student_Recording_Sheet.pdf output/Printable_Escape_Room_5th_Grade_NGSS.pdf; do
  pdftotext -layout "$f" "/tmp/pdf_pre/$(basename $f).txt"
done
ls -lh /tmp/pdf_pre/
```

- [ ] **Step 6.3: Edit imports**

In `build_pdfs.py`, change line 10:

```python
from escape_room_content import ROOMS, TEACHER_NOTES, PRODUCT_TITLE, MASTER_CODE
```

to:

```python
from product import PRODUCT

ROOMS = PRODUCT.rooms
TEACHER_NOTES = PRODUCT.teacher_notes
```

- [ ] **Step 6.4: Add hex-to-rgb-tuple helper**

In `build_pdfs.py`, immediately after the `sanitize` function (around line 44), add:

```python
def hex_to_rgb_tuple(h: str) -> tuple[int, int, int]:
    """Convert 'F18F01' style hex to (r,g,b) int tuple for FPDF set_*_color."""
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
```

- [ ] **Step 6.5: Replace hardcoded title strings in `build_teacher_guide`**

In `build_pdfs.py::build_teacher_guide`, find:

```python
def build_teacher_guide():
    pdf = EscapeRoomPDF(title="Teacher Guide — 5th Grade NGSS Science Escape Room")
```

Replace with:

```python
def build_teacher_guide():
    pdf = EscapeRoomPDF(
        title=f"Teacher Guide — {PRODUCT.grade} {PRODUCT.standards_framework} {PRODUCT.subject} Escape Room"
    )
```

Then find:

```python
    pdf.cell(0, 10, "The Science Lab Lockdown", new_x="LMARGIN", new_y="NEXT", align='C')
```

Replace with:

```python
    pdf.cell(0, 10, PRODUCT.subtitle, new_x="LMARGIN", new_y="NEXT", align='C')
```

Then find:

```python
    pdf.cell(0, 8, "5th Grade NGSS Science Test Prep Escape Room", new_x="LMARGIN", new_y="NEXT", align='C')
```

Replace with:

```python
    pdf.cell(0, 8, f"{PRODUCT.grade} {PRODUCT.standards_framework} {PRODUCT.subject} Test Prep Escape Room", new_x="LMARGIN", new_y="NEXT", align='C')
```

Then find:

```python
    pdf.cell(0, 6, "2026 All rights reserved. For classroom use only.", new_x="LMARGIN", new_y="NEXT", align='C')
```

Replace with:

```python
    pdf.cell(0, 6, PRODUCT.copyright_text, new_x="LMARGIN", new_y="NEXT", align='C')
```

- [ ] **Step 6.6: Replace hardcoded "5th grade NGSS science" prose in overview**

In `build_pdfs.py::build_teacher_guide`, find:

```python
        "This escape room reviews all 5th grade NGSS science standards through "
```

Replace with (use a single concatenated string, not f-string interpolation across multiple lines, to keep diffs minimal):

```python
        f"This escape room reviews all {PRODUCT.grade} {PRODUCT.standards_framework} {PRODUCT.subject} standards through "
```

- [ ] **Step 6.7: Replace hardcoded standards-framework label**

In `build_pdfs.py::build_teacher_guide`, find:

```python
    pdf.section_title("NGSS Standards Alignment")
```

Replace with:

```python
    pdf.section_title(f"{PRODUCT.standards_framework} Standards Alignment")
```

- [ ] **Step 6.8: Replace `MASTER_CODE` reference**

In `build_pdfs.py::build_teacher_guide`, find:

```python
    pdf.sub_title(f"Master Code: {MASTER_CODE}")
```

Replace with:

```python
    pdf.sub_title(f"Master Code: {PRODUCT.master_code}")
```

- [ ] **Step 6.9: Replace hardcoded output path in `build_teacher_guide`**

Find:

```python
    out = os.path.expanduser("~/tpt_product/output/Teacher_Guide_Answer_Key.pdf")
```

Replace with:

```python
    out = str(PRODUCT.output_path("teacher_guide"))
```

- [ ] **Step 6.10: Same treatment for `build_recording_sheet`**

In `build_pdfs.py::build_recording_sheet`, find:

```python
    pdf = EscapeRoomPDF(title="Student Recording Sheet — Science Lab Lockdown")
```

Replace with:

```python
    pdf = EscapeRoomPDF(title=f"Student Recording Sheet — {PRODUCT.subtitle}")
```

Find:

```python
    pdf.cell(0, 10, "Science Lab Lockdown", new_x="LMARGIN", new_y="NEXT", align='C')
```

Replace with:

```python
    pdf.cell(0, 10, PRODUCT.subtitle, new_x="LMARGIN", new_y="NEXT", align='C')
```

Find:

```python
    room_emojis = ["Room 1: Matter Station", "Room 2: Life Lab", "Room 3: Earth Observatory", "Room 4: Space Command"]
```

Replace with:

```python
    room_emojis = [f"Room {r['number']}: {r['name']}" for r in ROOMS]
```

Find:

```python
    out = os.path.expanduser("~/tpt_product/output/Student_Recording_Sheet.pdf")
```

Replace with:

```python
    out = str(PRODUCT.output_path("recording_sheet"))
```

- [ ] **Step 6.11: Same treatment for `build_printable_version`**

In `build_pdfs.py::build_printable_version`, find:

```python
    pdf = EscapeRoomPDF(title="Printable Escape Room — Science Lab Lockdown")
```

Replace with:

```python
    pdf = EscapeRoomPDF(title=f"Printable Escape Room — {PRODUCT.subtitle}")
```

Find:

```python
    pdf.cell(0, 15, "The Science Lab Lockdown", new_x="LMARGIN", new_y="NEXT", align='C')
```

Replace with:

```python
    pdf.cell(0, 15, PRODUCT.subtitle, new_x="LMARGIN", new_y="NEXT", align='C')
```

Find:

```python
    pdf.cell(0, 10, "5th Grade NGSS Science Escape Room", new_x="LMARGIN", new_y="NEXT", align='C')
```

Replace with:

```python
    pdf.cell(0, 10, f"{PRODUCT.grade} {PRODUCT.standards_framework} {PRODUCT.subject} Escape Room", new_x="LMARGIN", new_y="NEXT", align='C')
```

Find:

```python
    out = os.path.expanduser("~/tpt_product/output/Printable_Escape_Room_5th_Grade_NGSS.pdf")
```

Replace with:

```python
    out = str(PRODUCT.output_path("printable"))
```

- [ ] **Step 6.12: Build post-refactor PDFs and diff**

```bash
python3 build_pdfs.py
for f in output/Teacher_Guide_Answer_Key.pdf output/Student_Recording_Sheet.pdf output/Printable_Escape_Room_5th_Grade_NGSS.pdf; do
  pdftotext -layout "$f" "/tmp/pdf_post/$(basename $f).txt"
done
for f in Teacher_Guide_Answer_Key.pdf Student_Recording_Sheet.pdf Printable_Escape_Room_5th_Grade_NGSS.pdf; do
  echo "==== diff for $f ===="
  diff -u "/tmp/pdf_pre/$f.txt" "/tmp/pdf_post/$f.txt" || true
done
```

Expected diffs: zero, except possibly minor whitespace if the F-string-formatted "5th Grade NGSS Science" produces an extra space — if so, normalize the spec value once and re-run. Investigate any non-trivial content change before committing.

- [ ] **Step 6.13: Commit**

```bash
git add build_pdfs.py
git commit -m "refactor: build_pdfs.py uses PRODUCT facade"
```

---

## Task 7: Refactor `build_thumbnails.py`

**Files:**
- Modify: `build_thumbnails.py`

The thumbnail builder has its own `COLORS` dict (RGB tuples) and a hardcoded `OUTPUT_DIR`. We'll derive colors from `PRODUCT.colors` (hex strings) via the new `hex_to_rgb_tuple` helper.

- [ ] **Step 7.1: Snapshot pre-refactor thumbnails (visual copy)**

```bash
python3 build_thumbnails.py
mkdir -p /tmp/png_pre_visual
cp output/TPT_*.png /tmp/png_pre_visual/
ls -lh /tmp/png_pre_visual/
```

This preserves the originals for side-by-side visual comparison after the refactor. Pixel-identical comparison is not reliable here because PNG output may have non-deterministic metadata even when the pixel content is identical — so the test is visual.

- [ ] **Step 7.2: Read `build_thumbnails.py` to identify all hardcoded strings**

```bash
python3 - <<'EOF'
import re
with open("build_thumbnails.py") as f:
    txt = f.read()
hits = []
for needle in ["Science Lab Lockdown", "The Science Lab Lockdown",
               "5th Grade", "NGSS", "Matter", "Life", "Earth", "Space",
               "tpt_product/output", "1B3A4B"]:
    for m in re.finditer(re.escape(needle), txt):
        line = txt.count("\n", 0, m.start()) + 1
        hits.append(f"L{line}: {needle}")
print("\n".join(hits))
EOF
```

This produces an inventory of where to edit. Apply the substitutions:

- [ ] **Step 7.3: Replace top-of-file constants**

Find at the top of `build_thumbnails.py`:

```python
OUTPUT_DIR = os.path.expanduser("~/tpt_product/output")

# Color palette
COLORS = {
    "bg_dark": (27, 58, 75),       # Dark teal
    "primary": (46, 134, 171),      # Teal blue
    "primary_light": (163, 213, 255), # Light blue
    "accent": (241, 143, 1),        # Orange
    "accent2": (199, 62, 29),       # Red-orange
    "success": (59, 178, 115),      # Green
    "purple": (108, 99, 255),       # Purple
    "white": (255, 255, 255),
    "near_white": (245, 245, 245),
    "dark": (26, 26, 46),
    "room1": (108, 99, 255),        # Purple - Matter
    "room2": (46, 204, 113),        # Green - Life
    "room3": (230, 126, 34),        # Orange - Earth
    "room4": (41, 128, 185),        # Blue - Space
}
```

Replace with:

```python
from product import PRODUCT


def hex_to_rgb_tuple(h: str) -> tuple[int, int, int]:
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


OUTPUT_DIR = str(PRODUCT.output_dir)

# Derive RGB tuples from PRODUCT.colors. The spec uses semantic keys
# (primary_dark, primary, accent, etc.) — these map 1:1 to the original
# tuple constants below. The extra "near_white" key has no spec equivalent;
# we keep it as a derived neutral.
COLORS = {
    "bg_dark":       hex_to_rgb_tuple(PRODUCT.colors["primary_dark"]),
    "primary":       hex_to_rgb_tuple(PRODUCT.colors["primary"]),
    "primary_light": hex_to_rgb_tuple(PRODUCT.colors["primary_light"]),
    "accent":        hex_to_rgb_tuple(PRODUCT.colors["accent"]),
    "accent2":       hex_to_rgb_tuple(PRODUCT.colors["accent2"]),
    "success":       hex_to_rgb_tuple(PRODUCT.colors["success"]),
    "purple":        hex_to_rgb_tuple(PRODUCT.colors["room1"]),
    "white":         (255, 255, 255),
    "near_white":    (245, 245, 245),
    "dark":          hex_to_rgb_tuple(PRODUCT.colors["text_dark"]),
    "room1":         hex_to_rgb_tuple(PRODUCT.colors["room1"]),
    "room2":         hex_to_rgb_tuple(PRODUCT.colors["room2"]),
    "room3":         hex_to_rgb_tuple(PRODUCT.colors["room3"]),
    "room4":         hex_to_rgb_tuple(PRODUCT.colors["room4"]),
}
```

- [ ] **Step 7.4: Read the rest of `build_thumbnails.py` to identify hardcoded title/grade/room strings**

```bash
grep -n "Science Lab\|5th Grade\|NGSS\|Matter\|Life\|Earth\|Space\|Mystery" build_thumbnails.py
```

For each hit:

- "Science Lab Lockdown" or "The Science Lab Lockdown" → `PRODUCT.subtitle`
- "5th Grade NGSS Science" or any combination → `f"{PRODUCT.grade} {PRODUCT.standards_framework} {PRODUCT.subject}"`
- "Matter / Life / Earth / Space" room labels → derive from `[r['name'] for r in PRODUCT.rooms]` or `PRODUCT.theme_icons`
- Standalone room emojis → `[r['icon'] for r in PRODUCT.rooms]`

Apply each substitution. (The exact lines depend on this file's content — perform the grep, edit each match, then run Step 7.5.)

- [ ] **Step 7.5: Build post-refactor thumbnails and compare visually**

```bash
python3 build_thumbnails.py
ls -lh /tmp/png_pre_visual/ output/TPT_*.png
file output/TPT_*.png    # confirm valid PNG headers
```

Open one pre-refactor file (e.g. `/tmp/png_pre_visual/TPT_Cover_Square_1200x1200.png`) and the matching post-refactor file (`output/TPT_Cover_Square_1200x1200.png`) side-by-side in an image viewer. The title text must match exactly. The colors must look identical. The room labels must show the same names/icons.

If a difference appears, identify whether it comes from (a) a hex-to-rgb mismatch (check the `COLORS` mapping in Step 7.3) or (b) a leftover hardcoded string in Step 7.4. Fix and rebuild.

- [ ] **Step 7.6: Commit**

```bash
git add build_thumbnails.py
git commit -m "refactor: build_thumbnails.py uses PRODUCT facade for colors/title/grade/rooms"
```

---

## Task 8: Add hardcoded-title scan to `qa_check.py`

**Files:**
- Modify: `qa_check.py`
- Create: `tests/test_qa_hardcoded_scan.py`

- [ ] **Step 8.1: Write failing tests for the scan**

Create `tests/test_qa_hardcoded_scan.py`:

```python
"""Tests for the hardcoded-title scan in qa_check.py."""
import textwrap
from pathlib import Path

import pytest


@pytest.fixture
def fake_workspace(tmp_path, monkeypatch):
    """Make a fake product folder with spec + scripts. Returns its path."""
    (tmp_path / "product_spec.yaml").write_text(textwrap.dedent("""
        title: "Forbidden Title 12345"
        subtitle: "Forbidden Subtitle 67890"
        short_title: "Forbidden Short"
        tagline: "t"
        grade: "5th Grade"
        subject: "Science"
        standards_framework: "NGSS"
        standards_list: ["x"]
        theme_icons: "a • b"
        emoji_prefix: "X"
        colors: {primary: "111111"}
        output_dir: "output"
        output_files:
          intro_deck: "Intro.pptx"
          room_deck_pattern: "Room{n}.pptx"
          teacher_guide: "T.pdf"
          recording_sheet: "S.pdf"
          printable: "P.pdf"
          thumbnail_square: "Sq.png"
          thumbnail_preview: "W.png"
          thumbnail_small: "Sm.png"
        copyright_year: 2026
        copyright_text: "c"
        seo: {tpt_title: "T", tpt_keywords: ["k"]}
    """))
    # No build_*.py files yet — tests below add specific ones
    return tmp_path


def test_scan_passes_when_no_hardcoded_titles(fake_workspace):
    """Build scripts that don't reference the title string verbatim should pass."""
    from qa_scan import scan_workspace
    (fake_workspace / "build_slides.py").write_text(
        "from product import PRODUCT\nprint(PRODUCT.title)\n"
    )
    violations = scan_workspace(fake_workspace)
    assert violations == []


def test_scan_fails_on_hardcoded_title(fake_workspace):
    """Build script containing the literal title string should be flagged."""
    from qa_scan import scan_workspace
    (fake_workspace / "build_slides.py").write_text(
        'title_str = "Forbidden Title 12345"\n'
    )
    violations = scan_workspace(fake_workspace)
    assert len(violations) == 1
    assert "build_slides.py" in violations[0]
    assert "Forbidden Title 12345" in violations[0]


def test_scan_fails_on_hardcoded_subtitle(fake_workspace):
    from qa_scan import scan_workspace
    (fake_workspace / "build_pdfs.py").write_text(
        'x = "Forbidden Subtitle 67890"\n'
    )
    violations = scan_workspace(fake_workspace)
    assert any("Forbidden Subtitle 67890" in v for v in violations)


def test_scan_ignores_product_py_itself(fake_workspace):
    """product.py is allowed to contain spec values (it constructs them)."""
    from qa_scan import scan_workspace
    (fake_workspace / "product.py").write_text(
        'title = "Forbidden Title 12345"\n'
    )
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


def test_scan_main_returns_nonzero_on_violations(fake_workspace, monkeypatch, capsys):
    """qa_scan.main() exits 1 and prints violations."""
    (fake_workspace / "build_slides.py").write_text(
        '"Forbidden Title 12345"\n'
    )
    monkeypatch.chdir(fake_workspace)
    import sys, importlib
    sys.path.insert(0, str(fake_workspace))
    real = Path(__file__).resolve().parents[1] / "qa_scan.py"
    (fake_workspace / "qa_scan.py").write_text(real.read_text())
    sys.modules.pop("qa_scan", None)
    import qa_scan
    rc = qa_scan.main()
    assert rc == 1
    out = capsys.readouterr().out
    assert "Forbidden Title 12345" in out
```

- [ ] **Step 8.2: Run tests to verify they fail**

```bash
pytest tests/test_qa_hardcoded_scan.py -v
```

Expected: 6 failures, all `ModuleNotFoundError: No module named 'qa_scan'`.

- [ ] **Step 8.3: Create `qa_scan.py` (separate module for the scan logic, kept thin so qa_check.py can import it)**

Create `qa_scan.py`:

```python
"""
Hardcoded-title scan: greps build_*.py files for the literal title/subtitle/
short_title text from product_spec.yaml. If any hit is found outside
product.py / escape_room_content.py / product_spec.yaml, it's a regression.
"""
from pathlib import Path
from typing import Iterable

import yaml

SCAN_GLOB = "build_*.py"
ALLOWED_FILES = {"product.py", "escape_room_content.py", "qa_check.py",
                 "qa_scan.py", "scaffold_new_product.py"}


def _needles(spec: dict) -> list[str]:
    """Strings whose verbatim appearance in build scripts indicates a hardcoded duplicate."""
    return [
        spec["title"],
        spec["subtitle"],
        spec["short_title"],
    ]


def scan_workspace(root: Path) -> list[str]:
    """Return list of violation strings. Empty list means clean."""
    spec = yaml.safe_load((root / "product_spec.yaml").read_text())
    needles = _needles(spec)
    violations = []
    for path in root.glob(SCAN_GLOB):
        if path.name in ALLOWED_FILES:
            continue
        text = path.read_text()
        for needle in needles:
            if needle in text:
                # Find line number(s)
                for lineno, line in enumerate(text.splitlines(), start=1):
                    if needle in line:
                        violations.append(f"{path.name}:{lineno}: hardcoded value {needle!r}")
    return violations


def main() -> int:
    violations = scan_workspace(Path(__file__).resolve().parent)
    if violations:
        print("HARDCODED-TITLE SCAN FAILED:")
        for v in violations:
            print(f"  - {v}")
        return 1
    print("Hardcoded-title scan OK — no literal spec values found in build scripts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

- [ ] **Step 8.4: Run tests to verify they pass**

```bash
pytest tests/test_qa_hardcoded_scan.py -v
```

Expected: all 6 tests PASS.

- [ ] **Step 8.5: Run the scan against the real workspace**

```bash
python3 qa_scan.py
```

Expected: `Hardcoded-title scan OK — no literal spec values found in build scripts.` (exit code 0).

If it fails, the refactor in Tasks 5–7 missed something. Fix and re-run.

- [ ] **Step 8.6: Wire the scan into `qa_check.py`**

In `qa_check.py`, at the bottom of `main()`, add a call to the scan before the final success print:

Find:

```python
    if errors:
        print("QA CHECK FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    decks = deck_slide_counts()
    total = combined_slide_count()
    print(f"QA OK — content consistent. Deck slide counts: {decks} (total {total} if joined).")
    return 0
```

Replace with:

```python
    if errors:
        print("QA CHECK FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    from qa_scan import scan_workspace
    from pathlib import Path
    violations = scan_workspace(Path(__file__).resolve().parent)
    if violations:
        print("QA CHECK FAILED (hardcoded-title scan):")
        for v in violations:
            print(f"  - {v}")
        return 1

    decks = deck_slide_counts()
    total = combined_slide_count()
    print(f"QA OK — content consistent. Deck slide counts: {decks} (total {total} if joined).")
    return 0
```

- [ ] **Step 8.7: Run full qa_check**

```bash
python3 qa_check.py
```

Expected: `QA OK — content consistent. Deck slide counts: {...} (total 30 if joined).` and exit code 0.

- [ ] **Step 8.8: Commit**

```bash
git add qa_scan.py qa_check.py tests/test_qa_hardcoded_scan.py
git commit -m "feat: hardcoded-title scan in qa_check.py to prevent stale-string regressions"
```

---

## Task 9: Add `scaffold_new_product.py` (TDD)

**Files:**
- Create: `scaffold_new_product.py`
- Create: `tests/test_scaffold.py`

- [ ] **Step 9.1: Write failing tests**

Create `tests/test_scaffold.py`:

```python
"""Tests for scaffold_new_product.py."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import yaml


@pytest.fixture
def fake_home(tmp_path, monkeypatch):
    """Stage a fake home with an existing template at tpt_product/ and tpt_product3/."""
    home = tmp_path / "home"
    template = home / "tpt_product"
    template.mkdir(parents=True)
    # Minimal template files: product_spec.yaml + escape_room_content.py + a build script
    (template / "product_spec.yaml").write_text(
        "title: \"Original Title\"\nsubtitle: \"Original Subtitle\"\n"
        "short_title: \"Original Short\"\ngrade: \"5th Grade\"\nsubject: \"Science\"\n"
    )
    (template / "escape_room_content.py").write_text('ROOMS = []\n')
    (template / "build_slides.py").write_text('# stub\n')
    (template / "output").mkdir()
    (template / "output" / "junk.pptx").write_text("junk")
    (template / "__pycache__").mkdir()
    (template / "__pycache__" / "x.pyc").write_text("junk")
    # An older numbered sibling so next number = 4
    (home / "tpt_product3").mkdir()
    monkeypatch.setenv("HOME", str(home))
    return home


def _import_scaffold(monkeypatch):
    """Import the real scaffold module fresh."""
    real = Path(__file__).resolve().parents[1] / "scaffold_new_product.py"
    sys.path.insert(0, str(real.parent))
    sys.modules.pop("scaffold_new_product", None)
    import scaffold_new_product
    return scaffold_new_product


def test_pick_next_number_skips_existing(fake_home, monkeypatch):
    s = _import_scaffold(monkeypatch)
    assert s.pick_next_number(fake_home) == 4  # tpt_product3 exists, next is 4


def test_pick_next_number_starts_at_2_when_only_template(fake_home, monkeypatch):
    shutil.rmtree(fake_home / "tpt_product3")
    s = _import_scaffold(monkeypatch)
    assert s.pick_next_number(fake_home) == 2  # only tpt_product, next is 2


def test_scaffold_creates_new_folder_and_copies_files(fake_home, monkeypatch):
    s = _import_scaffold(monkeypatch)
    new_path = s.scaffold(fake_home, "Brand New Title", slug="new-product")
    assert new_path == fake_home / "tpt_product4"
    assert new_path.is_dir()
    assert (new_path / "product_spec.yaml").exists()
    assert (new_path / "escape_room_content.py").exists()
    assert (new_path / "build_slides.py").exists()


def test_scaffold_excludes_output_and_pycache(fake_home, monkeypatch):
    s = _import_scaffold(monkeypatch)
    new_path = s.scaffold(fake_home, "Brand New Title")
    assert not (new_path / "output").exists()
    assert not (new_path / "__pycache__").exists()


def test_scaffold_overrides_title_fields(fake_home, monkeypatch):
    s = _import_scaffold(monkeypatch)
    new_path = s.scaffold(fake_home, "Brand New Title", slug="brand-new")
    spec = yaml.safe_load((new_path / "product_spec.yaml").read_text())
    assert spec["title"] == "Brand New Title"
    assert spec["subtitle"] == "Brand New Title"
    assert spec["short_title"] == "Brand New Title"


def test_scaffold_preserves_other_spec_fields(fake_home, monkeypatch):
    s = _import_scaffold(monkeypatch)
    new_path = s.scaffold(fake_home, "Brand New Title")
    spec = yaml.safe_load((new_path / "product_spec.yaml").read_text())
    assert spec["grade"] == "5th Grade"
    assert spec["subject"] == "Science"


def test_scaffold_supports_grade_and_subject_override(fake_home, monkeypatch):
    s = _import_scaffold(monkeypatch)
    new_path = s.scaffold(fake_home, "Brand New Title", grade="4th Grade", subject="SEL")
    spec = yaml.safe_load((new_path / "product_spec.yaml").read_text())
    assert spec["grade"] == "4th Grade"
    assert spec["subject"] == "SEL"
```

- [ ] **Step 9.2: Run tests to verify they fail**

```bash
pytest tests/test_scaffold.py -v
```

Expected: 7 failures, all `ModuleNotFoundError: No module named 'scaffold_new_product'`.

- [ ] **Step 9.3: Create `scaffold_new_product.py`**

```python
#!/usr/bin/env python3
"""
Scaffold a new TPT product folder by copying the template at ~/tpt_product/
to ~/tpt_productN/ (next available N), then overwriting title-related fields
in product_spec.yaml with the new title.

Usage:
    python scaffold_new_product.py "The Resilience Vault" [--slug resilience-vault]
                                                          [--grade "4th Grade"]
                                                          [--subject "SEL"]
"""
import argparse
import re
import shutil
import sys
from pathlib import Path

import yaml

TEMPLATE_NAME = "tpt_product"
SIBLING_PATTERN = re.compile(r"^tpt_product(\d+)$")
IGNORE_PATTERNS = shutil.ignore_patterns(
    "output", "__pycache__", ".git", "docs", ".pytest_cache"
)


def pick_next_number(home: Path) -> int:
    """Return next available N for tpt_productN, given existing siblings."""
    used = []
    for entry in home.iterdir():
        if not entry.is_dir():
            continue
        m = SIBLING_PATTERN.match(entry.name)
        if m:
            used.append(int(m.group(1)))
    if not used:
        return 2  # tpt_product (template) exists, next is 2
    return max(used) + 1


def scaffold(
    home: Path,
    title: str,
    slug: str | None = None,
    grade: str | None = None,
    subject: str | None = None,
) -> Path:
    template = home / TEMPLATE_NAME
    if not template.is_dir():
        raise FileNotFoundError(f"Template not found: {template}")

    n = pick_next_number(home)
    dst = home / f"tpt_product{n}"
    if dst.exists():
        raise FileExistsError(f"Target already exists: {dst}")

    shutil.copytree(template, dst, ignore=IGNORE_PATTERNS)

    spec_path = dst / "product_spec.yaml"
    spec = yaml.safe_load(spec_path.read_text())
    spec["title"] = title
    spec["subtitle"] = title
    spec["short_title"] = title
    if grade is not None:
        spec["grade"] = grade
    if subject is not None:
        spec["subject"] = subject
    spec_path.write_text(yaml.safe_dump(spec, sort_keys=False, allow_unicode=True))

    return dst


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scaffold a new TPT product folder from the template."
    )
    parser.add_argument("title", help="New product title (also used for subtitle/short_title initially)")
    parser.add_argument("--slug", default=None, help="(reserved for future use)")
    parser.add_argument("--grade", default=None, help="Override grade (e.g. \"4th Grade\")")
    parser.add_argument("--subject", default=None, help="Override subject (e.g. \"SEL\")")
    parser.add_argument("--home", default=None, help="Override home directory (for testing)")
    args = parser.parse_args()

    home = Path(args.home).expanduser() if args.home else Path.home()
    new_path = scaffold(home, args.title, slug=args.slug, grade=args.grade, subject=args.subject)

    print(f"✓ Created {new_path}")
    print()
    print("Next steps:")
    print(f"  cd {new_path}")
    print("  # Edit product_spec.yaml: tagline, theme_icons, colors, standards_list, output_files")
    print("  # Edit escape_room_content.py: room names, intros, challenges, answers, digits, codes")
    print("  python build_slides.py")
    print("  python build_pdfs.py")
    print("  python build_thumbnails.py")
    print("  python qa_check.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

- [ ] **Step 9.4: Run tests to verify they pass**

```bash
pytest tests/test_scaffold.py -v
```

Expected: all 7 tests PASS.

- [ ] **Step 9.5: Commit**

```bash
git add scaffold_new_product.py tests/test_scaffold.py
git commit -m "feat: add scaffold_new_product.py for creating tpt_productN folders"
```

---

## Task 10: Write `README.md`

**Files:**
- Create: `README.md`

- [ ] **Step 10.1: Create `README.md`**

```markdown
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
```

- [ ] **Step 10.2: Commit**

```bash
git add README.md
git commit -m "docs: add README with usage + don't-do-this rules"
```

---

## Task 11: Full end-to-end smoke test

**Files:** none modified. Verification step only.

- [ ] **Step 11.1: Clean rebuild from scratch**

```bash
cd /home/ross/tpt_product
rm -rf output/*
python3 build_slides.py
python3 build_pdfs.py
python3 build_thumbnails.py
python3 qa_check.py
```

Expected last line: `QA OK — content consistent. Deck slide counts: {...} (total 30 if joined).` and exit code 0.

- [ ] **Step 11.2: Verify all expected outputs exist**

```bash
python3 - <<'EOF'
from product import PRODUCT
missing = []
for key, fname in PRODUCT.output_files.items():
    if key == "room_deck_pattern":
        for r in PRODUCT.rooms[1:]:
            p = PRODUCT.room_deck_path(r["number"])
            if not p.exists():
                missing.append(str(p))
        continue
    p = PRODUCT.output_path(key)
    if not p.exists():
        missing.append(str(p))
print("MISSING:", missing if missing else "(none)")
EOF
```

Expected: `MISSING: (none)`.

- [ ] **Step 11.3: Scaffold smoke test (and cleanup)**

```bash
python3 scaffold_new_product.py "Smoke Test Product" --grade "3rd Grade" --subject "Math"
# Find the created folder (highest numbered sibling)
NEWDIR=$(ls -d ~/tpt_product* | sort -V | tail -1)
echo "Created: $NEWDIR"
cd "$NEWDIR"
python3 -c "from product import PRODUCT; print(PRODUCT.title, '|', PRODUCT.grade, '|', PRODUCT.subject)"
# Expected: "Smoke Test Product | 3rd Grade | Math"

cd ~/tpt_product
rm -rf "$NEWDIR"
```

Expected: prints `Smoke Test Product | 3rd Grade | Math`, then folder removed.

- [ ] **Step 11.4: Full pytest run**

```bash
cd /home/ross/tpt_product
pytest -v
```

Expected: all tests PASS (8 from test_product, 6 from test_qa_hardcoded_scan, 7 from test_scaffold = 21 total).

- [ ] **Step 11.5: Tag the completed migration**

```bash
git tag v1.0-spec-driven
git log --oneline | head -15
```

Expected: ~11 commits visible from this implementation.

---

## Self-review notes

- **Spec coverage:**
  - Layout (Section 1) → Tasks 1, 2, 3, 9, 10 ✓
  - `product_spec.yaml` schema (Section 2) → Task 1 ✓
  - `product.py` facade (Section 3) → Task 2 ✓
  - `escape_room_content.py` trim (Section 3) → Task 3 ✓
  - Build-script refactor (Section 4) → Tasks 5, 6, 7 ✓
  - `qa_check.py` extensions (Section 4) → Tasks 4, 8 ✓
  - `scaffold_new_product.py` (Section 5) → Task 9 ✓
  - Migration plan (Section 6) → Tasks 0–11 ordered to match ✓
  - Error-handling philosophy (Section 6) → enforced via `_validate` in Task 2 ✓
- **Placeholder scan:** no "TBD", "TODO", or "fill in details" in any task. All code blocks are complete.
- **Type consistency:** `Product` dataclass field names (`title`, `subtitle`, `colors`, `output_files`, `rooms`, etc.) are used consistently across Tasks 2 and 5–8. Path helpers `output_path(key)` and `room_deck_path(n)` defined in Task 2 are referenced with the same signatures in Tasks 4–7.
