"""Unit tests for answer_shuffle.py."""
import copy
import random

from answer_shuffle import (
    answer_letter_counts,
    apply_answer_shuffle,
    choice_body,
    find_balanced_seed,
    is_balanced,
    maybe_shuffle_rooms,
    shuffle_challenge_choices,
)


def _challenge(cid: str, answer: str, digit_for_answer: str = "7") -> dict:
    letters = "ABCD"
    idx = letters.index(answer)
    bodies = ["alpha", "bravo", "charlie", "delta"]
    digits = {L: str((i + 1) % 10) for i, L in enumerate(letters)}
    digits[answer] = digit_for_answer
    return {
        "id": cid,
        "choices": [f"{L}) {bodies[i]}" for i, L in enumerate(letters)],
        "answer": answer,
        "answer_idx": idx,
        "digits": digits,
    }


def test_choice_body_strips_prefix():
    assert choice_body("B) louder sound") == "louder sound"
    assert choice_body("no prefix") == "no prefix"


def test_shuffle_moves_digit_with_correct_body():
    ch = _challenge("1A", "B", digit_for_answer="7")
    correct_body = "bravo"
    rng = random.Random(0)
    shuffle_challenge_choices(ch, rng)
    assert ch["choices"][ch["answer_idx"]].endswith(correct_body)
    assert ch["answer"] == "ABCD"[ch["answer_idx"]]
    assert ch["digits"][ch["answer"]] == "7"


def test_apply_recomputes_room_code_from_correct_digits():
    rooms = [
        {
            "number": 1,
            "code": "77",
            "challenges": [
                _challenge("1A", "B", "7"),
                _challenge("1B", "B", "7"),
            ],
        }
    ]
    apply_answer_shuffle(rooms, seed=99)
    rebuilt = "".join(ch["digits"][ch["answer"]] for ch in rooms[0]["challenges"])
    assert rooms[0]["code"] == rebuilt == "77"


def test_is_balanced_rejects_letter_over_max():
    rooms = [{"challenges": [_challenge(f"1{L}", "B") for L in "ABCD"]}]
    assert is_balanced(rooms, max_per_letter=2) is False
    assert is_balanced(rooms, max_per_letter=4) is True


def test_find_balanced_seed_is_deterministic():
    rooms = []
    for n in range(1, 5):
        rooms.append(
            {
                "number": n,
                "code": "7777",
                "challenges": [
                    _challenge(f"{n}{L}", "B", "7") for L in "ABCD"
                ],
            }
        )
    seed_a = find_balanced_seed(copy.deepcopy(rooms), start_seed=20260725)
    seed_b = find_balanced_seed(copy.deepcopy(rooms), start_seed=20260725)
    assert seed_a == seed_b
    apply_answer_shuffle(rooms, seed_a)
    assert is_balanced(rooms, max_per_letter=2)
    assert sum(answer_letter_counts(rooms).values()) == 16


def test_maybe_shuffle_disabled_returns_same_list():
    rooms = [{"challenges": [_challenge("1A", "A")], "code": "1"}]
    out = maybe_shuffle_rooms(rooms, {"enabled": False, "seed": 1})
    assert out is rooms


def test_maybe_shuffle_enabled_returns_copy_and_balances():
    rooms = []
    for n in range(1, 5):
        rooms.append(
            {
                "number": n,
                "code": "7777",
                "challenges": [_challenge(f"{n}{L}", "B", "7") for L in "ABCD"],
            }
        )
    out = maybe_shuffle_rooms(rooms, {"enabled": True, "seed": 20260725})
    assert out is not rooms
    assert is_balanced(out, max_per_letter=2)
    assert rooms[0]["challenges"][0]["answer"] == "B"
