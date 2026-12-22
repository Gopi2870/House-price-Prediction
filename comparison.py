"""Comparison summary helpers for multiple house price predictions."""

from typing import Any, Dict, List


def summarize_price_comparison(prices: List[float]) -> Dict[str, Any]:
    """Return min, max, average, and per-item delta from average for a list of prices."""
    if not prices:
        raise ValueError("prices must not be empty.")

    numeric_prices = [float(p) for p in prices]
    min_price = min(numeric_prices)
    max_price = max(numeric_prices)
    avg_price = sum(numeric_prices) / len(numeric_prices)

    return {
        "count": len(numeric_prices),
        "min_price": min_price,
        "max_price": max_price,
        "average_price": avg_price,
        "deltas_from_average": [p - avg_price for p in numeric_prices],
    }
