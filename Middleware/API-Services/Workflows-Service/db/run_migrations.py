"""SQLite migration runner using Python's built-in sqlite3 module."""
import os
import re
import sqlite3
import sys


def run_sqlite_migrations(db_path: str, migrations_dir: str):
    os.makedirs(os.path.dirname(db_path) or ".", exist_ok=True)
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS schema_version (
            version TEXT PRIMARY KEY,
            applied_at TEXT NOT NULL DEFAULT (datetime('now'))
        )
    """)
    conn.commit()

    sql_files = sorted(
        f for f in os.listdir(migrations_dir)
        if f.endswith(".sql") and not f.endswith(".pg.sql") and re.match(r"V\d+__", f)
    )

    for sql_file in sql_files:
        version = sql_file.split("__")[0]
        cursor.execute("SELECT COUNT(*) FROM schema_version WHERE version=?", (version,))
        if cursor.fetchone()[0] > 0:
            print(f"Skipping {version} — already applied.")
            continue

        print(f"Applying {version} ({sql_file})...")
        sql_path = os.path.join(migrations_dir, sql_file)
        with open(sql_path, "r") as f:
            sql = f.read()
        cursor.executescript(sql)
        cursor.execute("INSERT INTO schema_version (version) VALUES (?)", (version,))
        conn.commit()
        print("  Done.")

    conn.close()
    print(f"SQLite migrations complete: {db_path}")


if __name__ == "__main__":
    db_path = sys.argv[1] if len(sys.argv) > 1 else "./data/workflows_service.db"
    migrations_dir = sys.argv[2] if len(sys.argv) > 2 else "./db/migrations"
    run_sqlite_migrations(db_path, migrations_dir)
