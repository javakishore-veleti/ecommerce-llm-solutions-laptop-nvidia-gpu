#!/usr/bin/env bash
# run_db_mgmt.sh — Runs versioned SQL migrations then starts the FastAPI app.
# Usage: bash run_db_mgmt.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

if [ -f .env ]; then
    set -a
    source .env
    set +a
fi

DB_TYPE="${DB_TYPE:-sqlite}"
MIGRATIONS_DIR="$SCRIPT_DIR/db/migrations"

echo "=== DB Migration Manager ==="
echo "DB_TYPE: $DB_TYPE"

run_sqlite_migrations() {
    local db_path="${SQLITE_DB_PATH:-./data/masterdata_service.db}"
    mkdir -p "$(dirname "$db_path")"

    sqlite3 "$db_path" "CREATE TABLE IF NOT EXISTS schema_version (
        version TEXT PRIMARY KEY,
        applied_at TEXT NOT NULL DEFAULT (datetime('now'))
    );"

    for sql_file in $(ls "$MIGRATIONS_DIR"/V*.sql 2>/dev/null | grep -v '\.pg\.sql$' | sort); do
        version=$(basename "$sql_file" | sed 's/__.*//')
        already_applied=$(sqlite3 "$db_path" "SELECT COUNT(*) FROM schema_version WHERE version='$version';")
        if [ "$already_applied" -eq 0 ]; then
            echo "Applying $version ($(basename "$sql_file"))..."
            sqlite3 "$db_path" < "$sql_file"
            sqlite3 "$db_path" "INSERT INTO schema_version (version) VALUES ('$version');"
            echo "  Done."
        else
            echo "Skipping $version — already applied."
        fi
    done

    echo "SQLite migrations complete: $db_path"
}

run_postgres_migrations() {
    local pg_host="${POSTGRES_HOST:-localhost}"
    local pg_port="${POSTGRES_PORT:-5432}"
    local pg_db="${POSTGRES_DB:-ecommerce_llm}"
    local pg_user="${POSTGRES_USER:-postgres}"
    export PGPASSWORD="${POSTGRES_PASSWORD:-postgres}"

    local psql_cmd="psql -h $pg_host -p $pg_port -U $pg_user -d $pg_db -v ON_ERROR_STOP=1"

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
}

if [ "$DB_TYPE" = "postgres" ]; then
    run_postgres_migrations
else
    run_sqlite_migrations
fi

echo ""
echo "=== Starting MasterData-Service ==="
exec uvicorn src.main:app --host 0.0.0.0 --port 8003 --reload
