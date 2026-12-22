import logging
import unittest

from logging_config import get_logger


class TestLoggingConfig(unittest.TestCase):
    def test_get_logger_sets_default_info_level_and_handler(self):
        logger = get_logger("test_house_logger_default")
        self.assertEqual(logger.level, logging.INFO)
        self.assertGreaterEqual(len(logger.handlers), 1)

    def test_get_logger_respects_custom_level(self):
        logger = get_logger("test_house_logger_debug", level=logging.DEBUG)
        self.assertEqual(logger.level, logging.DEBUG)


if __name__ == "__main__":
    unittest.main()
