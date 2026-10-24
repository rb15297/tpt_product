"""Tests for build_sites unlock hashing and site pack smoke build."""
import hashlib
import shutil
from pathlib import Path

import yaml


def test_unlock_hash_known_trail():
    from build_sites import unlock_hash

    trail = "ABBD"
    expected = hashlib.sha256(trail.encode("utf-8")).hexdigest()
    assert unlock_hash(trail) == expected


def _site_product(tmp_path: Path, monkeypatch):
    spec = {
        "title": "T", "subtitle": "S", "short_title": "Sh",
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
        "delivery_format": "google_site",
        "google_site_url": "https://example.com/escape",
        "output_dir": "output",
        "output_files": {
            "site_dir": "escape_room_site",
            "teacher_guide": "T.pdf", "recording_sheet": "S.pdf",
            "printable": "P.pdf", "thumbnail_square": "Sq.png",
            "thumbnail_preview": "W.png", "thumbnail_small": "Sm.png",
        },
        "copyright_year": 2026, "copyright_text": "c",
        "seo": {"tpt_title": "T", "tpt_keywords": ["k"]},
    }
    (tmp_path / "product_spec.yaml").write_text(yaml.safe_dump(spec))
    (tmp_path / "escape_room_content.py").write_text('''
_ROOM = {
    "icon": "X", "standard_label": "S", "domain_label": "D", "blurb": "b",
    "intro": "intro",
    "challenges": [
        {"id": "1A", "standard": "s", "practice": "p", "crosscut": "c",
         "question": "q?", "choices": ["A) one","B) two","C) three","D) four"],
         "answer": "A", "answer_idx": 0,
         "digits": {"A":"1","B":"2","C":"3","D":"4"},
         "explanation": "Long explanation text for leak scan"}
    ],
}
ROOMS = [
    {**_ROOM, "number": 1, "name": "R1", "preview_name": "P1",
     "color": "room1", "code": "1"},
] + [
    {**_ROOM, "number": n, "name": f"R{n}", "preview_name": f"P{n}",
     "color": f"room{n}", "code": str(n),
     "challenges": [{**_ROOM["challenges"][0], "id": f"{n}A"}]}
    for n in (2, 3, 4)
]
TEACHER_NOTES = {"setup_time": "5m", "activity_time": "30m",
                 "grouping": "pairs", "materials_digital": [],
                 "materials_print": [],
                 "differentiation": {"struggling": [], "advanced": []}}
''')
    repo = Path(__file__).resolve().parents[1]
    for f in ("product.py", "answer_shuffle.py", "build_sites.py", "delivery_copy.py", "image_paths.py"):
        shutil.copy(repo / f, tmp_path / f)
    monkeypatch.syspath_prepend(str(tmp_path))
    _reload_site_modules()


def _reload_site_modules():
    import sys
    for mod in ("product", "escape_room_content", "answer_shuffle", "build_sites", "delivery_copy", "image_paths"):
        sys.modules.pop(mod, None)


def _set_challenge_layout(tmp_path: Path, layout: str) -> None:
    spec_path = tmp_path / "product_spec.yaml"
    spec = yaml.safe_load(spec_path.read_text())
    spec["challenge_layout"] = layout
    spec_path.write_text(yaml.safe_dump(spec))
    _reload_site_modules()


def test_build_sites_smoke(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    import build_sites
    import product

    assert build_sites.main() == 0
    root = product.PRODUCT.site_root()
    assert (root / "index.html").is_file()
    assert (root / "assets" / "styles.css").is_file()
    assert (root / "assets" / "room.js").is_file()
    assert (root / "room1" / "unlock.html").is_file()
    assert (root / "final.html").is_file()

    css = (root / "assets" / "styles.css").read_text()
    assert "prefers-reduced-motion" in css
    assert ".progress" in css
    assert "lock-panel.success" in css or ".lock-panel.success" in css

    unlock = (root / "room1" / "unlock.html").read_text()
    assert "data-unlock-hash=" in unlock
    digest = build_sites.room_unlock_hash(product.PRODUCT.rooms[0])
    assert digest in unlock
    assert '"A": "1"' not in unlock
    assert "Long explanation text for leak scan" not in unlock
    # cleartext answer trail must not appear as a secret attribute
    assert 'data-answer="' not in unlock
    challenge = (root / "room1" / "challenge-1A.html").read_text()
    assert 'class="card"' in challenge
    assert "scene-overlay" not in challenge
    assert "scene-bg" not in challenge
    assert ".scene-pane" not in css


def test_card_layout_omits_overlay_class_and_scene_assets(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    import build_sites
    import product
    assert build_sites.main() == 0
    root = product.PRODUCT.site_root()
    html = (root / "room1" / "challenge-1A.html").read_text()
    css = (root / "assets" / "styles.css").read_text()
    assert 'class="card"' in html
    assert "scene-overlay" not in html
    assert "scene-bg" not in html
    assert ".scene-pane" not in css
    assert not (root / "assets" / "scenes").exists()


def test_scene_overlay_emits_background_and_pane(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    _set_challenge_layout(tmp_path, "scene_overlay")
    from image_paths import accepted_scene_still
    dest = accepted_scene_still(tmp_path, "1A")
    dest.parent.mkdir(parents=True, exist_ok=True)
    from PIL import Image
    Image.new("RGB", (1280, 720), (20, 30, 40)).save(dest, format="PNG")
    import build_sites
    assert build_sites.main() == 0
    html = (tmp_path / "output" / "escape_room_site" / "room1" / "challenge-1A.html").read_text()
    css = (tmp_path / "output" / "escape_room_site" / "assets" / "styles.css").read_text()
    assert "scene-overlay" in html
    assert "scene-bg" in html
    assert "assets/scenes/1A.png" in html
    assert "background-image" in html
    assert "scene-pane" in html
    assert "scene-hotspot" not in html
    assert "scene-caption" not in html
    assert "<video" not in html
    assert ".scene-pane" in css
    copied = tmp_path / "output" / "escape_room_site" / "assets" / "scenes" / "1A.png"
    assert copied.is_file()
    index = (tmp_path / "output" / "escape_room_site" / "index.html").read_text()
    assert "scene-overlay" in index
    assert "assets/scenes/1A.png" in index
    intro = (tmp_path / "output" / "escape_room_site" / "room1" / "index.html").read_text()
    assert "scene-overlay" in intro
    assert "assets/scenes/1A.png" in intro
    unlock = (tmp_path / "output" / "escape_room_site" / "room1" / "unlock.html").read_text()
    assert "scene-overlay" in unlock
    assert "scene-bg" in unlock
    assert "scene-pane" in unlock


def test_scene_overlay_without_tries_omits_caption(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    _set_challenge_layout(tmp_path, "scene_overlay")
    from image_paths import accepted_scene_still
    dest = accepted_scene_still(tmp_path, "1A")
    dest.parent.mkdir(parents=True, exist_ok=True)
    from PIL import Image
    Image.new("RGB", (1280, 720), (20, 30, 40)).save(dest, format="PNG")
    import build_sites
    assert build_sites.main() == 0
    html = (tmp_path / "output" / "escape_room_site" / "room1" / "challenge-1A.html").read_text()
    js = (tmp_path / "output" / "escape_room_site" / "assets" / "room.js").read_text()
    css = (tmp_path / "output" / "escape_room_site" / "assets" / "styles.css").read_text()
    assert "scene-hotspot" not in html
    assert "scene-caption" not in html
    assert "data-tries" not in html
    assert "scene-hotspot" not in css
    assert ".scene-caption" in css
    assert "applyTry" in js
    assert "is-lit" not in js


def test_scene_overlay_with_tries_emits_caption(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    content = (tmp_path / "escape_room_content.py").read_text()
    old = '"explanation": "Long explanation text for leak scan"}'
    new = (
        '"explanation": "Long explanation text for leak scan",'
        '"tries": ['
        '{"line": "Alpha ticks.", "box": [0.04, 0.10, 0.28, 0.38]},'
        '{"line": "Bravo sloshes.", "box": [0.34, 0.10, 0.28, 0.38]},'
        '{"line": "Charlie creaks.", "box": [0.04, 0.52, 0.28, 0.38]},'
        '{"line": "Delta flickers.", "box": [0.34, 0.52, 0.28, 0.38]}'
        "]}"
    )
    (tmp_path / "escape_room_content.py").write_text(content.replace(old, new, 1))
    _set_challenge_layout(tmp_path, "scene_overlay")
    from image_paths import accepted_scene_still
    dest = accepted_scene_still(tmp_path, "1A")
    dest.parent.mkdir(parents=True, exist_ok=True)
    from PIL import Image
    Image.new("RGB", (1280, 720), (20, 30, 40)).save(dest, format="PNG")
    import build_sites
    assert build_sites.main() == 0
    html = (tmp_path / "output" / "escape_room_site" / "room1" / "challenge-1A.html").read_text()
    css = (tmp_path / "output" / "escape_room_site" / "assets" / "styles.css").read_text()
    js = (tmp_path / "output" / "escape_room_site" / "assets" / "room.js").read_text()
    assert html.count("scene-caption") == 1
    assert html.count("scene-hotspot") == 0
    assert "scene-try" not in html
    assert "data-try-line" in html
    assert "Alpha ticks." in html
    assert "left:4%" in css or "left: 4%" in css
    assert "fit-content" in css
    assert "max-width:50%" in css or "max-width: 50%" in css
    assert "max-width:62%" not in css and "max-width: 62%" not in css
    assert "applyTry" in js
    assert "is-lit" not in js
    assert "scene-hotspot" not in js


def test_room_unlock_hash_matches_answers(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    import build_sites
    import product

    room = product.PRODUCT.rooms[0]
    trail = "".join(ch["answer"] for ch in room["challenges"])
    assert build_sites.room_unlock_hash(room) == build_sites.unlock_hash(trail)


def test_overlay_landing_prefers_hero_wide(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    _set_challenge_layout(tmp_path, "scene_overlay")
    from image_paths import paths_for_root, accepted_scene_still, SCENE_SIZE
    from PIL import Image
    paths = paths_for_root(tmp_path)
    paths["accepted"].mkdir(parents=True, exist_ok=True)
    Image.new("RGB", SCENE_SIZE, (40, 20, 50)).save(
        paths["accepted"] / "hero_wide.png", format="PNG"
    )
    Image.new("RGB", (1024, 1024), (40, 20, 50)).save(paths["accepted_hero"], format="PNG")
    dest = accepted_scene_still(tmp_path, "1A")
    dest.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", SCENE_SIZE, (20, 30, 40)).save(dest, format="PNG")
    import build_sites
    assert build_sites.main() == 0
    index = (tmp_path / "output" / "escape_room_site" / "index.html").read_text()
    assert "assets/hero_wide.png" in index
    assert "assets/hero_square.png" not in index
    assert (tmp_path / "output" / "escape_room_site" / "assets" / "hero_wide.png").is_file()


def test_overlay_landing_falls_back_to_hero_square(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    _set_challenge_layout(tmp_path, "scene_overlay")
    from image_paths import paths_for_root, accepted_scene_still, SCENE_SIZE
    from PIL import Image
    paths = paths_for_root(tmp_path)
    paths["accepted"].mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (1024, 1024), (40, 20, 50)).save(paths["accepted_hero"], format="PNG")
    dest = accepted_scene_still(tmp_path, "1A")
    dest.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", SCENE_SIZE, (20, 30, 40)).save(dest, format="PNG")
    import build_sites
    assert build_sites.main() == 0
    index = (tmp_path / "output" / "escape_room_site" / "index.html").read_text()
    assert "assets/hero_square.png" in index


def test_unlock_still_only_skips_celebration_video(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    content = (tmp_path / "escape_room_content.py").read_text()
    content = content.replace(
        '"code": "1"}',
        '"code": "1", "unlock_still_only": True, "unlock_still": "unlock-cellar.png"}',
        1,
    )
    (tmp_path / "escape_room_content.py").write_text(content)
    _set_challenge_layout(tmp_path, "scene_overlay")
    from image_paths import paths_for_root
    from PIL import Image
    paths = paths_for_root(tmp_path)
    paths["accepted"].mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (1024, 1024), (30, 30, 30)).save(paths["accepted_celebration"], format="PNG")
    Image.new("RGB", (1024, 1024), (50, 40, 20)).save(
        paths["accepted"] / "unlock-cellar.png", format="PNG"
    )
    (paths["accepted"] / "celebration.mp4").write_bytes(b"not-a-real-mp4")
    (paths["accepted"] / "final.mp4").write_bytes(b"not-a-real-mp4")
    import build_sites
    assert build_sites.main() == 0
    unlock = (tmp_path / "output" / "escape_room_site" / "room1" / "unlock.html").read_text()
    assert "<video" not in unlock
    assert "unlock-cellar.png" in unlock
    unlock2 = (tmp_path / "output" / "escape_room_site" / "room2" / "unlock.html").read_text()
    assert "celebration.mp4" in unlock2
    assert " loop" not in unlock2
    final = (tmp_path / "output" / "escape_room_site" / "final.html").read_text()
    assert "final.mp4" in final
    assert " loop" not in final


def test_overlay_unlock_uses_locked_still_then_celebrate(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    content = (tmp_path / "escape_room_content.py").read_text()
    content = content.replace(
        '"code": "1"}',
        '"code": "1", "unlock_still_only": True, '
        '"unlock_still": "unlock-room1.png", '
        '"unlock_locked_still": "unlock-locked-room1.png"}',
        1,
    )
    (tmp_path / "escape_room_content.py").write_text(content)
    _set_challenge_layout(tmp_path, "scene_overlay")
    from image_paths import paths_for_root
    from PIL import Image
    paths = paths_for_root(tmp_path)
    paths["accepted"].mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (1280, 720), (20, 30, 40)).save(
        paths["accepted"] / "unlock-locked-room1.png", format="PNG"
    )
    Image.new("RGB", (1280, 720), (50, 40, 20)).save(
        paths["accepted"] / "unlock-room1.png", format="PNG"
    )
    import build_sites
    assert build_sites.main() == 0
    unlock = (tmp_path / "output" / "escape_room_site" / "room1" / "unlock.html").read_text()
    css = (tmp_path / "output" / "escape_room_site" / "assets" / "styles.css").read_text()
    js = (tmp_path / "output" / "escape_room_site" / "assets" / "room.js").read_text()
    assert "scene-overlay" in unlock
    assert "data-locked-src" in unlock
    assert "unlock-locked-room1.png" in unlock
    assert "unlock-room1.png" in unlock
    assert "data-celebrate" in unlock
    assert "<video" not in unlock
    locked_at = unlock.find("unlock-locked-room1.png")
    open_at = unlock.find("unlock-room1.png")
    assert locked_at < open_at
    assert "max-width: none" in css
    assert "backgroundImage" in js
    copied = (
        tmp_path / "output" / "escape_room_site" / "assets" / "unlock-locked-room1.png"
    )
    assert copied.is_file()
    final = (tmp_path / "output" / "escape_room_site" / "final.html").read_text()
    assert "scene-overlay" in final
    assert "data-final" in final
    assert "scene-bg" in final


def test_overlay_unlock_video_beats_celebration_mp4(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    content = (tmp_path / "escape_room_content.py").read_text()
    content = content.replace(
        '"code": "1"}',
        '"code": "1", "unlock_still_only": True, '
        '"unlock_still": "unlock-room1.png", '
        '"unlock_locked_still": "unlock-locked-room1.png", '
        '"unlock_video": "unlock-room1.mp4"}',
        1,
    )
    (tmp_path / "escape_room_content.py").write_text(content)
    _set_challenge_layout(tmp_path, "scene_overlay")
    from image_paths import paths_for_root
    from PIL import Image
    paths = paths_for_root(tmp_path)
    paths["accepted"].mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (1280, 720), (20, 30, 40)).save(
        paths["accepted"] / "unlock-locked-room1.png", format="PNG"
    )
    Image.new("RGB", (1280, 720), (50, 40, 20)).save(
        paths["accepted"] / "unlock-room1.png", format="PNG"
    )
    (paths["accepted"] / "unlock-room1.mp4").write_bytes(b"not-a-real-mp4")
    (paths["accepted"] / "celebration.mp4").write_bytes(b"not-a-real-mp4")
    import build_sites
    assert build_sites.main() == 0
    unlock = (tmp_path / "output" / "escape_room_site" / "room1" / "unlock.html").read_text()
    assert "unlock-room1.mp4" in unlock
    assert "<video" in unlock
    assert "celebration.mp4" not in unlock
    copied = tmp_path / "output" / "escape_room_site" / "assets" / "unlock-room1.mp4"
    assert copied.is_file()


def test_card_unlock_is_not_overlay(tmp_path, monkeypatch):
    _site_product(tmp_path, monkeypatch)
    import build_sites
    assert build_sites.main() == 0
    unlock = (tmp_path / "output" / "escape_room_site" / "room1" / "unlock.html").read_text()
    css = (tmp_path / "output" / "escape_room_site" / "assets" / "styles.css").read_text()
    assert "scene-overlay" not in unlock
    assert "data-locked-src" not in unlock
    assert ".scene-pane" not in css
