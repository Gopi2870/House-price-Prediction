import os
import unittest
from unittest.mock import patch

from config import AppConfig


class TestAppConfig(unittest.TestCase):
    def test_from_env_defaults(self):
        with patch.dict(os.environ, {}, clear=True):
            cfg = AppConfig.from_env()
            self.assertEqual(cfg.port, 5000)
            self.assertTrue(cfg.debug)
            self.assertEqual(cfg.price_multiplier, 80.0)

    def test_from_env_custom_values(self):
        with patch.dict(
            os.environ,
            {"PORT": "8080", "DEBUG": "false", "PRICE_MULTIPLIER": "100.5"},
            clear=True,
        ):
            cfg = AppConfig.from_env()
            self.assertEqual(cfg.port, 8080)
            self.assertFalse(cfg.debug)
            self.assertEqual(cfg.price_multiplier, 100.5)


if __name__ == "__main__":
    unittest.main()
