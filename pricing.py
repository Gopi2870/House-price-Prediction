"""Price calculation and formatting helpers."""

DEFAULT_PRICE_MULTIPLIER = 80.0


def compute_price(raw_prediction: float, multiplier: float = DEFAULT_PRICE_MULTIPLIER) -> float:
    """Scale raw model output to the displayed house price."""
    return float(raw_prediction) * float(multiplier)


def format_price_text(price: float) -> str:
    """Format a numeric house price for UI and API responses."""
    return f"Estimated House Price {float(price):,.2f}"
