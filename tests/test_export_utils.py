import unittest

from export_utils import predictions_to_csv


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


if __name__ == "__main__":
    unittest.main()
