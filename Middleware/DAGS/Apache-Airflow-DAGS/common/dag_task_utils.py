"""Utility for non-fatal DAG task execution.

Wraps a callable so that if it raises an exception, the task logs the error
but does NOT mark the entire DAG as failed. The DAG continues to the next task.
"""
import logging
from functools import wraps
from typing import Callable

logger = logging.getLogger(__name__)


def non_fatal_task(func: Callable) -> Callable:
    """Decorator: catch exceptions and log them instead of failing the DAG.

    Returns the function result on success, or None on failure.
    The Airflow task will still show as 'success' so downstream tasks can run.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            logger.error(
                "Task '%s' failed (non-fatal) — %s: %s",
                func.__name__, type(e).__name__, e,
            )
            return None

    return wrapper
