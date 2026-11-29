#!/usr/bin/env bash
# run_db_mgmt.sh — Runs versioned SQL migrations then starts the FastAPI app.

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

DB_TYPE="${DB_TYPE:-sqlite}"
MIGRATIONS_DIR="$SCRIPT_DIR/db/migrations"

echo "=== DB Migration Manager ==="
echo "DB_TYPE: $DB_TYPE"

if [ "$DB_TYPE" = "postgres" ]; then
    pg_host="${POSTGRES_HOST:-localhost}"
    pg_port="${POSTGRES_PORT:-5432}"
    pg_db="${POSTGRES_DB:-ecommerce_llm}"
    pg_user="${POSTGRES_USER:-postgres}"
    export PGPASSWORD="${POSTGRES_PASSWORD:-postgres}"

    psql_cmd="psql -h $pg_host -p $pg_port -U $pg_user -d $pg_db -v ON_ERROR_STOP=1"

    $psql_cmd -c "CREATE TABLE IF NOT EXISTS schema_version (
        version VARCHAR(50) PRIMARY KEY,
        applied_at TIMESTAMP NOT NULL DEFAULT NOW()
    );" 2>/dev/null

    for sql_file in $(ls "$MIGRATIONS_DIR"/V*.pg.sql 2>/dev/null | sort); do
        version=$(basename "$sql_file" | sed 's/__.*//')
        already_applied=$($psql_cmd -t -c "SELECT COUNT(*) FROM schema_version WHERE version='$version';" | tr -d ' ')
        if [ "$already_applied" -eq 0 ]; then
            echo "Applying $version ($(basename "$sql_file"))..."
            $psql_cmd -f "$sql_file"
            $psql_cmd -c "INSERT INTO schema_version (version) VALUES ('$version');"
            echo "  Done."
        else
            echo "Skipping $version — already applied."
        fi
    done

    unset PGPASSWORD
    echo "PostgreSQL migrations complete: $pg_db@$pg_host:$pg_port"
else
    db_path="${SQLITE_DB_PATH:-./data/workflows_service.db}"
    uv run python db/run_migrations.py "$db_path" "$MIGRATIONS_DIR"
fi

echo ""
echo "=== Starting Workflows-Service ==="
WF_PORT="${WF_PORT:-8004}"
exec uv run uvicorn main:app --host 0.0.0.0 --port "$WF_PORT" --reload
