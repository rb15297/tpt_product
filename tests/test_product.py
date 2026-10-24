"""Tests for the product.py facade loader."""
import copy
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
        "pe_strip": ["5-PS1", "5-LS1"],
        "theme_icons": "X • Y",
        "emoji_prefix": "🔬",
        "colors": {"primary": "111111", "room1": "222222", "room2": "333333",
                   "room3": "444444", "room4": "555555"},
        "delivery_format": "pptx",
        "google_site_url": "",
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
    {"number": 1, "name": "R1 Long", "preview_name": "R1",
     "icon": "X", "color": "room1",
     "standard_label": "S1", "domain_label": "D1",
     "blurb": "line1\\nline2", "intro": "intro1",
     "challenges": [
         {"id": "1A", "standard": "s", "practice": "p", "crosscut": "c",
          "question": "q?", "choices": ["A","B","C","D"], "answer": "A",
          "answer_idx": 0, "digits": {"A":"1","B":"2","C":"3","D":"4"},
          "explanation": "e"}
     ],
     "code": "1"},
    {"number": 2, "name": "R2 Long", "preview_name": "R2",
     "icon": "Y", "color": "room2",
     "standard_label": "S2", "domain_label": "D2",
     "blurb": "line1\\nline2", "intro": "intro2",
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


def _copy_product_loader(tmp_path: Path) -> None:
    real = Path(__file__).resolve().parents[1]
    shutil.copy(real / "product.py", tmp_path / "product.py")
    shutil.copy(real / "answer_shuffle.py", tmp_path / "answer_shuffle.py")


def _drop_product_modules() -> None:
    import sys
    for mod in ("product", "escape_room_content", "answer_shuffle"):
        sys.modules.pop(mod, None)


@pytest.fixture
def isolated_product(tmp_path, monkeypatch):
    """Set up an isolated product folder with spec + content, importable as `product`."""
    _write_spec(tmp_path)
    _write_content(tmp_path)
    _copy_product_loader(tmp_path)

    monkeypatch.syspath_prepend(str(tmp_path))
    _drop_product_modules()
    yield tmp_path
    _drop_product_modules()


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
    assert product.PRODUCT.rooms[0]["name"] == "R1 Long"
    assert product.PRODUCT.teacher_notes["setup_time"] == "5m"


def test_product_rooms_have_preview_name(isolated_product):
    """preview_name is an explicit, non-derived label used by build_thumbnails.py
    (was previously room['name'].split()[0] — product-fragile)."""
    import product
    for room in product.PRODUCT.rooms:
        assert "preview_name" in room, f"room {room['number']} missing preview_name"
        assert isinstance(room["preview_name"], str) and room["preview_name"]


def test_product_loads_pe_strip(isolated_product):
    """pe_strip is a list of PE-code strings (joined per-render by build scripts,
    so separator choice doesn't live in the spec)."""
    import product
    assert product.PRODUCT.pe_strip == ["5-PS1", "5-LS1"]


def test_product_rooms_have_thumbnail_fields(isolated_product):
    import product
    for room in product.PRODUCT.rooms:
        assert "blurb" in room, f"room {room['number']} missing blurb"
        assert "domain_label" in room, f"room {room['number']} missing domain_label"


def test_product_is_frozen(isolated_product):
    import product
    with pytest.raises(Exception):  # FrozenInstanceError or AttributeError
        product.PRODUCT.title = "mutated"


def test_loader_fails_on_missing_top_level_field(tmp_path, monkeypatch):
    spec = {"title": "x"}  # almost everything missing
    (tmp_path / "product_spec.yaml").write_text(yaml.safe_dump(spec))
    _write_content(tmp_path)
    _copy_product_loader(tmp_path)

    monkeypatch.syspath_prepend(str(tmp_path))
    _drop_product_modules()

    with pytest.raises(ValueError, match="missing required fields"):
        import product  # noqa: F401


def test_loader_fails_on_missing_output_file_key(tmp_path, monkeypatch):
    _write_spec(tmp_path, overrides={"output_files": {"intro_deck": "x.pptx"}})
    _write_content(tmp_path)
    _copy_product_loader(tmp_path)

    monkeypatch.syspath_prepend(str(tmp_path))
    _drop_product_modules()

    with pytest.raises(ValueError, match="output_files missing"):
        import product  # noqa: F401


def test_product_loads_delivery_format(isolated_product):
    import product
    assert product.PRODUCT.delivery_format == "pptx"
    assert product.PRODUCT.google_site_url == ""


def test_google_site_requires_url_and_site_dir(tmp_path, monkeypatch):
    _write_spec(
        tmp_path,
        overrides={
            "delivery_format": "google_site",
            "google_site_url": "https://example.com/escape",
            "output_files": {
                "site_dir": "escape_room_site",
                "teacher_guide": "Teacher.pdf",
                "recording_sheet": "Student.pdf",
                "printable": "Print.pdf",
                "thumbnail_square": "Sq.png",
                "thumbnail_preview": "Wide.png",
                "thumbnail_small": "Small.png",
            },
        },
    )
    _write_content(tmp_path)
    _copy_product_loader(tmp_path)
    monkeypatch.syspath_prepend(str(tmp_path))
    _drop_product_modules()
    import product
    assert product.PRODUCT.delivery_format == "google_site"
    assert product.PRODUCT.site_root().name == "escape_room_site"


def test_google_site_fails_without_url(tmp_path, monkeypatch):
    _write_spec(
        tmp_path,
        overrides={
            "delivery_format": "google_site",
            "google_site_url": "",
            "output_files": {
                "site_dir": "escape_room_site",
                "teacher_guide": "Teacher.pdf",
                "recording_sheet": "Student.pdf",
                "printable": "Print.pdf",
                "thumbnail_square": "Sq.png",
                "thumbnail_preview": "Wide.png",
                "thumbnail_small": "Small.png",
            },
        },
    )
    _write_content(tmp_path)
    _copy_product_loader(tmp_path)
    monkeypatch.syspath_prepend(str(tmp_path))
    _drop_product_modules()
    with pytest.raises(ValueError, match="google_site_url"):
        import product  # noqa: F401


def test_product_challenge_layout_defaults_to_card(isolated_product):
    import product
    assert product.PRODUCT.challenge_layout == "card"


def test_product_loads_scene_overlay_layout(tmp_path, monkeypatch):
    _write_spec(tmp_path, overrides={"challenge_layout": "scene_overlay"})
    _write_content(tmp_path)
    _copy_product_loader(tmp_path)
    monkeypatch.syspath_prepend(str(tmp_path))
    _drop_product_modules()
    import product
    assert product.PRODUCT.challenge_layout == "scene_overlay"


def test_product_rejects_unknown_challenge_layout(tmp_path, monkeypatch):
    _write_spec(tmp_path, overrides={"challenge_layout": "split"})
    _write_content(tmp_path)
    _copy_product_loader(tmp_path)
    monkeypatch.syspath_prepend(str(tmp_path))
    _drop_product_modules()
    with pytest.raises(ValueError, match="challenge_layout"):
        import product  # noqa: F401


def test_product_shuffle_disabled_keeps_authored_answers(isolated_product):
    import product
    assert [c["answer"] for r in product.PRODUCT.rooms for c in r["challenges"]] == ["A", "B"]
    assert product.PRODUCT.answer_shuffle == {}


def test_product_shuffle_enabled_is_deterministic(tmp_path, monkeypatch):
    _write_spec(tmp_path, {"answer_shuffle": {"enabled": True, "seed": 20260725}})
    _write_content(tmp_path)
    _copy_product_loader(tmp_path)
    monkeypatch.syspath_prepend(str(tmp_path))
    _drop_product_modules()
    import product as p1
    rooms_a = copy.deepcopy(p1.PRODUCT.rooms)
    _drop_product_modules()
    import product as p2
    assert [
        (c["answer"], c["digits"][c["answer"]])
        for r in rooms_a for c in r["challenges"]
    ] == [
        (c["answer"], c["digits"][c["answer"]])
        for r in p2.PRODUCT.rooms for c in r["challenges"]
    ]
    assert [r["code"] for r in p2.PRODUCT.rooms] == ["1", "6"]
    assert p2.PRODUCT.answer_shuffle["enabled"] is True
