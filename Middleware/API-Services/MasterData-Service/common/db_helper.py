"""Database helper with multi-schema support.

Provides schema-aware connections for PostgreSQL (using search_path)
and schema-prefixed table names for SQLite.
"""
import os
import sqlite3
from contextlib import contextmanager
from common.config import AppConfig


def _pg_connection(schema: str | None = None):
    import psycopg2
    conn = psycopg2.connect(
        host=AppConfig.POSTGRES_HOST,
        port=AppConfig.POSTGRES_PORT,
        dbname=AppConfig.POSTGRES_DB,
        user=AppConfig.POSTGRES_USER,
        password=AppConfig.POSTGRES_PASSWORD,
    )
    if schema:
        with conn.cursor() as cur:
            cur.execute(f"SET search_path TO {schema}, public")
        conn.commit()
    return conn


def _sqlite_connection():
    os.makedirs(os.path.dirname(AppConfig.SQLITE_DB_PATH) or ".", exist_ok=True)
    return sqlite3.connect(AppConfig.SQLITE_DB_PATH)


@contextmanager
def get_db_connection(schema: str | None = None):
    """Yield a DB connection. For PostgreSQL, sets search_path to the given schema."""
    if AppConfig.DB_TYPE == "postgres":
        conn = _pg_connection(schema)
    else:
        conn = _sqlite_connection()
    try:
        yield conn
    finally:
        conn.close()


def table_name(table: str, schema: str | None = None) -> str:
    """Return a qualified table name.

    PostgreSQL: schema.table (search_path is also set, but explicit is safer).
    SQLite:     schema_table prefix pattern (no real schema support).
    """
    if not schema:
        return table
    if AppConfig.DB_TYPE == "postgres":
        return f"{schema}.{table}"
    return f"{schema}_{table}"


def get_schema(env_key: str, default: str) -> str:
    """Read a schema name from env, e.g. POSTGRES_SCHEMA_NIKE_PRODUCTS_66K."""
    return os.getenv(env_key, default)
