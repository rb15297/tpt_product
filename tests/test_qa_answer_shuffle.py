"""QA gate for per-room correct-letter balance when answer_shuffle is on."""
from qa_check import check_answer_letter_balance


def test_balance_ok_when_disabled():
    rooms = [{"challenges": [{"answer": "B"}] * 10}]
    assert check_answer_letter_balance(rooms, enabled=False) == []


def test_balance_flags_over_max_when_enabled():
    rooms = [{"number": 1, "challenges": [{"answer": "B"} for _ in range(3)]}]
    errs = check_answer_letter_balance(rooms, enabled=True, max_per_letter=2)
    assert any("letter B" in e for e in errs)


def test_balance_ok_when_enabled_and_under_max():
    rooms = [{"number": 1, "challenges": [{"answer": L} for L in "ABCD"]}]
    assert check_answer_letter_balance(rooms, enabled=True) == []
