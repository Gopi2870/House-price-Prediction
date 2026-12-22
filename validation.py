"""Input validation helpers for house price prediction features."""

from typing import Any, Dict, List, Tuple

FEATURE_SPECS: List[Tuple[str, float, float]] = [
    ("OverallQual", 1.0, 10.0),
    ("GrLivArea", 400.0, 10000.0),
    ("GarageCars", 0.0, 6.0),
    ("GarageArea", 0.0, 2500.0),
    ("TotalBsmtSF", 0.0, 6000.0),
    ("YearBuilt", 1850.0, 2030.0),
]


class ValidationError(ValueError):
    """Raised when house feature input is missing, non-numeric, or out of range."""


def parse_house_features(payload: Dict[str, Any]) -> List[float]:
    """Validate and extract the 6 ordered house features from a dict-like payload."""
    if not isinstance(payload, dict):
        raise ValidationError("Request payload must be a JSON object.")

    values: List[float] = []
    for name, min_val, max_val in FEATURE_SPECS:
        if name not in payload or payload[name] in (None, ""):
            raise ValidationError(f"Missing required field: {name}")
        try:
            val = float(payload[name])
        except (TypeError, ValueError) as exc:
            raise ValidationError(f"Field '{name}' must be a number.") from exc
        if val < min_val or val > max_val:
            raise ValidationError(
                f"Field '{name}' must be between {min_val:g} and {max_val:g}."
            )
        values.append(val)

    return values


def get_feature_schema() -> List[Dict[str, Any]]:
    """Return metadata for each expected house feature."""
    return [
        {"name": name, "min": min_val, "max": max_val}
        for name, min_val, max_val in FEATURE_SPECS
    ]


def sanitize_house_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Strip whitespace from keys and string values in a house payload."""
    if not isinstance(payload, dict):
        raise ValidationError("Request payload must be a JSON object.")
    cleaned: Dict[str, Any] = {}
    for key, val in payload.items():
        clean_key = key.strip() if isinstance(key, str) else key
        clean_val = val.strip() if isinstance(val, str) else val
        cleaned[clean_key] = clean_val
    return cleaned


def parse_house_batch(items: Any) -> List[List[float]]:
    """Validate a non-empty list of house feature dicts."""
    if not isinstance(items, list) or not items:
        raise ValidationError("items must be a non-empty list.")
    parsed: List[List[float]] = []
    for idx, item in enumerate(items):
        try:
            parsed.append(parse_house_features(item))
        except ValidationError as exc:
            raise ValidationError(f"Item {idx}: {exc}") from exc
    return parsed


def get_feature_names() -> List[str]:
    """Return the ordered list of expected house feature names."""
    return [name for name, _, _ in FEATURE_SPECS]


def get_feature_bounds(feature_name: str) -> Tuple[float, float]:
    """Return (min, max) bounds for a given feature name."""
    for name, min_val, max_val in FEATURE_SPECS:
        if name == feature_name:
            return (min_val, max_val)
    raise ValidationError(f"Unknown feature: {feature_name}")


def is_valid_house_payload(payload: Any) -> bool:
    """Return True if `payload` passes parse_house_features without raising."""
    try:
        parse_house_features(payload)
        return True
    except ValidationError:
        return False
