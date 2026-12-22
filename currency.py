"""Currency conversion helpers for house price estimates."""

from typing import Dict, List

EXCHANGE_RATES: Dict[str, float] = {
    "USD": 1.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "INR": 83.5,
}


def get_supported_currencies() -> List[str]:
    """Return sorted list of supported currency codes."""
    return sorted(EXCHANGE_RATES.keys())


def convert_price(amount_usd: float, currency: str = "USD") -> float:
    """Convert a USD price amount into the requested currency."""
    code = currency.strip().upper()
    if code not in EXCHANGE_RATES:
        raise ValueError(f"Unsupported currency: {currency}")
    return round(float(amount_usd) * EXCHANGE_RATES[code], 2)
