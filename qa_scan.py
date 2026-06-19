"""
Hardcoded-title scan: greps build_*.py files for the literal title/subtitle/
short_title text from product_spec.yaml. If any hit is found outside
product.py / escape_room_content.py / product_spec.yaml, it's a regression.
"""
from pathlib import Path
from typing import Iterable

import yaml

SCAN_GLOB = "build_*.py"
ALLOWED_FILES = {"product.py", "escape_room_content.py", "qa_check.py",
                 "qa_scan.py", "scaffold_new_product.py"}


def _needles(spec: dict) -> list[str]:
    """Strings whose verbatim appearance in build scripts indicates a hardcoded duplicate."""
    return [
        spec["title"],
        spec["subtitle"],
        spec["short_title"],
    ]


def scan_workspace(root: Path) -> list[str]:
    """Return list of violation strings. Empty list means clean."""
    spec = yaml.safe_load((root / "product_spec.yaml").read_text())
    needles = _needles(spec)
    violations = []
    for path in root.glob(SCAN_GLOB):
        if path.name in ALLOWED_FILES:
            continue
        text = path.read_text()
        for needle in needles:
            if needle in text:
                # Find line number(s)
                for lineno, line in enumerate(text.splitlines(), start=1):
                    if needle in line:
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
