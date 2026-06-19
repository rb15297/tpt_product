#!/usr/bin/env python3
"""Validate escape room content and slide count expectations."""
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
    return hits


def deck_slide_counts():
    """Slides per .pptx file from build_slides.main() sequential release."""
    rooms = PRODUCT.rooms
    # Title + instructions + [intro, N challenges, room check-in, room code]
    intro_r1 = 2 + 1 + len(rooms[0]["challenges"]) + 2
    out = {PRODUCT.output_files["intro_deck"]: intro_r1}
    for room in rooms[1:3]:
        deck_name = PRODUCT.output_files["room_deck_pattern"].format(n=room["number"])
        out[deck_name] = 1 + len(room["challenges"]) + 2
    r4 = rooms[3]
    deck_name = PRODUCT.output_files["room_deck_pattern"].format(n=r4["number"])
    out[deck_name] = 1 + len(r4["challenges"]) + 2 + 2
    return out


def combined_slide_count():
    """Total slides if all decks were concatenated (sanity check)."""
    return sum(deck_slide_counts().values())


def find_missing_outputs() -> list[str]:
    """Return paths listed in spec.output_files that are absent on disk.

    Room decks (room_deck_pattern) are expanded for rooms 2..N; intro_deck
    and all other output_files keys are checked via output_path().
    """
    missing = []
    for key, _fname in PRODUCT.output_files.items():
        if key == "room_deck_pattern":
            for room in PRODUCT.rooms[1:]:
                path = PRODUCT.room_deck_path(room["number"])
                if not path.exists():
                    missing.append(str(path))
            continue
        path = PRODUCT.output_path(key)
        if not path.exists():
            missing.append(str(path))
    return missing


def main(argv: list[str] | None = None):
    parser = argparse.ArgumentParser(description="Validate escape room product content.")
    parser.add_argument(
        "--post-build",
        action="store_true",
        help="After a build, also verify every spec.output_files artifact exists on disk.",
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
        for ch in room['challenges']:
            if not (0 <= ch['answer_idx'] < len(ch['choices'])):
                errors.append(f"Challenge {ch['id']}: invalid answer_idx")
            letter = ch['answer']
            idx_letter = 'ABCD'[ch['answer_idx']] if ch['answer_idx'] < 4 else '?'
            if letter != idx_letter:
                errors.append(
                    f"Challenge {ch['id']}: answer {letter!r} vs idx letter {idx_letter!r}"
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

    decks = deck_slide_counts()
    total = combined_slide_count()
    msg = f"QA OK — content consistent. Deck slide counts: {decks} (total {total} if joined)."
    if args.post_build:
        msg += " All output artifacts present."
    print(msg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
