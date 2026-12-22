import unittest

from pricing import DEFAULT_PRICE_MULTIPLIER, compute_price, format_price_text


class TestPricing(unittest.TestCase):
    def test_compute_price_uses_default_multiplier(self):
        self.assertEqual(compute_price(1000), 1000.0 * DEFAULT_PRICE_MULTIPLIER)

    def test_compute_price_custom_multiplier(self):
        self.assertEqual(compute_price(250.5, multiplier=2.0), 501.0)

    def test_format_price_text_formats_with_commas_and_two_decimals(self):
        self.assertEqual(
            format_price_text(1234567.8),
            "Estimated House Price 1,234,567.80",
        )


if __name__ == "__main__":
    unittest.main()
