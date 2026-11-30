"""Shared PostgreSQL connection pool for the MasterData Service."""
import psycopg2
from psycopg2 import pool
from common.config import AppConfig
from common.logger import get_logger

logger = get_logger("common.db_pool")

_pool: pool.ThreadedConnectionPool | None = None


def get_pool() -> pool.ThreadedConnectionPool:
    global _pool
    if _pool is None or _pool.closed:
        logger.info("Creating PostgreSQL connection pool — host=%s db=%s schema=%s",
                     AppConfig.POSTGRES_HOST, AppConfig.POSTGRES_DB, AppConfig.POSTGRES_SCHEMA)
        _pool = pool.ThreadedConnectionPool(
            minconn=1,
            maxconn=10,
            host=AppConfig.POSTGRES_HOST,
            port=AppConfig.POSTGRES_PORT,
            dbname=AppConfig.POSTGRES_DB,
            user=AppConfig.POSTGRES_USER,
            password=AppConfig.POSTGRES_PASSWORD,
            options=f"-c search_path={AppConfig.POSTGRES_SCHEMA},public",
        )
    return _pool


def get_connection():
    """Get a connection from the pool. Caller must return it via put_connection()."""
    return get_pool().getconn()


def put_connection(conn, close=False):
    """Return a connection to the pool."""
    try:
        get_pool().putconn(conn, close=close)
    except Exception as e:
        logger.warning("Error returning connection to pool: %s", e)
