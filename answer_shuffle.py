"""Deterministic MC answer-letter shuffle for escape room challenges."""
from __future__ import annotations

import copy
import random
from collections import Counter
from typing import Any


def choice_body(choice: str) -> str:
    """Strip leading 'A) ' / 'B) ' style prefixes from a choice string."""
    if len(choice) >= 3 and choice[1] == ")" and choice[2] == " ":
        return choice[3:]
    return choice


def shuffle_challenge_choices(challenge: dict, rng: random.Random) -> None:
    """Permute MC options in place; update answer letter/idx and digit map."""
    letters = "ABCD"
    bodies = [choice_body(c) for c in challenge["choices"]]
    correct_body = bodies[challenge["answer_idx"]]
    order = list(range(4))
    rng.shuffle(order)

    new_bodies = [bodies[i] for i in order]
    old_digits = [challenge["digits"][letters[i]] for i in range(4)]
    challenge["choices"] = [f"{letters[i]}) {new_bodies[i]}" for i in range(4)]
    challenge["digits"] = {letters[i]: old_digits[order[i]] for i in range(4)}
    new_idx = new_bodies.index(correct_body)
    challenge["answer_idx"] = new_idx
    challenge["answer"] = letters[new_idx]


def apply_answer_shuffle(rooms: list[dict], seed: int) -> None:
    """Shuffle each challenge's options with a deterministic per-id RNG."""
    for room in rooms:
        for challenge in room["challenges"]:
            rng = random.Random(f"{seed}:{challenge['id']}")
            shuffle_challenge_choices(challenge, rng)
        room["code"] = "".join(
            str(ch["digits"][ch["answer"]]) for ch in room["challenges"]
        )


def answer_letter_counts(rooms: list[dict]) -> dict[str, int]:
    counts: Counter[str] = Counter()
    for room in rooms:
        for ch in room["challenges"]:
            counts[ch["answer"]] += 1
    return {L: int(counts.get(L, 0)) for L in "ABCD"}


def is_balanced(rooms: list[dict], *, max_per_letter: int = 2) -> bool:
    for room in rooms:
        counts: Counter[str] = Counter()
        for ch in room["challenges"]:
            counts[ch["answer"]] += 1
        if max(counts.values(), default=0) > max_per_letter:
            return False
    return True


def find_balanced_seed(
    rooms: list[dict],
    start_seed: int,
    *,
    max_per_letter: int = 2,
    max_attempts: int = 5000,
) -> int:
    """Return the first seed >= start_seed whose shuffle meets the balance rule."""
    for offset in range(max_attempts):
        seed = start_seed + offset
        trial = copy.deepcopy(rooms)
        apply_answer_shuffle(trial, seed)
        if is_balanced(trial, max_per_letter=max_per_letter):
            return seed
    raise ValueError(
        f"No balanced answer shuffle seed in "
        f"[{start_seed}, {start_seed + max_attempts})"
    )


def maybe_shuffle_rooms(
    rooms: list[dict], config: dict[str, Any] | None
) -> list[dict]:
    """
    If config.enabled, return a deep-copied shuffled room list.
    Otherwise return the original rooms list unchanged.
    """
    cfg = config or {}
    if not cfg.get("enabled"):
        return rooms
    seed = int(cfg["seed"])
    out = copy.deepcopy(rooms)
    balanced_seed = find_balanced_seed(out, start_seed=seed)
    apply_answer_shuffle(out, balanced_seed)
    return out
