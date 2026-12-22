"""What-if simulation helpers for house feature adjustments."""

from typing import Any, Dict, List, Tuple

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


def simulate_scenarios(
    base_features: Dict[str, Any], scenarios: List[Tuple[str, float]]
) -> List[Dict[str, Any]]:
    """Apply a list of (field, delta) adjustments independently to base_features."""
    return [simulate_feature_change(base_features, field, delta) for field, delta in scenarios]


def reset_field(
    features: Dict[str, Any], reference_features: Dict[str, Any], field: str
) -> Dict[str, Any]:
    """Return a copy of `features` with `field` restored from `reference_features`."""
    if field not in reference_features:
        raise ValidationError(f"Unknown or missing field: {field}")
    updated = dict(features)
    updated[field] = reference_features[field]
    return updated
