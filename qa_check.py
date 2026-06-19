#!/usr/bin/env python3
"""Validate escape room content and slide count expectations."""
from escape_room_content import ROOMS, MASTER_CODE


def deck_slide_counts():
    """Slides per .pptx file from build_slides.main() sequential release."""
    # Title + instructions + [intro, N challenges, room check-in, room code]
    intro_r1 = 2 + 1 + len(ROOMS[0]["challenges"]) + 2
    out = {"Intro_And_Room1.pptx": intro_r1}
    for room in ROOMS[1:3]:
        out[f"Room{room['number']}.pptx"] = 1 + len(room["challenges"]) + 2
    r4 = ROOMS[3]
    out["Room4.pptx"] = 1 + len(r4["challenges"]) + 2 + 2
    return out


def combined_slide_count():
    """Total slides if all decks were concatenated (sanity check)."""
    return sum(deck_slide_counts().values())


def main():
    errors = []
    for room in ROOMS:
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
    joined = "-".join(r["code"] for r in ROOMS)
    if joined != MASTER_CODE:
        errors.append(f"MASTER_CODE {MASTER_CODE!r} != joined room codes {joined!r}")

    for room in ROOMS:
        for ch in room['challenges']:
            if not (0 <= ch['answer_idx'] < len(ch['choices'])):
                errors.append(f"Challenge {ch['id']}: invalid answer_idx")
            letter = ch['answer']
            idx_letter = 'ABCD'[ch['answer_idx']] if ch['answer_idx'] < 4 else '?'
            if letter != idx_letter:
                errors.append(f"Challenge {ch['id']}: answer {letter!r} vs idx letter {idx_letter!r}")

    if errors:
        print("QA CHECK FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    decks = deck_slide_counts()
    total = combined_slide_count()
    print(f"QA OK — content consistent. Deck slide counts: {decks} (total {total} if joined).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
