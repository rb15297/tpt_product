"""Tests for qa_check.py's TODO-placeholder sentinel."""
import shutil
from pathlib import Path

import pytest
import yaml


def _bootstrap_isolated_product(tmp_path: Path, monkeypatch, *, pe_strip):
    """Stage a minimal valid product folder importable as `product`/`qa_check`.

    `pe_strip` may be a list of strings (the production schema) or a single
    string (auto-wrapped into a one-element list so older test call sites that
    passed a literal placeholder still work)."""
    if isinstance(pe_strip, str):
        pe_strip = [pe_strip]
    spec = {
        "title": "T", "subtitle": "S", "short_title": "Sh",
        "tagline": "line1\nline2",
        "grade": "5th Grade", "subject": "Science",
        "standards_framework": "NGSS", "standards_list": ["x"],
        "pe_strip": pe_strip,
        "theme_icons": "a • b", "emoji_prefix": "X",
        "colors": {"primary_dark": "1B3A4B", "primary": "2E86AB",
                   "primary_light": "A3D5FF", "accent": "F18F01",
                   "accent2": "C73E1D", "success": "3BB273",
                   "bg_light": "F5F5F5", "bg_white": "FFFFFF",
                   "text_dark": "1A1A2E", "text_medium": "4A4A4A",
                   "room1": "6C63FF", "room2": "2ECC71",
                   "room3": "E67E22", "room4": "2980B9"},
        "delivery_format": "pptx",
        "google_site_url": "",
        "output_dir": "output",
        "output_files": {
            "intro_deck": "Intro.pptx", "room_deck_pattern": "Room{n}.pptx",
            "teacher_guide": "T.pdf", "recording_sheet": "S.pdf",
            "printable": "P.pdf", "thumbnail_square": "Sq.png",
            "thumbnail_preview": "W.png", "thumbnail_small": "Sm.png",
        },
        "copyright_year": 2026, "copyright_text": "c",
        "seo": {"tpt_title": "T", "tpt_keywords": ["k"]},
    }
    (tmp_path / "product_spec.yaml").write_text(yaml.safe_dump(spec))

    rooms_src = '''
ROOMS = [
    {"number": n, "name": f"R{n}", "preview_name": f"P{n}",
     "icon": "X", "color": f"room{n}",
     "standard_label": "S", "domain_label": "D", "blurb": "b",
     "intro": "intro",
     "challenges": [
         {"id": f"{n}A", "standard": "s", "practice": "p", "crosscut": "c",
          "question": "q?", "choices": ["A","B","C","D"], "answer": "A",
          "answer_idx": 0, "digits": {"A":"1","B":"2","C":"3","D":"4"},
          "explanation": "e"}
     ],
     "code": "1"}
    for n in (1, 2, 3, 4)
]
TEACHER_NOTES = {"setup_time": "5m", "activity_time": "30m",
                 "grouping": "pairs", "materials_digital": [],
                 "materials_print": [],
                 "differentiation": {"struggling": [], "advanced": []}}
'''
    (tmp_path / "escape_room_content.py").write_text(rooms_src)

    repo_root = Path(__file__).resolve().parents[1]
    for f in ("product.py", "answer_shuffle.py", "qa_check.py", "qa_scan.py"):
        shutil.copy(repo_root / f, tmp_path / f)

    monkeypatch.syspath_prepend(str(tmp_path))
    import sys
    for mod in ("product", "escape_room_content", "answer_shuffle", "qa_check", "qa_scan"):
        sys.modules.pop(mod, None)


def test_qa_check_passes_with_no_todo(tmp_path, monkeypatch):
    _bootstrap_isolated_product(tmp_path, monkeypatch, pe_strip="5-PS1 | 5-LS1")
    import qa_check
    assert qa_check.find_todo_placeholders() == []


def test_qa_check_flags_todo_pe_strip(tmp_path, monkeypatch):
    """A scaffolded product's pe_strip[0] starts with 'TODO:'; qa_check must flag it."""
    _bootstrap_isolated_product(
        tmp_path, monkeypatch,
        pe_strip=["TODO: replace with this product's standards strip"],
    )
    import qa_check
    hits = qa_check.find_todo_placeholders()
    assert any("pe_strip" in h for h in hits), hits


def test_qa_check_flags_todo_in_room_blurb(tmp_path, monkeypatch):
    _bootstrap_isolated_product(tmp_path, monkeypatch, pe_strip="5-PS1")
    spec_path = tmp_path / "escape_room_content.py"
    spec_path.write_text(spec_path.read_text().replace('"blurb": "b"', '"blurb": "TODO: blurb"'))
    import sys
    for mod in ("product", "escape_room_content", "qa_check"):
        sys.modules.pop(mod, None)
    import qa_check
    hits = qa_check.find_todo_placeholders()
    assert any("blurb" in h for h in hits), hits


def test_qa_check_flags_todo_in_room_preview_name(tmp_path, monkeypatch):
    """preview_name is the explicit thumbnail-card label; scaffolded products
    must replace it (was a fragile name.split()[0] derivation before)."""
    _bootstrap_isolated_product(tmp_path, monkeypatch, pe_strip="5-PS1")
    spec_path = tmp_path / "escape_room_content.py"
    spec_path.write_text(spec_path.read_text().replace(
        '"preview_name": f"P{n}"', '"preview_name": "TODO: preview"'
    ))
    import sys
    for mod in ("product", "escape_room_content", "qa_check"):
        sys.modules.pop(mod, None)
    import qa_check
    hits = qa_check.find_todo_placeholders()
    assert any("preview_name" in h for h in hits), hits
