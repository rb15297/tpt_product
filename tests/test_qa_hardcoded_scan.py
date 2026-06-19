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
        tagline: |
          Unique tagline line one for scan tests
          second line
        grade: "5th Grade"
        subject: "Science"
        standards_framework: "NGSS"
        standards_list: ["x"]
        pe_strip: ["5-PS1", "5-LS1"]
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
    import yaml
    from qa_scan import scan_workspace
    spec_path = fake_workspace / "product_spec.yaml"
    spec = yaml.safe_load(spec_path.read_text())
    spec["tagline"] = "First line here\nsecond line"
    spec_path.write_text(yaml.safe_dump(spec))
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
