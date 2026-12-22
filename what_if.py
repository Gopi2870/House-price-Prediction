"""What-if simulation helpers for house feature adjustments."""

from typing import Any, Dict

from validation import ValidationError, parse_house_features


def simulate_feature_change(
    base_features: Dict[str, Any], field: str, delta: float
) -> Dict[str, Any]:
    """Return a new feature dict with `field` adjusted by `delta`, validated."""
    if not isinstance(base_features, dict):
        raise ValidationError("base_features must be a dict.")
    if field not in base_features:
        raise ValidationError(f"Unknown or missing field: {field}")

    updated = dict(base_features)
    updated[field] = float(updated[field]) + float(delta)
    parse_house_features(updated)
    return updated
