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
    (template / ".venv").mkdir()
    (template / ".venv" / "pyvenv.cfg").write_text("home = /usr\n")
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
    assert not (new_path / ".venv").exists()


def test_scaffold_copies_cursor_rules_and_skills(fake_home, monkeypatch):
    """New products should inherit Cursor rules/skills from the template."""
    template = fake_home / "tpt_product"
    rules_dir = template / ".cursor" / "rules"
    skills_dir = template / ".cursor" / "skills" / "example-skill"
    rules_dir.mkdir(parents=True)
    skills_dir.mkdir(parents=True)
    (rules_dir / "tpt.mdc").write_text("# TPT rules\n")
    (skills_dir / "SKILL.md").write_text("# Example skill\n")
    # Excluded dirs that may exist in a real template
    (template / ".git").mkdir()
    (template / ".git" / "config").write_text("[core]\n")
    (template / "docs").mkdir()
    (template / "docs" / "README.md").write_text("# docs\n")

    s = _import_scaffold(monkeypatch)
    new_path = s.scaffold(fake_home, "Brand New Title")

    assert (new_path / ".cursor" / "rules" / "tpt.mdc").is_file()
    assert (new_path / ".cursor" / "skills" / "example-skill" / "SKILL.md").is_file()
    assert (new_path / ".cursor" / "rules" / "tpt.mdc").read_text() == "# TPT rules\n"
    assert not (new_path / ".git").exists()
    assert not (new_path / "docs").exists()
    assert not (new_path / "output").exists()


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


def test_scaffold_enables_answer_shuffle(fake_home, monkeypatch):
    s = _import_scaffold(monkeypatch)
    new_path = s.scaffold(fake_home, "Shuffle Ready")
    spec = yaml.safe_load((new_path / "product_spec.yaml").read_text())
    assert spec["answer_shuffle"]["enabled"] is True
    assert isinstance(spec["answer_shuffle"]["seed"], int)


def test_scaffold_replaces_pe_strip_with_todo(fake_home, monkeypatch):
    """pe_strip carries science NGSS codes by default; scaffold must blank it out
    so a non-NGSS product can't silently ship with the wrong standards strip.

    The spec schema is a list of PE-code strings; scaffold replaces it with a
    single-element list whose item starts with 'TODO:'."""
    template = fake_home / "tpt_product"
    spec_text = (template / "product_spec.yaml").read_text()
    (template / "product_spec.yaml").write_text(
        spec_text + 'pe_strip:\n  - "5-PS1"\n  - "5-LS1"\n  - "5-LS2"\n'
    )
    s = _import_scaffold(monkeypatch)
    new_path = s.scaffold(fake_home, "Brand New Title")
    spec = yaml.safe_load((new_path / "product_spec.yaml").read_text())
    assert isinstance(spec["pe_strip"], list), \
        f"pe_strip should be a list, got {type(spec['pe_strip']).__name__}"
    assert spec["pe_strip"], "pe_strip should be non-empty after scaffold"
    assert spec["pe_strip"][0].startswith("TODO:"), \
        f"pe_strip[0] should be TODO-marked, got {spec['pe_strip'][0]!r}"
