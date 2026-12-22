"""Comparison summary helpers for multiple house price predictions."""

import statistics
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


def rank_houses_by_price(
    items: List[Dict[str, Any]], prices: List[float], descending: bool = True
) -> List[Dict[str, Any]]:
    """Return items paired with prices, sorted by price."""
    if len(items) != len(prices):
        raise ValueError("items and prices must have the same length.")
    paired = [
        {"index": idx, "features": dict(item), "price": float(price)}
        for idx, (item, price) in enumerate(zip(items, prices))
    ]
    return sorted(paired, key=lambda entry: entry["price"], reverse=descending)


def price_spread(prices: List[float]) -> float:
    """Return the difference between max and min prices."""
    if not prices:
        raise ValueError("prices must not be empty.")
    numeric = [float(p) for p in prices]
    return round(max(numeric) - min(numeric), 2)


def median_price(prices: List[float]) -> float:
    """Return the median of a non-empty list of prices."""
    if not prices:
        raise ValueError("prices must not be empty.")
    return round(float(statistics.median(float(p) for p in prices)), 2)


def top_n_houses(
    items: List[Dict[str, Any]], prices: List[float], n: int = 3
) -> List[Dict[str, Any]]:
    """Return the top `n` highest-priced houses."""
    if n <= 0:
        raise ValueError("n must be positive.")
    return rank_houses_by_price(items, prices, descending=True)[: int(n)]


def bottom_n_houses(
    items: List[Dict[str, Any]], prices: List[float], n: int = 3
) -> List[Dict[str, Any]]:
    """Return the bottom `n` lowest-priced houses."""
    if n <= 0:
        raise ValueError("n must be positive.")
    return rank_houses_by_price(items, prices, descending=False)[: int(n)]


def price_range_percentage(prices: List[float]) -> float:
    """Return price spread as a percentage of the minimum price."""
    if not prices:
        raise ValueError("prices must not be empty.")
    numeric = [float(p) for p in prices]
    min_p = min(numeric)
    if min_p <= 0:
        raise ValueError("minimum price must be positive.")
    return round(((max(numeric) - min_p) / min_p) * 100.0, 2)
