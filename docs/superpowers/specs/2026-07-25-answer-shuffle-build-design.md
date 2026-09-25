# Answer Shuffle in Escape Room Build — Design

Date: 2026-07-25  
Status: approved  
Implementation target: `~/tpt_product` (canonical template)

## Goal

Every **new** scaffolded product shuffles multiple-choice answer letters automatically and deterministically when `PRODUCT` loads, so builds (HTML/PDF/PPTX) never ship with clustered correct letters (e.g. mostly B). Authors keep writing challenges in natural order; no separate shuffle step.

## Non-goals

- Migrating or redeploying finished products (`tpt_product2`–`25`, etc.)
- Re-rolling letters on every rebuild (order must be stable for a fixed seed + content)
- Persisting shuffled text back into `escape_room_content.py`
- Changing pedagogy, digit rules, or unlock hashing beyond letter/digit remapping

## Decisions

| Topic | Choice |
|---|---|
| Where | Shared module + apply in `product.py` at load |
| When | Every build/import that constructs `PRODUCT` |
| Stability | Deterministic from `answer_shuffle.seed` (+ deterministic seed search) |
| Rollout | New products only (scaffold default on) |
| Balance | No correct-answer letter appears more than **2** times **per room** |

For a standard 4-challenge room, that means at most two challenges share the same correct letter (e.g. A:2 · B:1 · C:1 · D:0 is fine; three B’s is not).

## Spec config

```yaml
answer_shuffle:
  enabled: true
  seed: 20260725
```

- Missing block or `enabled: false` → no shuffle (template demo / legacy copies).
- Scaffold writes `enabled: true` and a date-based integer `seed`.
- Digits move with choice text; room `code` is recomputed from correct-answer digits so science answers stay tied to the same unlock digits.

## Behavior

1. Load authored `ROOMS` from `escape_room_content.py` (natural order).
2. If `answer_shuffle.enabled`:
   - Deep-copy rooms.
   - From `seed`, search upward for the first seed whose shuffle yields no letter count `> 2` in any room.
   - Apply that shuffle in place on the copy.
3. Build `PRODUCT.rooms` / `PRODUCT.master_code` from the (possibly shuffled) rooms.
4. All `build_*.py` and `qa_check.py` consumers use `PRODUCT` only — no per-file shuffle helpers in new content.

## Module API (`answer_shuffle.py`)

- `choice_body(choice: str) -> str`
- `shuffle_challenge_choices(challenge: dict, rng: random.Random) -> None`
- `apply_answer_shuffle(rooms: list[dict], seed: int) -> None`  
  (per-challenge RNG key: `f"{seed}:{challenge['id']}"`; recompute each room `code`)
- `answer_letter_counts(rooms: list[dict]) -> dict[str, int]`  
  (global tallies; diagnostics / tests)
- `is_balanced(rooms: list[dict], *, max_per_letter: int = 2) -> bool`  
  True iff every room has no letter count `> max_per_letter`
- `find_balanced_seed(rooms: list[dict], start_seed: int, *, max_per_letter: int = 2, max_attempts: int = 5000) -> int`  
  Raises if none found within `max_attempts`.
- `maybe_shuffle_rooms(rooms: list[dict], config: dict | None) -> list[dict]`  
  Deep-copies when enabled; returns original list reference when disabled.

## Scaffold / template content

- `scaffold_new_product.py` sets `answer_shuffle.enabled: true` and `seed` (e.g. today’s `YYYYMMDD`).
- Template `escape_room_content.py` must **not** call an in-file `_apply_answer_shuffle` (would double-shuffle).
- Skill/docs note: bump `answer_shuffle.seed` only if you need a different letter mix after content edits.

## QA

When shuffle is enabled, `qa_check.py` fails if any letter count **in any room** on `PRODUCT.rooms` is `> 2`. Existing digit/code/`answer_idx` checks continue to run on post-shuffle rooms.

## Testing

- Unit tests for body strip, digit-follows-choice, code recompute, balance predicate, seed search determinism.
- `product.py` load test: enabled shuffle changes letter positions but preserves correct-choice digit sequence (room codes).
- Scaffold test: new product spec contains `answer_shuffle.enabled: true` and an int seed.

## Success criteria

- New scaffold → author content in natural order → first build produces balanced letters (≤2 each per room) without a manual shuffle pass.
- Rebuild with unchanged content + seed → identical letter order and codes.
- Finished products left alone; no redeploy required for this feature.
