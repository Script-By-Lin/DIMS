"""Centralized JSON structured logger for all application layers."""

import logging
import json
import sys
from datetime import datetime, timezone
from typing import Any, Optional

from backend.core.config import settings


class JSONFormatter(logging.Formatter):
    """Custom JSON formatter for structured logging."""

    def format(self, record: logging.LogRecord) -> str:
        """Format log record as JSON.

        Args:
            record: The log record to format.

        Returns:
            JSON-formatted log string.
        """
        log_entry: dict[str, Any] = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        # Include extra fields if present
        if hasattr(record, "request_id"):
            log_entry["request_id"] = record.request_id
        if hasattr(record, "user_id"):
            log_entry["user_id"] = record.user_id
        if hasattr(record, "method"):
            log_entry["method"] = record.method
        if hasattr(record, "url"):
            log_entry["url"] = record.url
        if hasattr(record, "status_code"):
            log_entry["status_code"] = record.status_code
        if hasattr(record, "duration_ms"):
            log_entry["duration_ms"] = record.duration_ms
        if hasattr(record, "integration"):
            log_entry["integration"] = record.integration
        if hasattr(record, "mcp_tool"):
            log_entry["mcp_tool"] = record.mcp_tool

        if record.exc_info and record.exc_info[1]:
            log_entry["exception"] = {
                "type": type(record.exc_info[1]).__name__,
                "message": str(record.exc_info[1]),
            }

        return json.dumps(log_entry, default=str)


def setup_logger(name: str = "inventory_management") -> logging.Logger:
    """Create and configure a structured JSON logger.

    Args:
        name: The logger name.

    Returns:
        Configured logging.Logger instance.
    """
    _logger = logging.getLogger(name)
    _logger.setLevel(logging.DEBUG if settings.APP_DEBUG else logging.INFO)

    # Prevent duplicate handlers
    if not _logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(JSONFormatter())
        _logger.addHandler(handler)

    _logger.propagate = False
    return _logger


logger = setup_logger()


def log_api_request(
    method: str,
    url: str,
    status_code: int,
    duration_ms: float,
    request_id: Optional[str] = None,
    user_id: Optional[int] = None,
) -> None:
    """Log an API request with structured context.

    Args:
        method: HTTP method.
        url: Request URL path.
        status_code: Response status code.
        duration_ms: Request duration in milliseconds.
        request_id: Optional request correlation ID.
        user_id: Optional authenticated user ID.
    """
    logger.info(
        "API Request: %s %s -> %d (%.2fms)",
        method,
        url,
        status_code,
        duration_ms,
        extra={
            "method": method,
            "url": url,
            "status_code": status_code,
            "duration_ms": duration_ms,
            "request_id": request_id or "",
            "user_id": user_id,
        },
    )


def log_external_api_error(
    integration: str,
    error: Exception,
    context: Optional[dict] = None,
) -> None:
    """Log an external API failure.

    Args:
        integration: Name of the external integration.
        error: The exception that occurred.
        context: Optional additional context.
    """
    logger.error(
        "External API failure in %s: %s",
        integration,
        str(error),
        extra={"integration": integration},
        exc_info=True,
    )


def log_mcp_communication(
    tool: str,
    direction: str,
    payload: Optional[dict] = None,
    error: Optional[str] = None,
) -> None:
    """Log MCP server communication.

    Args:
        tool: The MCP tool name.
        direction: 'request' or 'response'.
        payload: Optional payload data.
        error: Optional error message.
    """
    level = logging.ERROR if error else logging.INFO
    logger.log(
        level,
        "MCP %s for tool '%s': %s",
        direction,
        tool,
        error or "success",
        extra={"mcp_tool": tool},
    )
