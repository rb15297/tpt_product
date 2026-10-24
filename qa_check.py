#!/usr/bin/env python3
"""Validate escape room content and delivery-format output expectations."""
import argparse
from pathlib import Path

from product import PRODUCT

_TODO_SCANNED_TOP_FIELDS = (
    "title", "subtitle", "short_title", "tagline", "grade", "subject",
    "standards_framework", "theme_icons",
)
_TODO_SCANNED_TOP_LIST_FIELDS = ("pe_strip", "standards_list")
_TODO_SCANNED_ROOM_FIELDS = ("name", "preview_name", "intro", "blurb", "domain_label", "standard_label")


def _has_todo(val) -> bool:
    return isinstance(val, str) and "TODO:" in val


def check_answer_letter_balance(
    rooms, *, enabled: bool, max_per_letter: int = 2
) -> list[str]:
    """When shuffle is on, fail if any correct letter appears too often in a room."""
    if not enabled:
        return []
    from collections import Counter

    errors = []
    for room in rooms:
        counts = Counter(ch["answer"] for ch in room["challenges"])
        for letter, n in counts.items():
            if n > max_per_letter:
                errors.append(
                    f"answer_shuffle: room {room.get('number', '?')}: "
                    f"letter {letter} appears {n} times "
                    f"(max {max_per_letter})"
                )
    return errors


def find_todo_placeholders():
    """Return list of 'field: value' strings that contain a 'TODO:' sentinel.

    Scaffolded products start with TODO placeholders in fields that vary per
    product (e.g. pe_strip, per-room names). This guard prevents a scaffolded
    product from silently shipping with leftover placeholder text.
    """
    hits = []
    for field in _TODO_SCANNED_TOP_FIELDS:
        val = getattr(PRODUCT, field, "")
        if _has_todo(val):
            hits.append(f"PRODUCT.{field}: {val!r}")
    for field in _TODO_SCANNED_TOP_LIST_FIELDS:
        for i, item in enumerate(getattr(PRODUCT, field, []) or []):
            if _has_todo(item):
                hits.append(f"PRODUCT.{field}[{i}]: {item!r}")
    for room in PRODUCT.rooms:
        for field in _TODO_SCANNED_ROOM_FIELDS:
            val = room.get(field, "")
            if _has_todo(val):
                hits.append(f"room {room['number']} {field}: {val!r}")
    if PRODUCT.delivery_format == "google_site" and _has_todo(PRODUCT.google_site_url):
        hits.append(f"PRODUCT.google_site_url: {PRODUCT.google_site_url!r}")
    return hits


def deck_slide_counts():
    """Slides per .pptx file from build_slides.main() sequential release."""
    rooms = PRODUCT.rooms
    # Title + instructions + [intro, N challenges, room check-in, room code]
    intro_r1 = 2 + 1 + len(rooms[0]["challenges"]) + 2
    out = {PRODUCT.output_files["intro_deck"]: intro_r1}
    if len(rooms) == 1:
        return out
    for room in rooms[1:-1]:
        deck_name = PRODUCT.output_files["room_deck_pattern"].format(n=room["number"])
        out[deck_name] = 1 + len(room["challenges"]) + 2
    last = rooms[-1]
    deck_name = PRODUCT.output_files["room_deck_pattern"].format(n=last["number"])
    out[deck_name] = 1 + len(last["challenges"]) + 2 + 2
    return out


def combined_slide_count():
    """Total slides if all decks were concatenated (sanity check)."""
    return sum(deck_slide_counts().values())


def expected_site_paths() -> list[Path]:
    """Expected HTML paths for a google_site build."""
    root = PRODUCT.site_root()
    paths = [
        root / "index.html",
        root / "final.html",
        root / "assets" / "styles.css",
        root / "assets" / "room.js",
    ]
    for room in PRODUCT.rooms:
        room_dir = root / f"room{room['number']}"
        paths.append(room_dir / "index.html")
        paths.append(room_dir / "unlock.html")
        for ch in room["challenges"]:
            paths.append(room_dir / f"challenge-{ch['id']}.html")
    return paths


def find_missing_outputs() -> list[str]:
    """Return required delivery artifacts that are absent on disk."""
    missing = []
    shared_keys = (
        "teacher_guide", "recording_sheet", "printable",
        "thumbnail_square", "thumbnail_preview", "thumbnail_small",
    )
    for key in shared_keys:
        if key not in PRODUCT.output_files:
            continue
        path = PRODUCT.output_path(key)
        if not path.exists():
            missing.append(str(path))

    # TPT listing copy — always required; produced by build_thumbnails → build_listing
    from build_listing import listing_output_path

    listing_path = listing_output_path(PRODUCT)
    if not listing_path.exists():
        missing.append(str(listing_path))

    if PRODUCT.delivery_format == "pptx":
        if "intro_deck" in PRODUCT.output_files:
            path = PRODUCT.output_path("intro_deck")
            if not path.exists():
                missing.append(str(path))
        if "room_deck_pattern" in PRODUCT.output_files:
            for room in PRODUCT.rooms[1:]:
                path = PRODUCT.room_deck_path(room["number"])
                if not path.exists():
                    missing.append(str(path))
    else:
        for path in expected_site_paths():
            if not path.exists():
                missing.append(str(path))
    return missing


def find_missing_scene_stills() -> list[str]:
    if getattr(PRODUCT, "challenge_layout", "card") != "scene_overlay":
        return []
    from image_paths import accepted_scene_still, is_valid_scene_png
    from product import PRODUCT_ROOT
    missing = []
    for room in PRODUCT.rooms:
        for ch in room["challenges"]:
            path = accepted_scene_still(PRODUCT_ROOT, ch["id"])
            if not is_valid_scene_png(path):
                missing.append(str(path))
    return missing


def find_missing_hero_wide() -> list[str]:
    if getattr(PRODUCT, "challenge_layout", "card") != "scene_overlay":
        return []
    from image_paths import accepted_hero_wide, is_valid_scene_png
    from product import PRODUCT_ROOT
    path = accepted_hero_wide(PRODUCT_ROOT)
    if not is_valid_scene_png(path):
        return [str(path)]
    return []


def find_site_secret_leaks() -> list[str]:
    """Scan built site HTML/JS for answer keys, digit maps, or explanations."""
    if PRODUCT.delivery_format != "google_site":
        return []
    root = PRODUCT.site_root()
    if not root.is_dir():
        return []

    texts: list[tuple[str, str]] = []
    for path in root.rglob("*"):
        if path.suffix.lower() not in {".html", ".js", ".css"}:
            continue
        texts.append((str(path.relative_to(root)), path.read_text(encoding="utf-8")))

    leaks = []
    for room in PRODUCT.rooms:
        for ch in room["challenges"]:
            explanation = (ch.get("explanation") or "").strip()
            if len(explanation) >= 12:
                for rel, text in texts:
                    if explanation in text:
                        leaks.append(f"{rel}: explanation from challenge {ch['id']}")
            digits = ch.get("digits") or {}
            # Flag digit-map style payloads, not thematic room codes alone.
            for letter, digit in digits.items():
                needle = f'"{letter}": "{digit}"'
                alt = f"'{letter}': '{digit}'"
                for rel, text in texts:
                    if needle in text or alt in text:
                        leaks.append(f"{rel}: digit map entry for challenge {ch['id']}")
            trail = "".join(c["answer"] for c in room["challenges"])
            for rel, text in texts:
                if f'data-answer="{trail}"' in text or f"answerTrail: \"{trail}\"" in text:
                    leaks.append(f"{rel}: cleartext answer trail for room {room['number']}")
    # de-dupe preserve order
    seen = set()
    out = []
    for item in leaks:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out


def main(argv: list[str] | None = None):
    parser = argparse.ArgumentParser(description="Validate escape room product content.")
    parser.add_argument(
        "--post-build",
        action="store_true",
        help="After a build, also verify every required delivery artifact exists on disk.",
    )
    args = parser.parse_args(argv)

    errors = []
    rooms = PRODUCT.rooms
    for room in rooms:
        expected_parts = []
        for ch in room["challenges"]:
            digits = ch.get("digits")
            ans = ch.get("answer")
            if digits is None or ans is None:
                errors.append(f"Challenge {ch['id']}: missing digits or answer")
                continue
            if set(digits.keys()) != {"A", "B", "C", "D"}:
                errors.append(
                    f"Challenge {ch['id']}: digits must have keys A, B, C, D exactly"
                )
            else:
                invalid = []
                for letter in "ABCD":
                    v = str(digits[letter])
                    if len(v) != 1 or not v.isdigit():
                        invalid.append(letter)
                if invalid:
                    errors.append(
                        f"Challenge {ch['id']}: invalid digit entries for choices {invalid}"
                    )
                vals = [str(digits[L]) for L in "ABCD"]
                if len(set(vals)) != 4:
                    errors.append(
                        f"Challenge {ch['id']}: digits for A-D must be four distinct "
                        f"single digits; got {vals}"
                    )
            if ans in digits:
                expected_parts.append(str(digits[ans]))
            else:
                errors.append(f"Challenge {ch['id']}: answer {ans!r} missing from digits")
        expected = "".join(expected_parts)
        if expected != room["code"]:
            errors.append(
                f"Room {room['number']}: digits for keyed correct answers "
                f"{expected!r} != room code {room['code']!r}"
            )
    joined = "-".join(r["code"] for r in rooms)
    if joined != PRODUCT.master_code:
        errors.append(
            f"MASTER_CODE {PRODUCT.master_code!r} != joined room codes {joined!r}"
        )

    for room in rooms:
        for ch in room["challenges"]:
            if not (0 <= ch["answer_idx"] < len(ch["choices"])):
                errors.append(f"Challenge {ch['id']}: invalid answer_idx")
            letter = ch["answer"]
            idx_letter = "ABCD"[ch["answer_idx"]] if ch["answer_idx"] < 4 else "?"
            if letter != idx_letter:
                errors.append(
                    f"Challenge {ch['id']}: answer {letter!r} vs idx letter {idx_letter!r}"
                )

    errors.extend(
        check_answer_letter_balance(
            rooms,
            enabled=bool(getattr(PRODUCT, "answer_shuffle", {}).get("enabled")),
        )
    )

    if errors:
        print("QA CHECK FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    todo_hits = find_todo_placeholders()
    if todo_hits:
        print("QA CHECK FAILED (TODO placeholders present — scaffolded product not yet customized):")
        for h in todo_hits:
            print(f"  - {h}")
        return 1

    from qa_scan import scan_workspace
    violations = scan_workspace(Path(__file__).resolve().parent)
    if violations:
        print("QA CHECK FAILED (hardcoded-title scan):")
        for v in violations:
            print(f"  - {v}")
        return 1

    if args.post_build:
        missing = find_missing_outputs()
        if missing:
            print("QA CHECK FAILED (missing output artifacts):")
            for path in missing:
                print(f"  - {path}")
            return 1
        scene_missing = find_missing_scene_stills()
        if scene_missing:
            print("QA CHECK FAILED (missing or invalid scene stills):")
            for path in scene_missing:
                print(f"  - {path}")
            return 1
        hero_wide_missing = find_missing_hero_wide()
        if hero_wide_missing:
            print("QA CHECK FAILED (missing or invalid overlay index hero_wide):")
            for path in hero_wide_missing:
                print(f"  - {path}")
            return 1
        leaks = find_site_secret_leaks()
        if leaks:
            print("QA CHECK FAILED (site secret leak scan):")
            for leak in leaks:
                print(f"  - {leak}")
            return 1

    if PRODUCT.delivery_format == "pptx":
        decks = deck_slide_counts()
        total = combined_slide_count()
        msg = f"QA OK — content consistent. Deck slide counts: {decks} (total {total} if joined)."
    else:
        msg = "QA OK — content consistent. delivery_format=google_site."
    if args.post_build:
        msg += " All output artifacts present."
    print(msg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
