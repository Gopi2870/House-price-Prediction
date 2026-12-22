import unittest

from export_utils import parse_csv_houses, predictions_to_csv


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


if __name__ == "__main__":
    unittest.main()
