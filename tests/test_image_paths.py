from pathlib import Path

from PIL import Image

from image_paths import (
    SCENE_SIZE,
    accepted_room,
    accepted_scene_still,
    accepted_scenes_dir,
    copy_room_still_to_challenges,
    is_valid_scene_png,
    normalize_scene_png,
    paths_for_root,
)


def test_scene_paths_live_under_accepted_scenes(tmp_path: Path):
    scenes = accepted_scenes_dir(tmp_path)
    assert scenes == paths_for_root(tmp_path)["accepted"] / "scenes"
    assert accepted_scene_still(tmp_path, "1A") == scenes / "1A.png"
    assert accepted_scene_still(tmp_path, "3D") == scenes / "3D.png"


def test_is_valid_scene_png_rejects_jpeg_bytes_named_png(tmp_path: Path):
    path = tmp_path / "fake.png"
    Image.new("RGB", SCENE_SIZE, (10, 20, 30)).save(path, format="JPEG")
    assert path.suffix == ".png"
    assert is_valid_scene_png(path) is False


def test_copy_room_still_fills_every_challenge_id(tmp_path: Path):
    src = accepted_room(tmp_path, 2)
    src.parent.mkdir(parents=True)
    Image.new("RGB", (800, 450), (12, 34, 56)).save(src, format="PNG")
    written = copy_room_still_to_challenges(tmp_path, 2)
    assert [path.name for path in written] == ["2A.png", "2B.png", "2C.png", "2D.png"]
    for path in written:
        assert is_valid_scene_png(path) is True
        assert path.read_bytes() == written[0].read_bytes()


def test_normalize_scene_png_writes_real_1280x720_rgb(tmp_path: Path):
    src = tmp_path / "grok.jpg"
    dest = tmp_path / "out.png"
    Image.new("RGB", (640, 360), (40, 50, 60)).save(src, format="JPEG")
    normalize_scene_png(src, dest)
    assert is_valid_scene_png(dest) is True
