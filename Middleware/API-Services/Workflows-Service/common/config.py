import os
from dotenv import load_dotenv

load_dotenv()


class AppConfig:
    DB_TYPE = os.getenv("DB_TYPE", "sqlite").lower()
    SQLITE_DB_PATH = os.getenv("SQLITE_DB_PATH", "./data/workflows_service.db")
    POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
    POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")
    POSTGRES_DB = os.getenv("POSTGRES_DB", "ecommerce_llm")
    POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "postgres")
    POSTGRES_SCHEMA = os.getenv("POSTGRES_SCHEMA", "workflows")

    AIRFLOW_BASE_URL = os.getenv("AIRFLOW_BASE_URL", "http://localhost:8080")
    AIRFLOW_USERNAME = os.getenv("AIRFLOW_USERNAME", "admin")
    AIRFLOW_PASSWORD = os.getenv("AIRFLOW_PASSWORD", "admin")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    # Airflow variable/secret metadata: description + required flag.
    # Values are read from env at sync time via AIRFLOW_VAR_ / AIRFLOW_SECRET_ prefix.
    AIRFLOW_VAR_METADATA: dict[str, dict] = {
        # Dataset source
        "NIKE_DATASET_URL":    {"description": "HuggingFace CSV download URL", "required": True},
        "NIKE_DATASET_LOCAL_DIR_NIKE_PRODUCTS_66K": {"description": "Local directory for downloaded dataset", "required": True},
        "NIKE_DATASET_CSV_PATH_NIKE_PRODUCTS_66K": {"description": "Full path to the downloaded CSV file", "required": True},
        # PostgreSQL
        "POSTGRES_HOST":       {"description": "PostgreSQL host (Docker container name)", "required": True},
        "POSTGRES_PORT":       {"description": "PostgreSQL port", "required": True},
        "POSTGRES_DB":         {"description": "PostgreSQL database name", "required": True},
        "POSTGRES_USER":       {"description": "PostgreSQL user", "required": True},
        "POSTGRES_SCHEMA_NIKE_PRODUCTS_66K": {"description": "PostgreSQL schema for Nike Products 66K dataset tables", "required": True},
        # ChromaDB
        "CHROMADB_HOST":       {"description": "ChromaDB host (Docker container name)", "required": True},
        "CHROMADB_PORT":       {"description": "ChromaDB server port", "required": True},
        "NIKE_CHROMADB_COLLECTION": {"description": "ChromaDB collection name for Nike 66K embeddings", "required": True},
        # PgVector
        "PGVECTOR_ENABLED":    {"description": "Enable PgVector embedding storage", "required": False},
        "PGVECTOR_HOST":       {"description": "PgVector host (Docker container name)", "required": False},
        "PGVECTOR_PORT":       {"description": "PgVector PostgreSQL port", "required": False},
        "PGVECTOR_DB":         {"description": "PgVector PostgreSQL database", "required": False},
        "PGVECTOR_SCHEMA":     {"description": "PgVector PostgreSQL schema", "required": False},
        # MongoDB
        "MONGODB_ENABLED":     {"description": "Enable MongoDB as additional data store", "required": False},
        "MONGODB_HOST":        {"description": "MongoDB host (Docker container name)", "required": False},
        "MONGODB_PORT":        {"description": "MongoDB port", "required": False},
        "MONGODB_DB":          {"description": "MongoDB database name", "required": False},
        "MONGODB_COLLECTION":  {"description": "MongoDB collection name", "required": False},
        # Embedding
        "EMBEDDING_SERVER":    {"description": "Embedding inference server type", "required": True},
        "EMBEDDING_MODEL":     {"description": "Embedding model name", "required": True},
        "EMBEDDING_URL":       {"description": "Embedding API endpoint (host.docker.internal = host from Docker)", "required": True},
        "EMBEDDING_DIMENSION": {"description": "Embedding vector dimension", "required": True},
        # Workflows Service
        "WORKFLOWS_SERVICE_URL": {"description": "Workflows Service URL (host.docker.internal = host from Docker)", "required": True},
        "MASTERDATA_SERVICE_URL": {"description": "MasterData Service URL for dataset ingest API (host.docker.internal = host from Docker)", "required": True},
    }

    AIRFLOW_SECRET_METADATA: dict[str, dict] = {
        "POSTGRES_PASSWORD":   {"description": "PostgreSQL password", "required": True},
        "HUGGINGFACE_TOKEN":   {"description": "HuggingFace API token for private datasets", "required": True},
        "MONGODB_USER":        {"description": "MongoDB user", "required": False},
        "MONGODB_PASSWORD":    {"description": "MongoDB password", "required": False},
    }

    @classmethod
    def get_airflow_variables(cls) -> dict[str, str]:
        """Read all AIRFLOW_VAR_* values from env."""
        result = {}
        for key in cls.AIRFLOW_VAR_METADATA:
            val = os.getenv(f"AIRFLOW_VAR_{key}", "")
            if val:
                result[key] = val
        return result

    @classmethod
    def get_airflow_secrets(cls) -> dict[str, str]:
        """Read all AIRFLOW_SECRET_* values from env."""
        result = {}
        for key in cls.AIRFLOW_SECRET_METADATA:
            val = os.getenv(f"AIRFLOW_SECRET_{key}", "")
            if val:
                result[key] = val
        return result
