import os
from dotenv import load_dotenv

load_dotenv()


class AppConfig:
    DB_TYPE = os.getenv("DB_TYPE", "sqlite").lower()
    SQLITE_DB_PATH = os.getenv("SQLITE_DB_PATH", "./data/masterdata_service.db")
    POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
    POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")
    POSTGRES_DB = os.getenv("POSTGRES_DB", "ecommerce_llm")
    POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "postgres")
    POSTGRES_SCHEMA = os.getenv("POSTGRES_SCHEMA", "masterdata")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    # Dataset ingest batch size (generic default, overridable per dataset in DATASET_REGISTRY)
    DATASET_INGEST_BATCH_SIZE = int(os.getenv(
        "DATASET_INGEST_BATCH_SIZE", "100"
    ))

    @classmethod
    def get_db_url(cls) -> str:
        if cls.DB_TYPE == "postgres":
            return (
                f"postgresql://{cls.POSTGRES_USER}:{cls.POSTGRES_PASSWORD}"
                f"@{cls.POSTGRES_HOST}:{cls.POSTGRES_PORT}/{cls.POSTGRES_DB}"
                f"?options=-csearch_path%3D{cls.POSTGRES_SCHEMA},public"
            )
        return f"sqlite:///{cls.SQLITE_DB_PATH}"
