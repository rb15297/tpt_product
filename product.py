"""
Loader: combines product_spec.yaml + escape_room_content.py into one PRODUCT object.
Build scripts: `from product import PRODUCT` and use attributes only.
"""
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from answer_shuffle import maybe_shuffle_rooms
from escape_room_content import ROOMS, TEACHER_NOTES

_DEFAULT_IMAGES = {
    "enabled": False,
    "style": "flat_educational_hybrid",
    "provider": "openai",
    "hero_prompt_extra": "",
}


def _load_images(spec: dict) -> dict:
    raw = spec.get("images") or {}
    if not isinstance(raw, dict):
        raise ValueError("product_spec.yaml images: must be a mapping")
    out = dict(_DEFAULT_IMAGES)
    out.update({k: raw[k] for k in _DEFAULT_IMAGES if k in raw})
    out["enabled"] = bool(out["enabled"])
    out["style"] = str(out["style"])
    out["provider"] = str(out["provider"])
    out["hero_prompt_extra"] = str(out.get("hero_prompt_extra") or "")
    return out


PRODUCT_ROOT = Path(__file__).resolve().parent
_SPEC_PATH = PRODUCT_ROOT / "product_spec.yaml"

_ALLOWED_DELIVERY_FORMATS = frozenset({"pptx", "google_site"})
_ALLOWED_CHALLENGE_LAYOUTS = frozenset({"card", "scene_overlay"})


def _load_answer_shuffle(spec: dict) -> dict | None:
    raw = spec.get("answer_shuffle")
    if raw is None:
        return None
    if not isinstance(raw, dict):
        raise ValueError("product_spec.yaml answer_shuffle: must be a mapping")
    enabled = bool(raw.get("enabled", False))
    if enabled and "seed" not in raw:
        raise ValueError(
            "product_spec.yaml answer_shuffle.seed is required when enabled"
        )
    return {
        "enabled": enabled,
        "seed": int(raw["seed"]) if enabled else int(raw.get("seed") or 0),
    }


def _load_challenge_layout(spec: dict) -> str:
    raw = spec.get("challenge_layout")
    if raw in (None, ""):
        return "card"
    layout = str(raw)
    if layout not in _ALLOWED_CHALLENGE_LAYOUTS:
        raise ValueError(
            f"product_spec.yaml challenge_layout must be one of "
            f"{sorted(_ALLOWED_CHALLENGE_LAYOUTS)}, got {layout!r}"
        )
    return layout

_REQUIRED_TOP_LEVEL = [
    "title", "subtitle", "short_title", "tagline", "grade", "subject",
    "standards_framework", "standards_list", "pe_strip", "theme_icons", "emoji_prefix",
    "colors", "output_dir", "output_files", "copyright_year",
    "copyright_text", "seo", "delivery_format",
]
_SHARED_OUTPUT_FILES = [
    "teacher_guide", "recording_sheet", "printable",
    "thumbnail_square", "thumbnail_preview", "thumbnail_small",
]
_PPTX_OUTPUT_FILES = ["intro_deck", "room_deck_pattern"]
_SITE_OUTPUT_FILES = ["site_dir"]


@dataclass(frozen=True)
class Product:
    title: str
    subtitle: str
    short_title: str
    tagline: str
    grade: str
    subject: str
    standards_framework: str
    standards_list: list
    pe_strip: list
    theme_icons: str
    emoji_prefix: str
    colors: dict
    output_dir: Path
    output_files: dict
    copyright_year: int
    copyright_text: str
    seo: dict
    delivery_format: str
    google_site_url: str
    rooms: list = field(repr=False)
    teacher_notes: dict = field(repr=False)
    images: dict = field(default_factory=lambda: dict(_DEFAULT_IMAGES))
    challenge_layout: str = "card"
    answer_shuffle: dict = field(default_factory=dict)
    master_code: str = ""

    def output_path(self, key: str) -> Path:
        """Resolve a logical output name (e.g. 'teacher_guide') to a full Path."""
        return self.output_dir / self.output_files[key]

    def room_deck_path(self, n: int) -> Path:
        pattern = self.output_files["room_deck_pattern"]
        return self.output_dir / pattern.format(n=n)

    def site_root(self) -> Path:
        """Root directory for the static Google Site HTML pack."""
        return self.output_dir / self.output_files["site_dir"]


def _validate(spec: dict) -> None:
    """Fail loudly at import time if the spec is missing required fields."""
    missing = [k for k in _REQUIRED_TOP_LEVEL if k not in spec]
    if missing:
        raise ValueError(f"product_spec.yaml missing required fields: {missing}")

    fmt = spec["delivery_format"]
    if fmt not in _ALLOWED_DELIVERY_FORMATS:
        raise ValueError(
            f"product_spec.yaml delivery_format must be one of "
            f"{sorted(_ALLOWED_DELIVERY_FORMATS)}, got {fmt!r}"
        )

    out = spec.get("output_files") or {}
    required_files = list(_SHARED_OUTPUT_FILES)
    if fmt == "pptx":
        required_files.extend(_PPTX_OUTPUT_FILES)
    else:
        required_files.extend(_SITE_OUTPUT_FILES)
    missing_files = [k for k in required_files if k not in out]
    if missing_files:
        raise ValueError(f"product_spec.yaml output_files missing: {missing_files}")

    if fmt == "google_site":
        url = spec.get("google_site_url", "")
        if not isinstance(url, str) or not url.strip():
            raise ValueError(
                "product_spec.yaml google_site_url is required when "
                "delivery_format is google_site"
            )


def _load() -> Product:
    spec: dict[str, Any] = yaml.safe_load(_SPEC_PATH.read_text())
    _validate(spec)
    shuffle_cfg = _load_answer_shuffle(spec) or {}
    rooms = maybe_shuffle_rooms(list(ROOMS), shuffle_cfg)
    master_code = "-".join(r["code"] for r in rooms)
    output_dir = PRODUCT_ROOT / spec["output_dir"]
    output_dir.mkdir(parents=True, exist_ok=True)
    return Product(
        title=spec["title"],
        subtitle=spec["subtitle"],
        short_title=spec["short_title"],
        tagline=spec["tagline"],
        grade=spec["grade"],
        subject=spec["subject"],
        standards_framework=spec["standards_framework"],
        standards_list=list(spec["standards_list"]),
        pe_strip=list(spec["pe_strip"]),
        theme_icons=spec["theme_icons"],
        emoji_prefix=spec["emoji_prefix"],
        colors=dict(spec["colors"]),
        output_dir=output_dir,
        output_files=dict(spec["output_files"]),
        copyright_year=int(spec["copyright_year"]),
        copyright_text=spec["copyright_text"],
        seo=dict(spec["seo"]),
        delivery_format=spec["delivery_format"],
        google_site_url=str(spec.get("google_site_url") or ""),
        rooms=rooms,
        teacher_notes=dict(TEACHER_NOTES),
        images=_load_images(spec),
        challenge_layout=_load_challenge_layout(spec),
        answer_shuffle=shuffle_cfg,
        master_code=master_code,
    )


PRODUCT = _load()
