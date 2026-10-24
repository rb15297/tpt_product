"""Room stills lock one tray. Each clue edits that object and cannot ask for counts."""
import pytest

from image_prompts import (
    ScenePromptError,
    build_challenge_edit_prompt,
    build_room_still_prompt,
    build_tray_edit_prompt,
    challenge_ids_for_room,
)


def test_room_still_locks_camera_and_leaves_numbers_in_the_pane():
    prompt = build_room_still_prompt("clay express platform with students loading crates")
    assert "Lock the camera" in prompt
    assert "question pane" in prompt
    assert "plain wooden tray" in prompt
    assert "clay express platform" in prompt
    assert "no text" in prompt.lower() or "Absolutely no text" in prompt


def test_tray_edit_replaces_only_the_placeholder():
    prompt = build_tray_edit_prompt(
        "closed blank notebook",
        "a small potted seedling",
        "table, students, shelves",
    )
    assert "On the wooden tray only, replace the closed blank notebook with a small potted seedling." in prompt
    assert "Leave the tray, table, students, shelves, and the quiet right wall unchanged." in prompt
    assert "Match the reference image EXACTLY" in prompt
    assert "Product theme" not in prompt


def test_room_still_rejects_counts():
    with pytest.raises(ScenePromptError, match="numerals"):
        build_room_still_prompt("nine stones and eight stones on a log")
    with pytest.raises(ScenePromptError, match="numerals"):
        build_room_still_prompt("a stack of 10 crates beside the train")


def test_challenge_edit_is_a_reference_delta_not_a_new_scene():
    prompt = build_challenge_edit_prompt("students carry crates away from the stack")
    assert "Match the reference image EXACTLY" in prompt
    assert "Prop change:" in prompt
    assert "Product theme" not in prompt
    assert "Story hook" not in prompt


def test_challenge_edit_rejects_counts():
    with pytest.raises(ScenePromptError, match="numerals"):
        build_challenge_edit_prompt("slide 7 sticks away leaving 8")


def test_challenge_ids_cover_one_room():
    assert challenge_ids_for_room(3) == ["3A", "3B", "3C", "3D"]
