"""Light tests for TPT listing title/description generation."""
from types import SimpleNamespace

from build_listing import (
    build_listing_description,
    build_listing_markdown,
    build_listing_title,
    listing_theme,
)


def _sample_product(**overrides):
    rooms = [
        {
            "number": 1,
            "name": "Equal Groups Bay",
            "preview_name": "Equal Groups",
            "domain_label": "Equal Groups & Products",
            "blurb": "Multiplication means equal\ngroups joined together",
            "challenges": [{"id": "1A"}, {"id": "1B"}, {"id": "1C"}, {"id": "1D"}],
        },
        {
            "number": 2,
            "name": "Unknown Factor Wing",
            "preview_name": "Unknown Factor",
            "domain_label": "Equations & Properties",
            "blurb": "Find missing numbers and\nuse properties of operations",
            "challenges": [{"id": "2A"}, {"id": "2B"}, {"id": "2C"}, {"id": "2D"}],
        },
        {
            "number": 3,
            "name": "Fluency Vault",
            "preview_name": "Fluency",
            "domain_label": "Fluency within 100",
            "blurb": "Multiply and divide\nwithin 100 with accuracy",
            "challenges": [{"id": "3A"}, {"id": "3B"}, {"id": "3C"}, {"id": "3D"}],
        },
        {
            "number": 4,
            "name": "Two-Step Problem Lab",
            "preview_name": "Two-Step",
            "domain_label": "Two-Step Problems & Patterns",
            "blurb": "Solve two-step problems and\nspot arithmetic patterns",
            "challenges": [{"id": "4A"}, {"id": "4B"}, {"id": "4C"}, {"id": "4D"}],
        },
    ]
    base = dict(
        title="Multiplication Mission Lockdown",
        subtitle="3rd Grade Multiplication & Division Escape Room",
        short_title="Multiplication Mission Lockdown",
        tagline="Mission Control locked the ops wing!\nCrack codes to escape!\n",
        grade="3rd Grade",
        subject="Math",
        standards_framework="CCSS-M",
        standards_list=["3.OA.A.1", "3.OA.A.2", "3.OA.C.7"],
        pe_strip=["3.OA"],
        seo={},
        rooms=rooms,
        output_dir="/tmp",
        output_files={},
    )
    base.update(overrides)
    return SimpleNamespace(**base)


def test_listing_title_no_prep_format():
    title = build_listing_title(_sample_product())
    assert title.startswith("No-Prep Digital Escape Room Site – ")
    assert "3rd Grade Math:" in title
    assert "Multiplication & Division Mission Control" in title


def test_listing_theme_prefers_seo_override():
    p = _sample_product(seo={"tpt_listing_theme": "Night Museum"})
    assert listing_theme(p) == "Night Museum"
    assert build_listing_title(p).endswith(": Night Museum")


def test_listing_description_skeleton():
    desc = build_listing_description(_sample_product())
    assert "Four Themed Rooms:" in desc
    assert "CCSS-aligned" in desc
    assert "Equal Groups Bay — Multiplication means equal groups joined together" in desc
    assert "Math type: Operations & Algebraic Thinking (multiplication and division)" in desc
    assert "Standards: 3.OA.A.1 · 3.OA.A.2 · 3.OA.C.7" in desc
    assert "GitHub Pages" not in desc
    assert "16 CCSS-aligned challenges" in desc


def test_science_uses_ngss_alignment():
    p = _sample_product(
        subject="Science",
        standards_framework="NGSS",
        standards_list=["5-PS1-1"],
        pe_strip=["5-PS1"],
        subtitle="The Science Lab Lockdown",
        tagline="A rogue AI has locked down the lab!",
        seo={},
    )
    desc = build_listing_description(p)
    assert "NGSS-aligned" in desc
    assert "Science type:" in desc


def test_listing_description_one_room_mini():
    room = {
        "number": 1,
        "name": "Potion Lab",
        "preview_name": "Potion Lab",
        "domain_label": "Particles Too Small to See",
        "blurb": "Sort particles and objects",
        "challenges": [{"id": "1A"}, {"id": "1B"}, {"id": "1C"}, {"id": "1D"}],
    }
    p = _sample_product(
        rooms=[room],
        subject="Science",
        standards_framework="NGSS",
        standards_list=["5-PS1-1"],
        pe_strip=["5-PS1"],
        subtitle="Halloween Mini Escape",
        tagline="Shrink into the haunted lab!",
        seo={},
    )
    desc = build_listing_description(p)
    assert "one themed mini-room" in desc
    assert "Mini-Room Station:" in desc
    assert "4 NGSS-aligned challenges" in desc
    assert "20–40 minute" in desc
    assert "Print + Google Site twin" in desc
    assert "Four Themed Rooms:" not in desc


def test_listing_markdown_contains_title_and_description_sections():
    md = build_listing_markdown(_sample_product())
    assert "## Title" in md
    assert "## Description" in md
    assert "No-Prep Digital Escape Room Site" in md
    assert "Four Themed Rooms:" in md
