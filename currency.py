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


def format_converted_price(amount_usd: float, currency: str = "USD") -> str:
    """Convert and format a USD price with its currency code."""
    converted = convert_price(amount_usd, currency)
    return f"{currency.strip().upper()} {converted:,.2f}"


def convert_to_usd(amount: float, currency: str = "USD") -> float:
    """Convert an amount in `currency` back into USD."""
    code = currency.strip().upper()
    if code not in EXCHANGE_RATES:
        raise ValueError(f"Unsupported currency: {currency}")
    return round(float(amount) / EXCHANGE_RATES[code], 2)


def get_exchange_rate(currency: str) -> float:
    """Return the exchange rate from USD to `currency`."""
    code = currency.strip().upper()
    if code not in EXCHANGE_RATES:
        raise ValueError(f"Unsupported currency: {currency}")
    return EXCHANGE_RATES[code]


def convert_price_list(amounts_usd: List[float], currency: str = "USD") -> List[float]:
    """Convert a list of USD amounts into the requested currency."""
    return [convert_price(amount, currency) for amount in amounts_usd]


CURRENCY_SYMBOLS: Dict[str, str] = {
    "USD": "$",
    "EUR": "€",
    "GBP": "£",
    "INR": "₹",
}


def get_currency_symbol(currency: str = "USD") -> str:
    """Return the display symbol for a supported currency code."""
    code = currency.strip().upper()
    if code not in CURRENCY_SYMBOLS:
        raise ValueError(f"Unsupported currency: {currency}")
    return CURRENCY_SYMBOLS[code]


def is_supported_currency(currency: str) -> bool:
    """Return True if `currency` is a supported currency code."""
    return isinstance(currency, str) and currency.strip().upper() in EXCHANGE_RATES


def format_with_symbol(amount_usd: float, currency: str = "USD") -> str:
    """Convert a USD amount and format it with its currency symbol."""
    symbol = get_currency_symbol(currency)
    converted = convert_price(amount_usd, currency)
    return f"{symbol}{converted:,.2f}"
