import unittest

from pricing import (
    DEFAULT_PRICE_MULTIPLIER,
    apply_price_adjustment,
    clamp_price,
    compute_price,
    compute_price_per_sqft,
    estimate_annual_property_tax,
    estimate_price_range,
    format_price_text,
    midpoint_price,
    percentage_difference,
    round_to_nearest_thousand,
)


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

    def test_estimate_price_range_default_margin(self):
        self.assertEqual(
            estimate_price_range(1000.0),
            {"low": 900.0, "high": 1100.0},
        )

    def test_estimate_price_range_invalid_margin_raises(self):
        with self.assertRaises(ValueError):
            estimate_price_range(1000.0, margin_pct=1.2)

    def test_compute_price_per_sqft(self):
        self.assertEqual(compute_price_per_sqft(300000.0, 1500.0), 200.0)
        with self.assertRaises(ValueError):
            compute_price_per_sqft(300000.0, 0.0)

    def test_apply_price_adjustment(self):
        self.assertEqual(apply_price_adjustment(1000.0, -0.10), 900.0)
        self.assertEqual(apply_price_adjustment(1000.0, 0.05), 1050.0)

    def test_midpoint_price(self):
        self.assertEqual(midpoint_price(900.0, 1100.0), 1000.0)

    def test_round_to_nearest_thousand(self):
        self.assertEqual(round_to_nearest_thousand(245600.0), 246000.0)

    def test_clamp_price(self):
        self.assertEqual(clamp_price(-500.0, min_price=0.0), 0.0)
        self.assertEqual(clamp_price(1500.0, min_price=0.0), 1500.0)

    def test_percentage_difference(self):
        self.assertEqual(percentage_difference(100.0, 125.0), 25.0)
        with self.assertRaises(ValueError):
            percentage_difference(0.0, 100.0)

    def test_estimate_annual_property_tax(self):
        self.assertEqual(estimate_annual_property_tax(500000.0, 0.012), 6000.0)


if __name__ == "__main__":
    unittest.main()
