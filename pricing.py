"""Price calculation and formatting helpers."""

DEFAULT_PRICE_MULTIPLIER = 80.0


def compute_price(raw_prediction: float, multiplier: float = DEFAULT_PRICE_MULTIPLIER) -> float:
    """Scale raw model output to the displayed house price."""
    return float(raw_prediction) * float(multiplier)


def format_price_text(price: float) -> str:
    """Format a numeric house price for UI and API responses."""
    return f"Estimated House Price {float(price):,.2f}"


def estimate_price_range(price: float, margin_pct: float = 0.10) -> dict:
    """Return low and high price bounds around an estimated price."""
    if margin_pct < 0 or margin_pct >= 1:
        raise ValueError("margin_pct must be between 0 and 1.")
    numeric_price = float(price)
    return {
        "low": round(numeric_price * (1.0 - margin_pct), 2),
        "high": round(numeric_price * (1.0 + margin_pct), 2),
    }


def compute_price_per_sqft(price: float, living_area: float) -> float:
    """Compute price per square foot for positive living area."""
    if living_area <= 0:
        raise ValueError("living_area must be positive.")
    return round(float(price) / float(living_area), 2)


def apply_price_adjustment(price: float, adjustment_pct: float) -> float:
    """Apply a percentage adjustment (e.g. -0.05 for 5% discount) to price."""
    if adjustment_pct <= -1.0:
        raise ValueError("adjustment_pct must be greater than -1.0.")
    return round(float(price) * (1.0 + float(adjustment_pct)), 2)


def midpoint_price(low: float, high: float) -> float:
    """Return the midpoint between low and high price bounds."""
    return round((float(low) + float(high)) / 2.0, 2)


def round_to_nearest_thousand(price: float) -> float:
    """Round a price estimate to the nearest thousand."""
    return round(float(price), -3)


def clamp_price(price: float, min_price: float = 0.0) -> float:
    """Ensure a predicted price is not below `min_price`."""
    return max(float(min_price), float(price))


def percentage_difference(price_a: float, price_b: float) -> float:
    """Return percentage difference between price_b and price_a relative to price_a."""
    if float(price_a) == 0.0:
        raise ValueError("price_a must be non-zero.")
    return round(((float(price_b) - float(price_a)) / float(price_a)) * 100.0, 2)


def estimate_annual_property_tax(price: float, tax_rate: float = 0.012) -> float:
    """Estimate annual property tax for a given property price."""
    if tax_rate < 0:
        raise ValueError("tax_rate must be non-negative.")
    return round(float(price) * float(tax_rate), 2)
