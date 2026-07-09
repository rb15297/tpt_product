#!/usr/bin/env bash
# Local validation gate for the TPT template repo (~/tpt_product).
# Used by humans, Cursor agents, and (when configured) no-mistakes test/lint steps.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PYTHON="${PYTHON:-}"
if [[ -z "$PYTHON" ]]; then
  if [[ -x "$ROOT/.venv/bin/python3" ]]; then
    PYTHON="$ROOT/.venv/bin/python3"
  else
    PYTHON="python3"
  fi
fi

echo "==> pytest"
"$PYTHON" -m pytest -q

echo "==> qa_check.py (content + TODO + hardcoded-spec scan)"
"$PYTHON" qa_check.py

echo "OK — template gate passed."
