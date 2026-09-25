"""
Hardcoded-spec scan: greps *.py files for literal spec values from product_spec.yaml.
If any hit is found outside the allowlist, it's a regression.
"""
from pathlib import Path

import yaml

SCAN_GLOB = "*.py"
ALLOWED_FILES = {"product.py", "escape_room_content.py", "qa_check.py",
                 "qa_scan.py", "scaffold_new_product.py", "delivery_copy.py"}


def _line_contains_needle(line: str, needle: str, *, quoted_only: bool = False) -> bool:
    """Substring match by default; with quoted_only, require the needle to be a
    standalone string literal on the line (wrapped in matching quotes).

    Known blind spot: quoted_only=True misses needles embedded inside larger
    f-strings, e.g. f"{PRODUCT.grade} NGSS Standards" still contains the literal
    "NGSS" but never adjacent to its own quote character. We accept this trade-off
    for short generic words like "Science"/"NGSS"/"5th Grade" to avoid false
    positives on legitimate prose like "Science & Engineering Practice".
    Long unique values (title, subtitle, output filenames, tagline line 1) use
    the unquoted substring path and have no such blind spot.
    """
    if needle not in line:
        return False
    if quoted_only:
        return f'"{needle}"' in line or f"'{needle}'" in line
    return True


def _needles(spec: dict) -> list[tuple[str, bool]]:
    """Return (needle, quoted_only) pairs for scan matching."""
    needles: list[tuple[str, bool]] = [
        (spec["title"], False),
        (spec["subtitle"], False),
        (spec["short_title"], False),
        (spec["grade"], True),
        (spec["subject"], True),
        (spec["standards_framework"], True),
    ]
    tagline_first = spec["tagline"].splitlines()[0]
    if tagline_first:
        needles.append((tagline_first, False))
    for val in spec["output_files"].values():
        # Skip tiny/generic names (e.g. short folder labels) that false-positive
        # on ordinary prose like "google_site" / "site pack".
        if isinstance(val, str) and len(val) >= 8:
            needles.append((val, False))
    return needles


def scan_workspace(root: Path) -> list[str]:
    """Return list of violation strings. Empty list means clean."""
    spec = yaml.safe_load((root / "product_spec.yaml").read_text())
    needles = _needles(spec)
    violations = []
    for path in sorted(root.glob(SCAN_GLOB)):
        if path.name in ALLOWED_FILES:
            continue
        text = path.read_text()
        for needle, quoted_only in needles:
            if needle not in text:
                continue
            for lineno, line in enumerate(text.splitlines(), start=1):
                if _line_contains_needle(line, needle, quoted_only=quoted_only):
                    violations.append(f"{path.name}:{lineno}: hardcoded value {needle!r}")
    return violations


def main() -> int:
    violations = scan_workspace(Path(__file__).resolve().parent)
    if violations:
        print("HARDCODED-TITLE SCAN FAILED:")
        for v in violations:
            print(f"  - {v}")
        return 1
    print("Hardcoded-title scan OK — no literal spec values found in build scripts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
