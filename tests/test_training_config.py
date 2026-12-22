import unittest

from training_config import (
    DEFAULT_RANDOM_STATE,
    DEFAULT_TEST_SIZE,
    TARGET_COLUMN,
    TRAINING_FEATURES,
    validate_training_config,
)


class TestTrainingConfig(unittest.TestCase):
    def test_training_features_and_target(self):
        self.assertEqual(len(TRAINING_FEATURES), 6)
        self.assertEqual(TARGET_COLUMN, "SalePrice")

    def test_validate_training_config_accepts_defaults(self):
        validate_training_config(DEFAULT_TEST_SIZE, DEFAULT_RANDOM_STATE)

    def test_validate_training_config_rejects_invalid_test_size(self):
        with self.assertRaises(ValueError):
            validate_training_config(1.5, 42)

    def test_validate_training_config_rejects_negative_random_state(self):
        with self.assertRaises(ValueError):
            validate_training_config(0.2, -1)


if __name__ == "__main__":
    unittest.main()
