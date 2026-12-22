"""Structured logging configuration for the House Price Prediction app."""

import logging
from typing import Optional


def get_logger(name: str = "house_price_app", level: Optional[int] = None) -> logging.Logger:
    """Return a configured logger with a consistent stream handler format."""
    logger = logging.getLogger(name)
    if level is not None:
        logger.setLevel(level)
    elif logger.level == logging.NOTSET:
        logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
