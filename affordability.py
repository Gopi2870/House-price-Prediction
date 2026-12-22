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


def check_dti_ratio(
    monthly_payment: float, monthly_income: float, max_dti: float = 0.36
) -> Dict[str, object]:
    """Evaluate debt-to-income ratio against a maximum threshold."""
    if monthly_income <= 0:
        raise ValueError("monthly_income must be positive.")
    dti = float(monthly_payment) / float(monthly_income)
    return {
        "dti_ratio": round(dti, 4),
        "affordable": dti <= float(max_dti),
    }


def compute_down_payment(price: float, down_payment_pct: float = 0.20) -> float:
    """Compute the required down payment amount."""
    if price <= 0:
        raise ValueError("price must be positive.")
    if not (0.0 <= down_payment_pct < 1.0):
        raise ValueError("down_payment_pct must be in [0, 1).")
    return round(float(price) * float(down_payment_pct), 2)


def compute_annual_mortgage(monthly_payment: float) -> float:
    """Compute annual mortgage cost from monthly payment."""
    if monthly_payment < 0:
        raise ValueError("monthly_payment must be non-negative.")
    return round(float(monthly_payment) * 12.0, 2)


def compute_loan_amount(price: float, down_payment_pct: float = 0.20) -> float:
    """Compute loan principal after subtracting the down payment."""
    down = compute_down_payment(price, down_payment_pct)
    return round(float(price) - down, 2)


def compute_total_interest(monthly_payment: float, years: int, principal: float) -> float:
    """Compute total interest paid over the life of the loan."""
    total_paid = float(monthly_payment) * int(years) * 12
    return round(max(0.0, total_paid - float(principal)), 2)


def compute_ltv_ratio(loan_amount: float, property_price: float) -> float:
    """Compute loan-to-value ratio for a positive property price."""
    if property_price <= 0:
        raise ValueError("property_price must be positive.")
    return round(float(loan_amount) / float(property_price), 4)


def affordability_summary(price: float, monthly_income: float) -> Dict[str, object]:
    """Return combined mortgage and DTI affordability summary."""
    mortgage = estimate_monthly_mortgage(price)
    dti = check_dti_ratio(mortgage["monthly_payment"], monthly_income)
    return {
        "principal": mortgage["principal"],
        "monthly_payment": mortgage["monthly_payment"],
        "dti_ratio": dti["dti_ratio"],
        "affordable": dti["affordable"],
    }
