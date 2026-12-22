import unittest

from affordability import (
    affordability_summary,
    check_dti_ratio,
    compute_annual_mortgage,
    compute_down_payment,
    compute_loan_amount,
    compute_ltv_ratio,
    compute_total_interest,
    estimate_monthly_mortgage,
)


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

    def test_check_dti_ratio(self):
        self.assertEqual(
            check_dti_ratio(1500.0, 5000.0),
            {"dti_ratio": 0.3, "affordable": True},
        )
        self.assertFalse(check_dti_ratio(2500.0, 5000.0)["affordable"])

    def test_compute_down_payment(self):
        self.assertEqual(compute_down_payment(500000.0, 0.20), 100000.0)
        with self.assertRaises(ValueError):
            compute_down_payment(0.0)

    def test_compute_annual_mortgage(self):
        self.assertEqual(compute_annual_mortgage(2000.0), 24000.0)
        with self.assertRaises(ValueError):
            compute_annual_mortgage(-10.0)

    def test_compute_loan_amount(self):
        self.assertEqual(compute_loan_amount(500000.0, 0.20), 400000.0)

    def test_compute_total_interest(self):
        self.assertEqual(compute_total_interest(1000.0, 10, 120000.0), 0.0)
        self.assertEqual(compute_total_interest(1500.0, 10, 120000.0), 60000.0)

    def test_compute_ltv_ratio(self):
        self.assertEqual(compute_ltv_ratio(400000.0, 500000.0), 0.8)
        with self.assertRaises(ValueError):
            compute_ltv_ratio(400000.0, 0.0)

    def test_affordability_summary(self):
        summary = affordability_summary(300000.0, 8000.0)
        self.assertIn("monthly_payment", summary)
        self.assertTrue(summary["affordable"])


if __name__ == "__main__":
    unittest.main()
