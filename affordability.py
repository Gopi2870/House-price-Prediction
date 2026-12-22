"""Mortgage affordability calculation helpers."""

from typing import Dict


def estimate_monthly_mortgage(
    price: float,
    down_payment_pct: float = 0.20,
    annual_rate: float = 0.065,
    years: int = 30,
) -> Dict[str, float]:
    """Compute loan principal and estimated monthly mortgage payment."""
    if price <= 0:
        raise ValueError("price must be positive.")
    if not (0.0 <= down_payment_pct < 1.0):
        raise ValueError("down_payment_pct must be in [0, 1).")
    if annual_rate < 0:
        raise ValueError("annual_rate must be non-negative.")
    if years <= 0:
        raise ValueError("years must be positive.")

    principal = float(price) * (1.0 - float(down_payment_pct))
    months = int(years) * 12
    monthly_rate = float(annual_rate) / 12.0

    if monthly_rate == 0.0:
        monthly_payment = principal / months
    else:
        factor = (1.0 + monthly_rate) ** months
        monthly_payment = principal * (monthly_rate * factor) / (factor - 1.0)

    return {
        "principal": round(principal, 2),
        "monthly_payment": round(monthly_payment, 2),
    }
