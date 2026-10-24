"""Paths and cache keys for content-aware generated images."""
from __future__ import annotations

import hashlib
from pathlib import Path

from PIL import Image

GENERATED_ROOT_NAME = "assets/generated"
HERO_FILENAME = "hero_square.png"
HERO_WIDE_FILENAME = "hero_wide.png"
CELEBRATION_FILENAME = "celebration.png"
FINAL_FILENAME = "final.png"
META_FILENAME = "meta.json"
DEFAULT_SIZE = "1024x1024"


def cache_key(style_id: str, prompt: str, size: str) -> str:
    payload = f"{style_id}\n{size}\n{prompt}".encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def room_filename(n: int) -> str:
    return f"room{int(n)}.png"


def paths_for_root(product_root: Path) -> dict[str, Path]:
    root = Path(product_root) / "assets" / "generated"
    staging = root / "staging"
    accepted = root / "accepted"
    cache = root / "cache"
    return {
        "root": root,
        "staging": staging,
        "accepted": accepted,
        "cache": cache,
        "staging_hero": staging / HERO_FILENAME,
        "accepted_hero": accepted / HERO_FILENAME,
        "staging_celebration": staging / CELEBRATION_FILENAME,
        "accepted_celebration": accepted / CELEBRATION_FILENAME,
        "staging_final": staging / FINAL_FILENAME,
        "accepted_final": accepted / FINAL_FILENAME,
        "staging_meta": staging / META_FILENAME,
        "accepted_meta": accepted / META_FILENAME,
    }


def staging_room(product_root: Path, n: int) -> Path:
    return paths_for_root(product_root)["staging"] / room_filename(n)


def accepted_room(product_root: Path, n: int) -> Path:
    return paths_for_root(product_root)["accepted"] / room_filename(n)


def ensure_generated_dirs(product_root: Path) -> dict[str, Path]:
    paths = paths_for_root(product_root)
    for key in ("root", "staging", "accepted", "cache"):
        paths[key].mkdir(parents=True, exist_ok=True)
    return paths


def cache_png_path(product_root: Path, key: str) -> Path:
    return paths_for_root(product_root)["cache"] / f"{key}.png"


SCENE_SIZE = (1280, 720)


def accepted_scenes_dir(product_root: Path) -> Path:
    return paths_for_root(product_root)["accepted"] / "scenes"


def accepted_scene_still(product_root: Path, challenge_id: str) -> Path:
    return accepted_scenes_dir(product_root) / f"{challenge_id}.png"


def is_valid_scene_png(path: Path) -> bool:
    if not path.is_file():
        return False
    try:
        with Image.open(path) as im:
            im.load()
            return (
                im.format == "PNG"
                and im.mode == "RGB"
                and im.size == SCENE_SIZE
            )
    except Exception:
        return False


def normalize_scene_png(src: Path, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        rgb = im.convert("RGB")
        if rgb.size != SCENE_SIZE:
            rgb = rgb.resize(SCENE_SIZE, Image.Resampling.LANCZOS)
        rgb.save(dest, format="PNG")


def accepted_hero_wide(product_root: Path) -> Path:
    return paths_for_root(product_root)["accepted"] / HERO_WIDE_FILENAME


def copy_room_still_to_challenges(
    product_root: Path, n: int, letters: str = "ABCD"
) -> list[Path]:
    """Copy one accepted room still onto every challenge id in that room."""
    from image_prompts import challenge_ids_for_room

    src = accepted_room(product_root, n)
    if not src.is_file():
        raise FileNotFoundError(src)
    written: list[Path] = []
    for challenge_id in challenge_ids_for_room(n, letters):
        dest = accepted_scene_still(product_root, challenge_id)
        normalize_scene_png(src, dest)
        written.append(dest)
    return written
