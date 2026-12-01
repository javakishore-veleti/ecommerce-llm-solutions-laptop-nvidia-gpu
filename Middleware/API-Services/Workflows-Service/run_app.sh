#!/bin/bash
# run_app.sh — Start the Workflows Service (no DB migrations needed)

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "=== Setting up Python venv ==="
uv sync

echo "=== Workflows Service — Starting on port 8004 ==="
exec uv run python -m uvicorn main:app --host 0.0.0.0 --port 8004 --reload
