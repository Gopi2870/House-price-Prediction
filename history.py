"""In-memory ring buffer for recent house price predictions."""

from collections import deque
from typing import Any, Deque, Dict, List, Optional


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

    def average_predicted_price(self) -> float:
        """Return the average predicted price in history, or 0.0 if empty."""
        if not self._items:
            return 0.0
        return round(sum(item["price"] for item in self._items) / len(self._items), 2)

    def price_bounds(self) -> Dict[str, float]:
        """Return min and max predicted prices in history, or 0.0 if empty."""
        if not self._items:
            return {"min": 0.0, "max": 0.0}
        prices = [item["price"] for item in self._items]
        return {"min": min(prices), "max": max(prices)}

    def count(self) -> int:
        """Return the number of stored prediction records."""
        return len(self._items)

    def latest(self) -> Optional[Dict[str, Any]]:
        """Return the most recent prediction record, or None if empty."""
        return dict(self._items[0]) if self._items else None

    def filter_above_price(self, min_price: float) -> List[Dict[str, Any]]:
        """Return prediction records with price >= min_price."""
        threshold = float(min_price)
        return [dict(item) for item in self._items if item["price"] >= threshold]

    def filter_below_price(self, max_price: float) -> List[Dict[str, Any]]:
        """Return prediction records with price <= max_price."""
        threshold = float(max_price)
        return [dict(item) for item in self._items if item["price"] <= threshold]
