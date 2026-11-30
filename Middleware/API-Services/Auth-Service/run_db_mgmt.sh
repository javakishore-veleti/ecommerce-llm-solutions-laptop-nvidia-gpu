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

# Ensure venv and dependencies
echo "=== Setting up Python venv ==="
uv sync

DB_TYPE="${DB_TYPE:-sqlite}"
MIGRATIONS_DIR="$SCRIPT_DIR/db/migrations"

echo "=== DB Migration Manager ==="
echo "DB_TYPE: $DB_TYPE"

if [ "$DB_TYPE" = "postgres" ]; then
    pg_db="${POSTGRES_DB:-ecommerce_llm}"
    pg_user="${POSTGRES_USER:-postgres}"
    pg_pass="${POSTGRES_PASSWORD:-postgres}"
    pg_schema="${POSTGRES_SCHEMA:-auth}"
    pg_container="${POSTGRES_CONTAINER:-local-postgres}"

    psql_base="docker exec -e PGPASSWORD=$pg_pass $pg_container psql -U $pg_user -d $pg_db -v ON_ERROR_STOP=1"

    # Create dedicated schema for this service
    $psql_base -c "CREATE SCHEMA IF NOT EXISTS $pg_schema;" 2>/dev/null
    echo "Primary schema: $pg_schema"

    # Create any additional schemas defined as POSTGRES_SCHEMA_* in .env
    for extra_schema_var in $(env | grep '^POSTGRES_SCHEMA_' | grep -v '^POSTGRES_SCHEMA=' | cut -d= -f1); do
        extra_schema="${!extra_schema_var}"
        if [ -n "$extra_schema" ] && [ "$extra_schema" != "$pg_schema" ]; then
            $psql_base -c "CREATE SCHEMA IF NOT EXISTS $extra_schema;" 2>/dev/null
            echo "Additional schema: $extra_schema (from $extra_schema_var)"
        fi
    done

    # Helper: run SQL in schema context
    run_in_schema() {
        $psql_base -c "SET search_path TO $pg_schema, public; $1"
    }
    run_file_in_schema() {
        { echo "SET search_path TO $pg_schema, public;"; cat "$1"; } | docker exec -i -e PGPASSWORD=$pg_pass $pg_container psql -U $pg_user -d $pg_db -v ON_ERROR_STOP=1
    }

    run_in_schema "CREATE TABLE IF NOT EXISTS schema_version (
        version VARCHAR(50) PRIMARY KEY,
        applied_at TIMESTAMP NOT NULL DEFAULT NOW()
    );"

    for sql_file in $(ls "$MIGRATIONS_DIR"/V*.pg.sql 2>/dev/null | sort); do
        version=$(basename "$sql_file" | sed 's/__.*//')
        already_applied=$($psql_base -t -c "SET search_path TO $pg_schema, public; SELECT COUNT(*) FROM schema_version WHERE version='$version';" | tr -d ' ')
        if [ "$already_applied" -eq 0 ]; then
            echo "Applying $version ($(basename "$sql_file"))..."
            run_file_in_schema "$sql_file"
            run_in_schema "INSERT INTO schema_version (version) VALUES ('$version');"
            echo "  Done."
        else
            echo "Skipping $version — already applied."
        fi
    done

    echo "PostgreSQL migrations complete: $pg_db/$pg_schema@$pg_container"
else
    db_path="${SQLITE_DB_PATH:-./data/auth_service.db}"
    uv run python db/run_migrations.py "$db_path" "$MIGRATIONS_DIR"
fi

echo ""
echo "=== Starting Auth-Service ==="
exec uv run uvicorn main:app --host 0.0.0.0 --port 8001 --reload
