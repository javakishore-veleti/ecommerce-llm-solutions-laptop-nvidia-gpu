import os
from dotenv import load_dotenv

load_dotenv()


class AppConfig:
    AIRFLOW_BASE_URL = os.getenv("AIRFLOW_BASE_URL", "http://localhost:8080")
    AIRFLOW_USERNAME = os.getenv("AIRFLOW_USERNAME", "admin")
    AIRFLOW_PASSWORD = os.getenv("AIRFLOW_PASSWORD", "admin")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
