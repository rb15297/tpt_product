# Answer Shuffle Build Integration — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add deterministic, balanced MC answer shuffling to the `~/tpt_product` template so every new scaffolded product shuffles letters automatically at `PRODUCT` load (no author step; ≤2 occurrences of any letter per room).

**Architecture:** New `answer_shuffle.py` module owns shuffle + seed search. `product.py` deep-copies and shuffles `ROOMS` when `product_spec.yaml` has `answer_shuffle.enabled: true`. Scaffold writes that block by default. `qa_check.py` enforces the ≤2 letter-per-room cap on `PRODUCT.rooms`. Finished products are not migrated.

**Tech Stack:** Python 3.12, PyYAML, pytest (existing template tooling)

**Spec:** `docs/superpowers/specs/2026-07-25-answer-shuffle-build-design.md` (in this workspace); implement in `~/tpt_product`.

## Global Constraints

- Implementation root: `/home/ross/tpt_product` (canonical template), not numbered product folders
- Do not migrate or redeploy finished `tpt_productN` products
- Shuffle must be deterministic for fixed content + start seed
- Balance rule: no correct-answer letter appears more than 2 times per room
- Digits move with choice text; room codes recomputed from correct-answer digits
- Template `escape_room_content.py` must not call an in-file shuffle apply
- Edit content/spec/scaffold/QA only as listed — no hardcoded titles in new modules (`qa_scan`)

## File map

| File | Role |
|---|---|
| `answer_shuffle.py` | Shuffle + balance + seed search + `maybe_shuffle_rooms` |
| `product.py` | Load `answer_shuffle` from spec; feed shuffled rooms into `Product` |
| `product_spec.yaml` | Optional `answer_shuffle` on template (default off / omitted) |
| `scaffold_new_product.py` | Write `answer_shuffle.enabled: true` + date seed |
| `qa_check.py` | Fail when enabled and any letter count in a room `> 2` |
| `tests/test_answer_shuffle.py` | Unit tests for the module |
| `tests/test_product.py` | Load-time shuffle integration |
| `tests/test_scaffold.py` | Scaffold writes shuffle config |
| `tests/test_qa_*.py` / `qa_check` tests | Balance gate when enabled |
| `.cursor/skills/tpt-escape-room-template/SKILL.md` | Document automatic shuffle for new products |

---

### Task 1: `answer_shuffle` core module + unit tests

**Files:**
- Create: `/home/ross/tpt_product/answer_shuffle.py`
- Create: `/home/ross/tpt_product/tests/test_answer_shuffle.py`

**Interfaces:**
- Produces:
  - `choice_body(choice: str) -> str`
  - `shuffle_challenge_choices(challenge: dict, rng: random.Random) -> None`
  - `apply_answer_shuffle(rooms: list[dict], seed: int) -> None`
  - `answer_letter_counts(rooms: list[dict]) -> dict[str, int]`
  - `is_balanced(rooms: list[dict], *, max_per_letter: int = 2) -> bool`
  - `find_balanced_seed(rooms: list[dict], start_seed: int, *, max_per_letter: int = 2, max_attempts: int = 5000) -> int`
  - `maybe_shuffle_rooms(rooms: list[dict], config: dict | None) -> list[dict]`

- [ ] **Step 1: Write the failing tests**

Create `/home/ross/tpt_product/tests/test_answer_shuffle.py`:

```python
"""Unit tests for answer_shuffle.py."""
import copy
import random

import pytest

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
    # 4 B's in one room with max_per_letter=2 → unbalanced; with 4 → ok
    assert is_balanced(rooms, max_per_letter=2) is False
    assert is_balanced(rooms, max_per_letter=4) is True


def test_find_balanced_seed_is_deterministic():
    # 16 challenges all authored as B — needs a seed that spreads letters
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
    # authored list unchanged
    assert rooms[0]["challenges"][0]["answer"] == "B"
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
cd /home/ross/tpt_product && pytest -q tests/test_answer_shuffle.py
```

Expected: FAIL with `ModuleNotFoundError: No module named 'answer_shuffle'` (or import errors).

- [ ] **Step 3: Implement `answer_shuffle.py`**

Create `/home/ross/tpt_product/answer_shuffle.py`:

```python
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
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
cd /home/ross/tpt_product && pytest -q tests/test_answer_shuffle.py
```

Expected: PASS (all tests green).

- [ ] **Step 5: Commit** (only if the user asked for a commit)

```bash
cd /home/ross/tpt_product
git add answer_shuffle.py tests/test_answer_shuffle.py
git commit -m "$(cat <<'EOF'
feat: add deterministic answer_shuffle module with ≤2 letter-per-room balance

EOF
)"
```

---

### Task 2: Wire shuffle into `product.py`

**Files:**
- Modify: `/home/ross/tpt_product/product.py`
- Modify: `/home/ross/tpt_product/tests/test_product.py`
- Test: copy `answer_shuffle.py` into isolated product fixtures (or import from template path)

**Interfaces:**
- Consumes: `maybe_shuffle_rooms(rooms, config)`
- Produces: `PRODUCT.rooms` / `PRODUCT.master_code` reflect post-shuffle state when enabled

- [ ] **Step 1: Write/extend failing product load tests**

In `/home/ross/tpt_product/tests/test_product.py`, add helpers + tests. Update `isolated_product` setup so `answer_shuffle.py` is available in `tmp_path` (copy from template root alongside `product.py`).

```python
def test_product_shuffle_disabled_keeps_authored_answers(isolated_product):
    import product
    assert [c["answer"] for r in product.PRODUCT.rooms for c in r["challenges"]] == ["A", "B"]


def test_product_shuffle_enabled_is_deterministic(tmp_path, monkeypatch):
    _write_spec(tmp_path, {"answer_shuffle": {"enabled": True, "seed": 20260725}})
    _write_content(tmp_path)
    real = Path(__file__).resolve().parents[1]
    shutil.copy(real / "product.py", tmp_path / "product.py")
    shutil.copy(real / "answer_shuffle.py", tmp_path / "answer_shuffle.py")
    monkeypatch.syspath_prepend(str(tmp_path))
    import sys
    for mod in ("product", "escape_room_content", "answer_shuffle"):
        sys.modules.pop(mod, None)
    import product as p1
    rooms_a = copy.deepcopy(p1.PRODUCT.rooms)
    for mod in ("product", "escape_room_content", "answer_shuffle"):
        sys.modules.pop(mod, None)
    import product as p2
    assert [
        (c["answer"], c["digits"][c["answer"]])
        for r in rooms_a for c in r["challenges"]
    ] == [
        (c["answer"], c["digits"][c["answer"]])
        for r in p2.PRODUCT.rooms for c in r["challenges"]
    ]
    # correct-answer digits (codes) unchanged vs authored
    assert [r["code"] for r in p2.PRODUCT.rooms] == ["1", "6"]
```

Also update the existing `isolated_product` fixture to copy `answer_shuffle.py`.

- [ ] **Step 2: Run the new tests — expect fail**

```bash
cd /home/ross/tpt_product && pytest -q tests/test_product.py -k shuffle
```

Expected: FAIL (spec key ignored / ImportError / answers not shuffled path incomplete).

- [ ] **Step 3: Implement load wiring in `product.py`**

Near the top of `/home/ross/tpt_product/product.py`:

```python
from answer_shuffle import maybe_shuffle_rooms
```

Add helper:

```python
def _load_answer_shuffle(spec: dict) -> dict | None:
    raw = spec.get("answer_shuffle")
    if raw is None:
        return None
    if not isinstance(raw, dict):
        raise ValueError("product_spec.yaml answer_shuffle: must be a mapping")
    return {
        "enabled": bool(raw.get("enabled", False)),
        "seed": int(raw["seed"]) if raw.get("enabled") else int(raw.get("seed") or 0),
    }
```

When `enabled` is true, `seed` is required — raise `ValueError` if missing.

In `_load()`:

```python
    shuffle_cfg = _load_answer_shuffle(spec)
    rooms = maybe_shuffle_rooms(list(ROOMS), shuffle_cfg)
    master_code = "-".join(r["code"] for r in rooms)
    ...
        rooms=rooms,
```

- [ ] **Step 4: Run product tests**

```bash
cd /home/ross/tpt_product && pytest -q tests/test_product.py
```

Expected: PASS.

- [ ] **Step 5: Commit** (only if requested)

```bash
cd /home/ross/tpt_product
git add product.py tests/test_product.py
git commit -m "$(cat <<'EOF'
feat: apply answer_shuffle when loading PRODUCT

EOF
)"
```

---

### Task 3: Scaffold defaults + template spec

**Files:**
- Modify: `/home/ross/tpt_product/scaffold_new_product.py`
- Modify: `/home/ross/tpt_product/tests/test_scaffold.py`
- Modify: `/home/ross/tpt_product/product_spec.yaml` (omit shuffle or `enabled: false` so template demo is unchanged)

**Interfaces:**
- Consumes: none from Task 1 at runtime (writes YAML only)
- Produces: new products with `answer_shuffle: {enabled: true, seed: <YYYYMMDD int>}`

- [ ] **Step 1: Write failing scaffold test**

```python
def test_scaffold_enables_answer_shuffle(fake_home, monkeypatch):
    s = _import_scaffold(monkeypatch)
    new_path = s.scaffold(fake_home, "Shuffle Ready")
    spec = yaml.safe_load((new_path / "product_spec.yaml").read_text())
    assert spec["answer_shuffle"]["enabled"] is True
    assert isinstance(spec["answer_shuffle"]["seed"], int)
```

- [ ] **Step 2: Run test — expect fail**

```bash
cd /home/ross/tpt_product && pytest -q tests/test_scaffold.py::test_scaffold_enables_answer_shuffle
```

Expected: FAIL (`KeyError: 'answer_shuffle'`).

- [ ] **Step 3: Implement scaffold write**

In `scaffold()` after loading/updating `spec`, before writing:

```python
    from datetime import date
    spec["answer_shuffle"] = {
        "enabled": True,
        "seed": int(date.today().strftime("%Y%m%d")),
    }
```

Ensure template `product_spec.yaml` does **not** enable shuffle (omit the key, or set `enabled: false`) so the template’s own authored letters stay as-is for template demos.

- [ ] **Step 4: Run scaffold tests**

```bash
cd /home/ross/tpt_product && pytest -q tests/test_scaffold.py
```

Expected: PASS.

- [ ] **Step 5: Commit** (only if requested)

```bash
cd /home/ross/tpt_product
git add scaffold_new_product.py tests/test_scaffold.py product_spec.yaml
git commit -m "$(cat <<'EOF'
feat: scaffold new products with answer_shuffle enabled

EOF
)"
```

---

### Task 4: QA balance gate

**Files:**
- Modify: `/home/ross/tpt_product/qa_check.py`
- Modify: `/home/ross/tpt_product/tests/test_qa_check_todo.py` (or add `tests/test_qa_answer_shuffle.py`)

**Interfaces:**
- Consumes: `PRODUCT` rooms; `answer_letter_counts` / `is_balanced` from `answer_shuffle`
- Produces: QA error when shuffle enabled and any per-room letter count `> 2`

- [ ] **Step 1: Write failing QA test**

Create a minimal isolated product with `answer_shuffle.enabled: true` and force a pathological case by mocking — simpler approach: unit-test a new helper inside `qa_check`, or call `check_answer_balance(rooms, enabled=True)`:

Prefer extracting a small function in `qa_check.py`:

```python
def check_answer_letter_balance(rooms, *, enabled: bool, max_per_letter: int = 2) -> list[str]:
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
```

Test:

```python
def test_balance_ok_when_disabled():
    rooms = [{"challenges": [{"answer": "B"}] * 10}]
    assert check_answer_letter_balance(rooms, enabled=False) == []

def test_balance_flags_over_max_when_enabled():
    rooms = [{"number": 1, "challenges": [{"answer": "B"} for _ in range(3)]}]
    errs = check_answer_letter_balance(rooms, enabled=True, max_per_letter=2)
    assert any("letter B" in e for e in errs)
```

- [ ] **Step 2: Run test — expect fail**

```bash
cd /home/ross/tpt_product && pytest -q tests/test_qa_answer_shuffle.py
```

Expected: FAIL (function missing).

- [ ] **Step 3: Implement and call from `main`/content checks**

In `qa_check.py`, after digit/code checks, read shuffle config from the loaded spec (same fields as `product.py`) or from `PRODUCT` if you add an attribute. Minimal approach: reload `answer_shuffle` flag from `product_spec.yaml` next to `PRODUCT_ROOT`, or add `answer_shuffle: dict` onto `Product`.

Recommended: add optional field on `Product`:

```python
answer_shuffle: dict = field(default_factory=dict)
```

Set in `_load()` from `_load_answer_shuffle`. Then in QA:

```python
errors.extend(
    check_answer_letter_balance(
        PRODUCT.rooms,
        enabled=bool(PRODUCT.answer_shuffle.get("enabled")),
    )
)
```

Note: because `maybe_shuffle_rooms` already searches for a balanced seed, QA should pass for normal 16-challenge packs; the gate catches broken search, disabled-but-skewed isn’t checked, and protects against future regressions.

- [ ] **Step 4: Run QA-related tests + full suite**

```bash
cd /home/ross/tpt_product && pytest -q
```

Expected: PASS.

- [ ] **Step 5: Commit** (only if requested)

```bash
cd /home/ross/tpt_product
git add qa_check.py product.py tests/test_qa_answer_shuffle.py
git commit -m "$(cat <<'EOF'
feat: QA fails when shuffled answer letters exceed 2 per room

EOF
)"
```

---

### Task 5: Skill / docs note

**Files:**
- Modify: `/home/ross/tpt_product/.cursor/skills/tpt-escape-room-template/SKILL.md`
- Modify: `/home/ross/tpt_product2/.cursor/skills/tpt-escape-room-template/SKILL.md` only if this workspace skill is the one agents read for products — prefer updating the template skill; scaffold copies `.cursor/` into new products

- [ ] **Step 1: Add a short Pedagogy / Build note**

In the template skill, under “What to edit” or “Pedagogy”, add:

```markdown
## Answer shuffle (new products)

Scaffold sets `answer_shuffle.enabled: true` in `product_spec.yaml`.
At `PRODUCT` load, choices are shuffled deterministically from `answer_shuffle.seed`
(searching upward until no correct letter appears more than 2 times in any room).
Author challenges in natural order in `escape_room_content.py` — do **not** add
in-file `_apply_answer_shuffle` helpers (double shuffle).
Bump `answer_shuffle.seed` only if you need a different letter mix after content edits.
Finished older products are left as-is.
```

- [ ] **Step 2: Sanity-check template still loads**

```bash
cd /home/ross/tpt_product && python3 -c "from product import PRODUCT; print(PRODUCT.subtitle, PRODUCT.master_code)"
pytest -q
```

Expected: import OK; full suite PASS.

- [ ] **Step 3: Commit** (only if requested)

```bash
cd /home/ross/tpt_product
git add .cursor/skills/tpt-escape-room-template/SKILL.md
git commit -m "$(cat <<'EOF'
docs: note automatic answer_shuffle for new scaffolds

EOF
)"
```

---

## Self-review vs spec

| Spec requirement | Task |
|---|---|
| Shared module + load-time apply | Task 1–2 |
| Deterministic seed + search for ≤2 per room | Task 1 (`find_balanced_seed`) |
| Scaffold default on; template demo off | Task 3 |
| QA ≤2-per-room gate | Task 4 |
| No old-product migration | Global constraint (no task) |
| Digits/codes follow correct body | Task 1 tests |
| Skill docs | Task 5 |

No TBD/placeholder steps remain. Types/names are consistent: `maybe_shuffle_rooms`, `find_balanced_seed`, `max_per_letter=2`.
