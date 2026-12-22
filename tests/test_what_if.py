import unittest

from validation import ValidationError
from what_if import simulate_feature_change


class TestWhatIf(unittest.TestCase):
    def setUp(self):
        self.base = {
            "OverallQual": 7,
            "GrLivArea": 1800,
            "GarageCars": 2,
            "GarageArea": 500,
            "TotalBsmtSF": 900,
            "YearBuilt": 2005,
        }

    def test_simulate_feature_change_updates_copy(self):
        updated = simulate_feature_change(self.base, "GrLivArea", 200)
        self.assertEqual(updated["GrLivArea"], 2000.0)
        self.assertEqual(self.base["GrLivArea"], 1800)

    def test_simulate_feature_change_out_of_range_raises(self):
        with self.assertRaises(ValidationError):
            simulate_feature_change(self.base, "OverallQual", 10)


if __name__ == "__main__":
    unittest.main()
