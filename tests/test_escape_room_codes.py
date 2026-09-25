"""Unit tests for escape-room answer wiring and room/master codes.

Structural checks only (template content is not a shipped SKU answer key).
Scaffolded products should add locked EXPECTED_* maps in
test_answer_keys_and_codes.py when customizing challenges.
"""
from __future__ import annotations

import importlib
import sys
from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def product_module():
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root))
    for mod in ("product", "escape_room_content"):
        sys.modules.pop(mod, None)
    product = importlib.import_module("product")
    yield product
    for mod in ("product", "escape_room_content"):
        sys.modules.pop(mod, None)
    if str(root) in sys.path:
        sys.path.remove(str(root))


def _code_from_challenges(challenges):
    return "".join(str(ch["digits"][ch["answer"]]) for ch in challenges)


def test_answer_letter_matches_answer_idx(product_module):
    for room in product_module.PRODUCT.rooms:
        for ch in room["challenges"]:
            assert ch["answer"] in "ABCD"
            assert ch["answer"] == "ABCD"[ch["answer_idx"]]
            assert ch["choices"][ch["answer_idx"]].startswith(ch["answer"] + ")")


def test_digits_are_four_distinct_single_digits(product_module):
    for room in product_module.PRODUCT.rooms:
        for ch in room["challenges"]:
            digits = ch["digits"]
            assert set(digits.keys()) == {"A", "B", "C", "D"}
            vals = [str(digits[L]) for L in "ABCD"]
            assert all(len(v) == 1 and v.isdigit() for v in vals)
            assert len(set(vals)) == 4, f"{ch['id']}: {vals}"


def test_room_code_equals_correct_answer_digit_sequence(product_module):
    for room in product_module.PRODUCT.rooms:
        assert room["code"] == _code_from_challenges(room["challenges"])


def test_master_code_joins_room_codes(product_module):
    rooms = product_module.PRODUCT.rooms
    assert product_module.PRODUCT.master_code == "-".join(r["code"] for r in rooms)


def test_wrong_answer_does_not_produce_room_code(product_module):
    """Picking a wrong letter on the first challenge must not yield the room code."""
    for room in product_module.PRODUCT.rooms:
        challenges = room["challenges"]
        if not challenges:
            continue
        first = challenges[0]
        wrong = next(L for L in "ABCD" if L != first["answer"])
        bad = [str(first["digits"][wrong])] + [
            str(ch["digits"][ch["answer"]]) for ch in challenges[1:]
        ]
        assert "".join(bad) != room["code"]
