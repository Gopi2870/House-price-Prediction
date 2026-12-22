import unittest

from feature_importance import extract_feature_importance


class TestFeatureImportance(unittest.TestCase):
    def test_extract_feature_importance_sorts_descending(self):
        result = extract_feature_importance(
            [10.0, -50.0, 25.0],
            ["OverallQual", "GrLivArea", "GarageCars"],
        )
        self.assertEqual([r["feature"] for r in result], ["GrLivArea", "GarageCars", "OverallQual"])
        self.assertEqual(result[0]["abs_importance"], 50.0)

    def test_extract_feature_importance_length_mismatch_raises(self):
        with self.assertRaises(ValueError):
            extract_feature_importance([1.0], ["OverallQual", "GrLivArea"])


if __name__ == "__main__":
    unittest.main()
