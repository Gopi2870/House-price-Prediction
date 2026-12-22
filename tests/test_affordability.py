import unittest

from affordability import estimate_monthly_mortgage


class TestAffordability(unittest.TestCase):
    def test_estimate_monthly_mortgage_standard_terms(self):
        result = estimate_monthly_mortgage(500000.0, down_payment_pct=0.2, annual_rate=0.06, years=30)
        self.assertEqual(result["principal"], 400000.0)
        self.assertAlmostEqual(result["monthly_payment"], 2398.20, places=2)

    def test_estimate_monthly_mortgage_zero_interest(self):
        result = estimate_monthly_mortgage(120000.0, down_payment_pct=0.0, annual_rate=0.0, years=10)
        self.assertEqual(result["monthly_payment"], 1000.0)

    def test_estimate_monthly_mortgage_invalid_price_raises(self):
        with self.assertRaises(ValueError):
            estimate_monthly_mortgage(-100.0)


if __name__ == "__main__":
    unittest.main()
