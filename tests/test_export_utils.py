import json
import unittest

from export_utils import (
    export_history_csv,
    parse_csv_houses,
    predictions_to_csv,
    predictions_to_json,
)


class TestExportUtils(unittest.TestCase):
    def test_predictions_to_csv_outputs_header_and_rows(self):
        items = [
            {
                "OverallQual": 7,
                "GrLivArea": 1800,
                "GarageCars": 2,
                "GarageArea": 500,
                "TotalBsmtSF": 900,
                "YearBuilt": 2005,
            }
        ]
        csv_text = predictions_to_csv(items, [16000000.0])
        lines = csv_text.strip().splitlines()
        self.assertEqual(len(lines), 2)
        self.assertEqual(
            lines[0],
            "OverallQual,GrLivArea,GarageCars,GarageArea,TotalBsmtSF,YearBuilt,EstimatedPrice",
        )
        self.assertEqual(lines[1], "7,1800,2,500,900,2005,16000000.00")

    def test_parse_csv_houses_parses_valid_rows(self):
        csv_text = (
            "OverallQual,GrLivArea,GarageCars,GarageArea,TotalBsmtSF,YearBuilt\n"
            "7,1800,2,500,900,2005\n"
        )
        rows = parse_csv_houses(csv_text)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["OverallQual"], 7.0)
        self.assertEqual(rows[0]["GrLivArea"], 1800.0)

    def test_predictions_to_json_outputs_valid_json(self):
        payload = predictions_to_json([{"OverallQual": 7}], [123456.789])
        data = json.loads(payload)
        self.assertEqual(data["predictions"][0]["estimated_price"], 123456.79)

    def test_export_history_csv(self):
        csv_text = export_history_csv([{"features": {"OverallQual": 7}, "price": 500.0}])
        self.assertIn("EstimatedPrice", csv_text)
        self.assertIn("500.00", csv_text)


if __name__ == "__main__":
    unittest.main()
