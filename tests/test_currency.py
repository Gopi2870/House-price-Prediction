import unittest

from currency import (
    convert_price,
    convert_price_list,
    convert_to_usd,
    format_converted_price,
    format_with_symbol,
    get_currency_symbol,
    get_exchange_rate,
    get_supported_currencies,
    is_supported_currency,
)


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

    def test_convert_to_usd(self):
        self.assertEqual(convert_to_usd(920.0, "EUR"), 1000.0)
        with self.assertRaises(ValueError):
            convert_to_usd(100.0, "XYZ")

    def test_get_exchange_rate(self):
        self.assertEqual(get_exchange_rate("usd"), 1.0)
        with self.assertRaises(ValueError):
            get_exchange_rate("XYZ")

    def test_convert_price_list(self):
        self.assertEqual(convert_price_list([100.0, 200.0], "EUR"), [92.0, 184.0])

    def test_get_currency_symbol(self):
        self.assertEqual(get_currency_symbol("usd"), "$")
        self.assertEqual(get_currency_symbol("EUR"), "€")

    def test_is_supported_currency(self):
        self.assertTrue(is_supported_currency("inr"))
        self.assertFalse(is_supported_currency("XYZ"))

    def test_format_with_symbol(self):
        self.assertEqual(format_with_symbol(1000.0, "USD"), "$1,000.00")
        self.assertEqual(format_with_symbol(1000.0, "EUR"), "€920.00")


if __name__ == "__main__":
    unittest.main()
