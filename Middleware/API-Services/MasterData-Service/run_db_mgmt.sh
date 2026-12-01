#!/usr/bin/env bash
# run_db_mgmt.sh — Runs Alembic migrations then starts the FastAPI app.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

if [ -f .env ]; then
    set -a
    source .env
    set +a
fi

echo "=== Setting up Python venv ==="
uv sync

echo "=== Running Alembic Migrations ==="
uv run python -m alembic upgrade head

echo ""
echo "=== Starting MasterData-Service ==="
exec uv run python -m uvicorn main:app --host 0.0.0.0 --port 8003 --reload
