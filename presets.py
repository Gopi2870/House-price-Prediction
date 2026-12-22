"""Standard house configuration presets for quick predictions."""

from typing import Any, Dict, List, Optional

PRESETS: List[Dict[str, Any]] = [
    {
        "id": "starter",
        "name": "Starter",
        "features": {
            "OverallQual": 5,
            "GrLivArea": 1100,
            "GarageCars": 1,
            "GarageArea": 280,
            "TotalBsmtSF": 600,
            "YearBuilt": 1975,
        },
    },
    {
        "id": "family",
        "name": "Family",
        "features": {
            "OverallQual": 7,
            "GrLivArea": 2100,
            "GarageCars": 2,
            "GarageArea": 520,
            "TotalBsmtSF": 1050,
            "YearBuilt": 2005,
        },
    },
    {
        "id": "luxury",
        "name": "Luxury Villa",
        "features": {
            "OverallQual": 9,
            "GrLivArea": 3800,
            "GarageCars": 3,
            "GarageArea": 880,
            "TotalBsmtSF": 1800,
            "YearBuilt": 2020,
        },
    },
]


def get_presets() -> List[Dict[str, Any]]:
    """Return a copy of the available house presets."""
    return [dict(item, features=dict(item["features"])) for item in PRESETS]


def get_preset_by_id(preset_id: str) -> Optional[Dict[str, Any]]:
    """Return a single preset matching `preset_id`, or None if not found."""
    for item in PRESETS:
        if item["id"] == preset_id:
            return dict(item, features=dict(item["features"]))
    return None


def filter_presets_by_min_quality(min_qual: int) -> List[Dict[str, Any]]:
    """Return presets whose OverallQual is at least `min_qual`."""
    return [
        dict(item, features=dict(item["features"]))
        for item in PRESETS
        if item["features"]["OverallQual"] >= int(min_qual)
    ]


def list_preset_ids() -> List[str]:
    """Return the list of available preset IDs."""
    return [item["id"] for item in PRESETS]


def get_preset_names() -> List[str]:
    """Return the display names of available presets."""
    return [item["name"] for item in PRESETS]


def count_presets() -> int:
    """Return the number of configured house presets."""
    return len(PRESETS)
