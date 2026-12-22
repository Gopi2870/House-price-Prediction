"""Configuration constants and validation for model training."""

from typing import List

TRAINING_FEATURES: List[str] = [
    "Overall Qual",
    "Gr Liv Area",
    "Garage Cars",
    "Garage Area",
    "Total Bsmt SF",
    "Year Built",
]
TARGET_COLUMN = "SalePrice"
DEFAULT_TEST_SIZE = 0.2
DEFAULT_RANDOM_STATE = 42


def validate_training_config(test_size: float, random_state: int) -> None:
    """Validate train/test split parameters."""
    if not (0.0 < float(test_size) < 1.0):
        raise ValueError("test_size must be between 0 and 1 (exclusive).")
    if int(random_state) < 0:
        raise ValueError("random_state must be non-negative.")
