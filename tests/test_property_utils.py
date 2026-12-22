import unittest

from property_utils import (
    classify_era,
    compute_garage_to_living_ratio,
    compute_property_age,
)


class TestPropertyUtils(unittest.TestCase):
    def test_compute_property_age(self):
        self.assertEqual(compute_property_age(2000, current_year=2026), 26)
        self.assertEqual(compute_property_age(2030, current_year=2026), 0)

    def test_classify_era(self):
        self.assertEqual(classify_era(1920), "Historic")
        self.assertEqual(classify_era(1965), "Mid-Century")
        self.assertEqual(classify_era(1995), "Modern Classic")
        self.assertEqual(classify_era(2020), "Contemporary")

    def test_compute_garage_to_living_ratio(self):
        self.assertEqual(compute_garage_to_living_ratio(500.0, 2000.0), 0.25)
        with self.assertRaises(ValueError):
            compute_garage_to_living_ratio(500.0, 0.0)


if __name__ == "__main__":
    unittest.main()
