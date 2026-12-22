"""Feature importance helpers for linear house price models."""

from typing import Any, Dict, List, Sequence


def extract_feature_importance(
    coefficients: Sequence[float], feature_names: Sequence[str]
) -> List[Dict[str, Any]]:
    """Return features sorted by absolute coefficient magnitude descending."""
    if len(coefficients) != len(feature_names):
        raise ValueError("coefficients and feature_names must have the same length.")

    items = [
        {
            "feature": name,
            "coefficient": float(coef),
            "abs_importance": abs(float(coef)),
        }
        for name, coef in zip(feature_names, coefficients)
    ]
    return sorted(items, key=lambda item: item["abs_importance"], reverse=True)
