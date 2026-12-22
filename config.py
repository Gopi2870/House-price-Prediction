"""Application configuration loaded from environment variables."""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class AppConfig:
    port: int = 5000
    debug: bool = True
    price_multiplier: float = 80.0

    @classmethod
    def from_env(cls) -> "AppConfig":
        port = int(os.environ.get("PORT", "5000"))
        debug_raw = os.environ.get("DEBUG", "true").strip().lower()
        debug = debug_raw in ("1", "true", "yes", "on")
        price_multiplier = float(os.environ.get("PRICE_MULTIPLIER", "80.0"))
        return cls(port=port, debug=debug, price_multiplier=price_multiplier)
