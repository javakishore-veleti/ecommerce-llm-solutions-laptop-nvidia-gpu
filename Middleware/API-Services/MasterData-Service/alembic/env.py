"""Alembic environment — reads DB config from .env, creates schemas, runs migrations."""
import os
from logging.config import fileConfig
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from alembic import context

load_dotenv()

config = context.config

DB_TYPE = os.getenv("DB_TYPE", "sqlite").lower()
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")
POSTGRES_DB = os.getenv("POSTGRES_DB", "ecommerce_llm")
POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "postgres")
POSTGRES_SCHEMA = os.getenv("POSTGRES_SCHEMA", "masterdata")

if DB_TYPE == "postgres":
    url = (
        f"postgresql+psycopg2://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
        f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
    )
else:
    db_path = os.getenv("SQLITE_DB_PATH", "./data/masterdata_service.db")
    os.makedirs(os.path.dirname(db_path) or ".", exist_ok=True)
    url = f"sqlite:///{db_path}"

target_metadata = None


def _create_schemas(connection):
    """Create the primary schema and any additional POSTGRES_SCHEMA_* schemas."""
    if DB_TYPE != "postgres":
        return
    connection.execute(text(f"CREATE SCHEMA IF NOT EXISTS {POSTGRES_SCHEMA}"))
    for key, value in os.environ.items():
        if key.startswith("POSTGRES_SCHEMA_") and key != "POSTGRES_SCHEMA" and value and value != POSTGRES_SCHEMA:
            connection.execute(text(f"CREATE SCHEMA IF NOT EXISTS {value}"))
    connection.commit()


def run_migrations_online():
    engine = create_engine(url)
    with engine.connect() as connection:
        _create_schemas(connection)
        if DB_TYPE == "postgres":
            connection.execute(text(f"SET search_path TO {POSTGRES_SCHEMA}, public"))
            connection.commit()
        context.configure(connection=connection, target_metadata=target_metadata, version_table_schema=POSTGRES_SCHEMA if DB_TYPE == "postgres" else None)
        with context.begin_transaction():
            context.run_migrations()
    engine.dispose()


run_migrations_online()
