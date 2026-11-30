import os
from dotenv import load_dotenv

load_dotenv()


class OtelConfig:
    # Tracing
    OTEL_TRACING_ENABLED = os.getenv("OTEL_TRACING_ENABLED", "false").lower() == "true"
    OTEL_TRACING_EXPORTER = os.getenv("OTEL_TRACING_EXPORTER", "otlp")
    OTEL_TRACING_ENDPOINT = os.getenv("OTEL_TRACING_ENDPOINT", "http://localhost:4317")

    # Metrics
    OTEL_METRICS_ENABLED = os.getenv("OTEL_METRICS_ENABLED", "false").lower() == "true"
    OTEL_METRICS_EXPORTER = os.getenv("OTEL_METRICS_EXPORTER", "prometheus")
    OTEL_METRICS_PORT = int(os.getenv("OTEL_METRICS_PORT", "9464"))

    # Logging
    OTEL_LOG_FORMAT = os.getenv("OTEL_LOG_FORMAT", "text")
    OTEL_LOG_LEVEL = os.getenv("OTEL_LOG_LEVEL", os.getenv("LOG_LEVEL", "INFO"))
    OTEL_LOG_FILE_ENABLED = os.getenv("OTEL_LOG_FILE_ENABLED", "false").lower() == "true"
    OTEL_LOG_FILE_PATH = os.getenv("OTEL_LOG_FILE_PATH", "./logs/service.log")

    # Service identity
    OTEL_SERVICE_NAME = os.getenv("OTEL_SERVICE_NAME", "unknown-service")
