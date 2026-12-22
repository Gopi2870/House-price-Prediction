import unittest

from property_utils import classify_era, compute_property_age


class TestPropertyUtils(unittest.TestCase):
    def test_compute_property_age(self):
        self.assertEqual(compute_property_age(2000, current_year=2026), 26)
        self.assertEqual(compute_property_age(2030, current_year=2026), 0)

    def test_classify_era(self):
        self.assertEqual(classify_era(1920), "Historic")
        self.assertEqual(classify_era(1965), "Mid-Century")
        self.assertEqual(classify_era(1995), "Modern Classic")
        self.assertEqual(classify_era(2020), "Contemporary")


if __name__ == "__main__":
    unittest.main()
