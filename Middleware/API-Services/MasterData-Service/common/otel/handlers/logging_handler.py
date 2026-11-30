import logging
import json
import sys
import os
from logging.handlers import RotatingFileHandler
from common.otel.handlers.interface import OtelLoggingHandler
from common.otel.otel_dtos import OtelLogCtx
from common.otel.otel_config import OtelConfig
from common.constants.runtime_constants import RuntimeConstants


class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_entry = {
            "timestamp": self.formatTime(record, self.datefmt),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "service": OtelConfig.OTEL_SERVICE_NAME,
        }
        if hasattr(record, "otel_extra") and record.otel_extra:
            log_entry.update(record.otel_extra)
        if record.exc_info and record.exc_info[1]:
            log_entry["exception"] = self.formatException(record.exc_info)
        return json.dumps(log_entry)


class TextFormatter(logging.Formatter):
    def __init__(self):
        super().__init__(
            fmt="[%(asctime)s] %(levelname)s [%(name)s] %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )


_logging_initialized = False


def init_logging():
    global _logging_initialized
    if _logging_initialized:
        return
    _logging_initialized = True

    root = logging.getLogger()
    root.setLevel(getattr(logging, OtelConfig.OTEL_LOG_LEVEL, logging.INFO))

    # Remove existing handlers
    root.handlers.clear()

    # Console handler
    console = logging.StreamHandler(sys.stdout)
    if OtelConfig.OTEL_LOG_FORMAT == "json":
        console.setFormatter(JsonFormatter())
    else:
        console.setFormatter(TextFormatter())
    root.addHandler(console)

    # File handler (optional)
    if OtelConfig.OTEL_LOG_FILE_ENABLED:
        log_dir = os.path.dirname(OtelConfig.OTEL_LOG_FILE_PATH)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir, exist_ok=True)
        file_handler = RotatingFileHandler(
            OtelConfig.OTEL_LOG_FILE_PATH,
            maxBytes=10_000_000,
            backupCount=5,
        )
        file_handler.setFormatter(JsonFormatter())
        root.addHandler(file_handler)


class StructuredLoggingHandler(OtelLoggingHandler):

    def __init__(self):
        init_logging()

    def log(self, ctx: OtelLogCtx) -> int:
        try:
            otel_logger = logging.getLogger(f"{ctx.aspect}.{ctx.layer}")
            level = getattr(logging, ctx.level.upper(), logging.INFO)
            extra_dict = {
                "service": ctx.service_name,
                "aspect": ctx.aspect,
                "layer": ctx.layer,
                "operation": ctx.operation,
                **ctx.extra,
            }
            record = otel_logger.makeRecord(
                name=otel_logger.name,
                level=level,
                fn="",
                lno=0,
                msg=ctx.message,
                args=(),
                exc_info=None,
            )
            record.otel_extra = extra_dict
            otel_logger.handle(record)
            return RuntimeConstants.SUCCESS
        except Exception:
            return RuntimeConstants.SUCCESS
