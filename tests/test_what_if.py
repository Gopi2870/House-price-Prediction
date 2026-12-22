import unittest

from validation import ValidationError
from what_if import reset_field, simulate_feature_change, simulate_scenarios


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

    def test_simulate_scenarios_applies_each_independently(self):
        results = simulate_scenarios(self.base, [("GrLivArea", 100), ("GarageCars", 1)])
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]["GrLivArea"], 1900.0)
        self.assertEqual(results[1]["GarageCars"], 3.0)

    def test_reset_field_restores_reference_value(self):
        modified = simulate_feature_change(self.base, "GrLivArea", 200)
        restored = reset_field(modified, self.base, "GrLivArea")
        self.assertEqual(restored["GrLivArea"], 1800)


if __name__ == "__main__":
    unittest.main()
