"""In-memory ring buffer for recent house price predictions."""

from collections import deque
from typing import Any, Deque, Dict, List


class PredictionHistory:
    """Stores up to `max_items` recent prediction records."""

    def __init__(self, max_items: int = 20) -> None:
        if max_items <= 0:
            raise ValueError("max_items must be positive.")
        self._items: Deque[Dict[str, Any]] = deque(maxlen=max_items)

    def add(self, features: Dict[str, Any], price: float) -> None:
        self._items.appendleft({"features": dict(features), "price": float(price)})

    def recent(self, limit: int = 10) -> List[Dict[str, Any]]:
        return list(self._items)[: max(0, int(limit))]

    def clear(self) -> None:
        self._items.clear()
