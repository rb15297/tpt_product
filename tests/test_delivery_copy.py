"""Pacing copy for year-series rooms vs 1-room minis."""
from pathlib import Path

from delivery_copy import (
    TPT_REVIEW_ASK,
    mission_blurb,
    site_how_to_time,
    site_unlock_prompt,
)


def test_mission_blurb_four_rooms():
    text = mission_blurb(4)
    assert "all 4 rooms" in text


def test_mission_blurb_mini():
    text = mission_blurb(1)
    assert "mini-room" in text
    assert "4 rooms" not in text


def test_site_how_to_time_mini():
    assert "20-40" in site_how_to_time(1)
    assert "45-60" in site_how_to_time(4)


def test_site_unlock_prompt_last_vs_middle():
    assert "opens the finale." in site_unlock_prompt(True)
    assert "opens the next room." in site_unlock_prompt(False)


def test_tpt_review_ask_is_teacher_guide_closer():
    assert TPT_REVIEW_ASK.startswith("Enjoyed this escape room?")
    assert "Teachers Pay Teachers" in TPT_REVIEW_ASK
    assert "no-prep digital escape rooms" in TPT_REVIEW_ASK
    assert "science and math games" in TPT_REVIEW_ASK


def test_teacher_guide_builder_ends_with_review_ask():
    src = Path(__file__).resolve().parents[1] / "build_pdfs.py"
    text = src.read_text()
    assert "from delivery_copy import TPT_REVIEW_ASK" in text
    assert 'pdf.section_title("Leave a Review")' in text
    assert "pdf.body_text(TPT_REVIEW_ASK)" in text
