"""Pacing copy for year-series rooms vs 1-room minis."""
from delivery_copy import mission_blurb, site_how_to_time, site_unlock_prompt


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
