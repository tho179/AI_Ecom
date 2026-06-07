"""
Structured JSON logging configuration.

Call ``setup_logging`` once at application startup to wire up a
JSON formatter for the root logger and quiet down noisy third-party
loggers (uvicorn, sqlalchemy).
"""

from __future__ import annotations

import json
import logging
import sys
from datetime import datetime, timezone
from typing import override


class JSONFormatter(logging.Formatter):
    """Emit each log record as a single-line JSON object."""

    @override
    def format(self, record: logging.LogRecord) -> str:
        log_entry: dict[str, object] = {
            "timestamp": datetime.now(tz=timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        if record.exc_info and record.exc_info[1] is not None:
            log_entry["exception"] = self.formatException(record.exc_info)

        if hasattr(record, "extra_data"):
            log_entry["extra"] = record.extra_data  # type: ignore[attr-defined]

        return json.dumps(log_entry, default=str)


def setup_logging(log_level: str = "INFO") -> None:
    """Configure structured JSON logging for the application.

    Parameters
    ----------
    log_level:
        Root log level (e.g. ``"DEBUG"``, ``"INFO"``, ``"WARNING"``).
    """
    numeric_level = getattr(logging, log_level.upper(), logging.INFO)

    # ── Root logger ──────────────────────────────────────────────
    root_logger = logging.getLogger()
    root_logger.setLevel(numeric_level)

    # Remove any pre-existing handlers to avoid duplicate output
    root_logger.handlers.clear()

    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(numeric_level)
    handler.setFormatter(JSONFormatter())
    root_logger.addHandler(handler)

    # ── Uvicorn loggers ──────────────────────────────────────────
    for uvicorn_logger_name in ("uvicorn", "uvicorn.error", "uvicorn.access"):
        uv_logger = logging.getLogger(uvicorn_logger_name)
        uv_logger.handlers.clear()
        uv_logger.addHandler(handler)
        uv_logger.setLevel(numeric_level)
        uv_logger.propagate = False

    # ── SQLAlchemy – keep at WARNING to reduce noise ─────────────
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
    logging.getLogger("sqlalchemy.pool").setLevel(logging.WARNING)

    root_logger.info(
        "Logging configured",
        extra={"extra_data": {"log_level": log_level}},
    )
