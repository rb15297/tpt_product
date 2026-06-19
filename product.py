"""
Loader: combines product_spec.yaml + escape_room_content.py into one PRODUCT object.
Build scripts: `from product import PRODUCT` and use attributes only.
"""
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from escape_room_content import ROOMS, TEACHER_NOTES

PRODUCT_ROOT = Path(__file__).resolve().parent
_SPEC_PATH = PRODUCT_ROOT / "product_spec.yaml"

_REQUIRED_TOP_LEVEL = [
    "title", "subtitle", "short_title", "tagline", "grade", "subject",
    "standards_framework", "standards_list", "pe_strip", "theme_icons", "emoji_prefix",
    "colors", "output_dir", "output_files", "copyright_year",
    "copyright_text", "seo",
]
_REQUIRED_OUTPUT_FILES = [
    "intro_deck", "room_deck_pattern", "teacher_guide",
    "recording_sheet", "printable", "thumbnail_square",
    "thumbnail_preview", "thumbnail_small",
]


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
    rooms: list = field(repr=False)
    teacher_notes: dict = field(repr=False)
    master_code: str = ""

    def output_path(self, key: str) -> Path:
        """Resolve a logical output name (e.g. 'teacher_guide') to a full Path."""
        return self.output_dir / self.output_files[key]

    def room_deck_path(self, n: int) -> Path:
        pattern = self.output_files["room_deck_pattern"]
        return self.output_dir / pattern.format(n=n)


def _validate(spec: dict) -> None:
    """Fail loudly at import time if the spec is missing required fields."""
    missing = [k for k in _REQUIRED_TOP_LEVEL if k not in spec]
    if missing:
        raise ValueError(f"product_spec.yaml missing required fields: {missing}")
    missing_files = [k for k in _REQUIRED_OUTPUT_FILES if k not in spec["output_files"]]
    if missing_files:
        raise ValueError(f"product_spec.yaml output_files missing: {missing_files}")


def _load() -> Product:
    spec: dict[str, Any] = yaml.safe_load(_SPEC_PATH.read_text())
    _validate(spec)
    master_code = "-".join(r["code"] for r in ROOMS)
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
        rooms=list(ROOMS),
        teacher_notes=dict(TEACHER_NOTES),
        master_code=master_code,
    )


PRODUCT = _load()
