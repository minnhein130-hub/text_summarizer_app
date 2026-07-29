"""FastAPI dependency injection helpers."""

import logging
from typing import Any


def get_app_logger(name: str | None = None) -> Any:
    """Return a configured application logger."""
    return logging.getLogger(name or __name__)
