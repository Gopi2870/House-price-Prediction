import unittest

from validation import (
    ValidationError,
    get_feature_bounds,
    get_feature_names,
    get_feature_schema,
    is_valid_house_payload,
    parse_house_batch,
    parse_house_features,
    sanitize_house_payload,
)


class TestParseHouseFeatures(unittest.TestCase):
    def setUp(self):
        self.valid_payload = {
            "OverallQual": 7,
            "GrLivArea": 1800,
            "GarageCars": 2,
            "GarageArea": 500,
            "TotalBsmtSF": 900,
            "YearBuilt": 2005,
        }

    def test_valid_payload_returns_ordered_floats(self):
        result = parse_house_features(self.valid_payload)
        self.assertEqual(result, [7.0, 1800.0, 2.0, 500.0, 900.0, 2005.0])

    def test_missing_field_raises(self):
        payload = dict(self.valid_payload)
        del payload["GrLivArea"]
        with self.assertRaises(ValidationError) as ctx:
            parse_house_features(payload)
        self.assertIn("GrLivArea", str(ctx.exception))

    def test_non_numeric_field_raises(self):
        payload = dict(self.valid_payload)
        payload["OverallQual"] = "high"
        with self.assertRaises(ValidationError) as ctx:
            parse_house_features(payload)
        self.assertIn("OverallQual", str(ctx.exception))

    def test_out_of_range_field_raises(self):
        payload = dict(self.valid_payload)
        payload["YearBuilt"] = 1700
        with self.assertRaises(ValidationError) as ctx:
            parse_house_features(payload)
        self.assertIn("YearBuilt", str(ctx.exception))

    def test_non_dict_payload_raises(self):
        with self.assertRaises(ValidationError):
            parse_house_features(["not", "a", "dict"])

    def test_get_feature_schema_returns_all_six_features(self):
        schema = get_feature_schema()
        self.assertEqual(len(schema), 6)
        self.assertEqual(schema[0]["name"], "OverallQual")
        self.assertEqual(schema[0]["min"], 1.0)
        self.assertEqual(schema[0]["max"], 10.0)

    def test_sanitize_house_payload_strips_whitespace(self):
        raw = {" OverallQual ": " 7 ", "GrLivArea": "1800"}
        self.assertEqual(
            sanitize_house_payload(raw),
            {"OverallQual": "7", "GrLivArea": "1800"},
        )

    def test_parse_house_batch_valid_and_empty(self):
        rows = parse_house_batch([self.valid_payload])
        self.assertEqual(len(rows), 1)
        with self.assertRaises(ValidationError):
            parse_house_batch([])

    def test_get_feature_names(self):
        self.assertEqual(
            get_feature_names(),
            ["OverallQual", "GrLivArea", "GarageCars", "GarageArea", "TotalBsmtSF", "YearBuilt"],
        )

    def test_get_feature_bounds(self):
        self.assertEqual(get_feature_bounds("OverallQual"), (1.0, 10.0))
        with self.assertRaises(ValidationError):
            get_feature_bounds("UnknownField")

    def test_is_valid_house_payload(self):
        self.assertTrue(is_valid_house_payload(self.valid_payload))
        self.assertFalse(is_valid_house_payload({}))


if __name__ == "__main__":
    unittest.main()
