#!/usr/bin/env python3
"""
Scaffold a new TPT product folder by copying the template at ~/tpt_product/
to ~/tpt_productN/ (next available N), then overwriting title-related fields
in product_spec.yaml with the new title.

The copy includes Cursor rules/skills under .cursor/ (and MEMORY.md /
PRODUCTS.md when present). Build artifacts and VCS/docs caches are excluded.

Usage:
    python scaffold_new_product.py "The Resilience Vault" [--slug resilience-vault]
                                                          [--grade "4th Grade"]
                                                          [--subject "SEL"]
"""
import argparse
import re
import shutil
import sys
from datetime import date
from pathlib import Path

import yaml

TEMPLATE_NAME = "tpt_product"
SIBLING_PATTERN = re.compile(r"^tpt_product(\d+)$")
IGNORE_PATTERNS = shutil.ignore_patterns(
    "output", "__pycache__", ".git", "docs", ".pytest_cache", ".venv"
)


def pick_next_number(home: Path) -> int:
    """Return next available N for tpt_productN, given existing siblings."""
    used = []
    for entry in home.iterdir():
        if not entry.is_dir():
            continue
        m = SIBLING_PATTERN.match(entry.name)
        if m:
            used.append(int(m.group(1)))
    if not used:
        return 2  # tpt_product (template) exists, next is 2
    return max(used) + 1


def scaffold(
    home: Path,
    title: str,
    slug: str | None = None,
    grade: str | None = None,
    subject: str | None = None,
) -> Path:
    template = home / TEMPLATE_NAME
    if not template.is_dir():
        raise FileNotFoundError(f"Template not found: {template}")

    n = pick_next_number(home)
    dst = home / f"tpt_product{n}"
    if dst.exists():
        raise FileExistsError(f"Target already exists: {dst}")

    shutil.copytree(template, dst, ignore=IGNORE_PATTERNS)

    spec_path = dst / "product_spec.yaml"
    spec = yaml.safe_load(spec_path.read_text())
    spec["title"] = title
    spec["subtitle"] = title
    spec["short_title"] = title
    if grade is not None:
        spec["grade"] = grade
    if subject is not None:
        spec["subject"] = subject
    spec.setdefault("delivery_format", "pptx")
    spec.setdefault("google_site_url", "")
    out = spec.setdefault("output_files", {})
    out.setdefault("site_dir", "escape_room_site")
    spec["pe_strip"] = ["TODO: replace with this product's PE codes (e.g. '5-PS1', '5-LS1')"]
    spec["answer_shuffle"] = {
        "enabled": True,
        "seed": int(date.today().strftime("%Y%m%d")),
    }
    spec_path.write_text(yaml.safe_dump(spec, sort_keys=False, allow_unicode=True))

    return dst


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scaffold a new TPT product folder from the template."
    )
    parser.add_argument("title", help="New product title (also used for subtitle/short_title initially)")
    parser.add_argument("--slug", default=None, help="(reserved for future use)")
    parser.add_argument("--grade", default=None, help="Override grade (e.g. \"4th Grade\")")
    parser.add_argument("--subject", default=None, help="Override subject (e.g. \"SEL\")")
    parser.add_argument("--home", default=None, help="Override home directory (for testing)")
    args = parser.parse_args()

    home = Path(args.home).expanduser() if args.home else Path.home()
    new_path = scaffold(home, args.title, slug=args.slug, grade=args.grade, subject=args.subject)

    print(f"✓ Created {new_path}")
    print()
    print("Next steps:")
    print(f"  cd {new_path}")
    print("  # Cursor rules/skills (.cursor/) were copied from the template — use them in this product")
    print("  # Edit product_spec.yaml: pe_strip (TODO placeholder added), tagline, theme_icons,")
    print("  #                         colors, standards_list, output_files")
    print("  # Edit escape_room_content.py: room names, intros, challenges, answers, digits,")
    print("  #                              codes, AND per-room blurb + domain_label (used by")
    print("  #                              build_thumbnails.py — defaults are science-specific)")
    print("  python qa_check.py   # will fail until TODO placeholders are replaced")
    print("  # delivery_format: pptx (default) → build_slides.py")
    print("  # delivery_format: google_site → build_sites.py (set google_site_url after publish)")
    print("  python3 build_slides.py   # or build_sites.py when delivery_format is google_site")
    print("  python3 build_pdfs.py")
    print("  python3 build_thumbnails.py  # also writes output/TPT_Listing_Copy.md")
    print("  python3 qa_check.py --post-build  # requires listing copy + other artifacts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
