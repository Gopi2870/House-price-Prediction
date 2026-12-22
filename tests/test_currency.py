import unittest

from currency import convert_price, format_converted_price, get_supported_currencies


class TestCurrency(unittest.TestCase):
    def test_get_supported_currencies(self):
        self.assertEqual(get_supported_currencies(), ["EUR", "GBP", "INR", "USD"])

    def test_convert_price_valid_currency(self):
        self.assertEqual(convert_price(1000.0, "EUR"), 920.0)
        self.assertEqual(convert_price(1000.0, "usd"), 1000.0)

    def test_convert_price_unsupported_raises(self):
        with self.assertRaises(ValueError):
            convert_price(1000.0, "XYZ")

    def test_format_converted_price(self):
        self.assertEqual(format_converted_price(1000.0, "eur"), "EUR 920.00")


if __name__ == "__main__":
    unittest.main()
