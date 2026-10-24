"""Tests for qa_check.py --post-build output existence check."""
import shutil
from pathlib import Path

import pytest
import yaml


def _bootstrap(tmp_path: Path, monkeypatch):
    """Minimal valid product folder with empty output/."""
    # Use unique long strings so qa_scan does not false-positive on build_listing.py.
    spec = {
        "title": "QaListingTitleAlpha",
        "subtitle": "QaListingSubtitleBeta",
        "short_title": "QaListingShortGamma",
        "tagline": "line1\nline2",
        "grade": "5th Grade", "subject": "Science",
        "standards_framework": "NGSS", "standards_list": ["x"],
        "pe_strip": ["5-PS1"],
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
            "teacher_guide": "Teacher.pdf", "recording_sheet": "Sheet.pdf",
            "printable": "Printable.pdf", "thumbnail_square": "Sq.png",
            "thumbnail_preview": "W.png", "thumbnail_small": "Sm.png",
        },
        "copyright_year": 2026, "copyright_text": "c",
        "seo": {"tpt_title": "QaListingSeoTitleDelta", "tpt_keywords": ["k"]},
    }
    (tmp_path / "product_spec.yaml").write_text(yaml.safe_dump(spec))
    (tmp_path / "escape_room_content.py").write_text('''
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
''')
    (tmp_path / "output").mkdir()
    repo = Path(__file__).resolve().parents[1]
    for f in ("product.py", "answer_shuffle.py", "qa_check.py", "qa_scan.py", "build_listing.py", "image_paths.py"):
        shutil.copy(repo / f, tmp_path / f)
    monkeypatch.syspath_prepend(str(tmp_path))
    import sys
    for mod in ("product", "escape_room_content", "answer_shuffle", "qa_check", "qa_scan", "build_listing", "image_paths"):
        sys.modules.pop(mod, None)


def _touch_all_outputs(tmp_path: Path):
    """Create empty placeholder files for every expected output."""
    import product
    from build_listing import listing_output_path

    product.PRODUCT.output_path("intro_deck").write_text("x")
    product.PRODUCT.output_path("teacher_guide").write_text("x")
    product.PRODUCT.output_path("recording_sheet").write_text("x")
    product.PRODUCT.output_path("printable").write_text("x")
    product.PRODUCT.output_path("thumbnail_square").write_text("x")
    product.PRODUCT.output_path("thumbnail_preview").write_text("x")
    product.PRODUCT.output_path("thumbnail_small").write_text("x")
    listing_output_path(product.PRODUCT).write_text("x")
    for room in product.PRODUCT.rooms[1:]:
        product.PRODUCT.room_deck_path(room["number"]).write_text("x")


def test_find_missing_outputs_lists_absent_files(tmp_path, monkeypatch):
    _bootstrap(tmp_path, monkeypatch)
    import qa_check
    missing = qa_check.find_missing_outputs()
    # intro + teacher/recording/printable + 3 room decks + 3 pngs + listing
    assert len(missing) == 11
    assert all("output" in p for p in missing)
    assert any("TPT_Listing_Copy.md" in p for p in missing)


def test_post_build_fails_when_outputs_missing(tmp_path, monkeypatch, capsys):
    _bootstrap(tmp_path, monkeypatch)
    import qa_check
    rc = qa_check.main(["--post-build"])
    assert rc == 1
    out = capsys.readouterr().out
    assert "missing output artifacts" in out


def test_post_build_passes_when_all_outputs_present(tmp_path, monkeypatch, capsys):
    _bootstrap(tmp_path, monkeypatch)
    _touch_all_outputs(tmp_path)
    import qa_check
    rc = qa_check.main(["--post-build"])
    assert rc == 0
    out = capsys.readouterr().out
    assert "All output artifacts present" in out


def test_default_qa_check_skips_output_existence(tmp_path, monkeypatch, capsys):
    """Without --post-build, missing output files do not fail QA."""
    _bootstrap(tmp_path, monkeypatch)
    import qa_check
    rc = qa_check.main([])
    assert rc == 0
    out = capsys.readouterr().out
    assert "All output artifacts present" not in out


def test_google_site_post_build_requires_site_pages(tmp_path, monkeypatch):
    """google_site format checks HTML pack, not PPTX decks."""
    _bootstrap(tmp_path, monkeypatch)
    import sys
    spec_path = tmp_path / "product_spec.yaml"
    spec = yaml.safe_load(spec_path.read_text())
    spec["delivery_format"] = "google_site"
    spec["google_site_url"] = "https://example.com/escape"
    spec["output_files"] = {
        "site_dir": "escape_room_site",
        "teacher_guide": "T.pdf", "recording_sheet": "S.pdf",
        "printable": "P.pdf", "thumbnail_square": "Sq.png",
        "thumbnail_preview": "W.png", "thumbnail_small": "Sm.png",
    }
    spec_path.write_text(yaml.safe_dump(spec))
    for mod in ("product", "qa_check"):
        sys.modules.pop(mod, None)
    import qa_check
    missing = qa_check.find_missing_outputs()
    assert any("index.html" in p for p in missing)
    assert not any(p.endswith(".pptx") for p in missing)


def test_card_layout_does_not_require_scene_stills(tmp_path, monkeypatch):
    _bootstrap(tmp_path, monkeypatch)
    _touch_all_outputs(tmp_path)
    import qa_check
    assert qa_check.find_missing_scene_stills() == []
    assert qa_check.main(["--post-build"]) == 0


def test_overlay_post_build_fails_without_scene_stills(tmp_path, monkeypatch):
    _bootstrap(tmp_path, monkeypatch)
    spec = yaml.safe_load((tmp_path / "product_spec.yaml").read_text())
    spec["challenge_layout"] = "scene_overlay"
    (tmp_path / "product_spec.yaml").write_text(yaml.safe_dump(spec))
    import sys
    for mod in ("product", "qa_check"):
        sys.modules.pop(mod, None)
    _touch_all_outputs(tmp_path)
    import qa_check
    assert qa_check.main(["--post-build"]) == 1


def test_overlay_post_build_passes_with_valid_scene_pngs(tmp_path, monkeypatch):
    from PIL import Image
    from image_paths import SCENE_SIZE, accepted_hero_wide, accepted_scene_still
    _bootstrap(tmp_path, monkeypatch)
    spec = yaml.safe_load((tmp_path / "product_spec.yaml").read_text())
    spec["challenge_layout"] = "scene_overlay"
    (tmp_path / "product_spec.yaml").write_text(yaml.safe_dump(spec))
    import sys
    for mod in ("product", "qa_check"):
        sys.modules.pop(mod, None)
    _touch_all_outputs(tmp_path)
    import product
    for room in product.PRODUCT.rooms:
        for ch in room["challenges"]:
            path = accepted_scene_still(product.PRODUCT_ROOT, ch["id"])
            path.parent.mkdir(parents=True, exist_ok=True)
            Image.new("RGB", SCENE_SIZE, (8, 8, 8)).save(path, format="PNG")
    hero = accepted_hero_wide(product.PRODUCT_ROOT)
    hero.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", SCENE_SIZE, (9, 9, 9)).save(hero, format="PNG")
    import qa_check
    assert qa_check.main(["--post-build"]) == 0


def test_overlay_post_build_fails_without_hero_wide(tmp_path, monkeypatch):
    from PIL import Image
    from image_paths import SCENE_SIZE, accepted_scene_still
    _bootstrap(tmp_path, monkeypatch)
    spec = yaml.safe_load((tmp_path / "product_spec.yaml").read_text())
    spec["challenge_layout"] = "scene_overlay"
    (tmp_path / "product_spec.yaml").write_text(yaml.safe_dump(spec))
    import sys
    for mod in ("product", "qa_check"):
        sys.modules.pop(mod, None)
    _touch_all_outputs(tmp_path)
    import product
    for room in product.PRODUCT.rooms:
        for ch in room["challenges"]:
            path = accepted_scene_still(product.PRODUCT_ROOT, ch["id"])
            path.parent.mkdir(parents=True, exist_ok=True)
            Image.new("RGB", SCENE_SIZE, (8, 8, 8)).save(path, format="PNG")
    import qa_check
    assert qa_check.main(["--post-build"]) == 1
