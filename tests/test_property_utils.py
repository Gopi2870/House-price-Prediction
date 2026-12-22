import unittest

from property_utils import (
    classify_era,
    classify_garage_capacity,
    classify_living_area,
    compute_basement_to_living_ratio,
    compute_garage_to_living_ratio,
    compute_living_to_total_ratio,
    compute_property_age,
    compute_property_score,
    compute_total_area,
    describe_quality,
    has_basement,
    has_garage,
    is_luxury_property,
    is_modern_build,
    summarize_property,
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

    def test_describe_quality(self):
        self.assertEqual(describe_quality(2), "Basic")
        self.assertEqual(describe_quality(5), "Average")
        self.assertEqual(describe_quality(7), "Above Average")
        self.assertEqual(describe_quality(10), "Luxury")

    def test_compute_basement_to_living_ratio(self):
        self.assertEqual(compute_basement_to_living_ratio(1000.0, 2000.0), 0.5)
        with self.assertRaises(ValueError):
            compute_basement_to_living_ratio(500.0, 0.0)

    def test_classify_garage_capacity(self):
        self.assertEqual(classify_garage_capacity(0), "No Garage")
        self.assertEqual(classify_garage_capacity(1), "Single")
        self.assertEqual(classify_garage_capacity(2), "Double")
        self.assertEqual(classify_garage_capacity(4), "Multi-Car")

    def test_classify_living_area(self):
        self.assertEqual(classify_living_area(900), "Compact")
        self.assertEqual(classify_living_area(1800), "Standard")
        self.assertEqual(classify_living_area(3000), "Spacious")

    def test_summarize_property(self):
        summary = summarize_property({
            "YearBuilt": 2010,
            "OverallQual": 8,
            "GrLivArea": 2100,
            "GarageCars": 2,
        })
        self.assertEqual(summary["era"], "Contemporary")
        self.assertEqual(summary["quality_tier"], "Above Average")
        self.assertEqual(summary["size_tier"], "Standard")
        self.assertEqual(summary["garage_tier"], "Double")

    def test_compute_total_area(self):
        self.assertEqual(compute_total_area(1800, 900, 500), 3200.0)

    def test_has_basement(self):
        self.assertTrue(has_basement(900))
        self.assertFalse(has_basement(0))

    def test_is_modern_build(self):
        self.assertTrue(is_modern_build(2005))
        self.assertFalse(is_modern_build(1990))

    def test_has_garage(self):
        self.assertTrue(has_garage(2, 500))
        self.assertFalse(has_garage(0, 0))

    def test_compute_living_to_total_ratio(self):
        self.assertEqual(compute_living_to_total_ratio(2000, 1000, 1000), 0.5)

    def test_is_luxury_property(self):
        self.assertTrue(is_luxury_property(9, 3000))
        self.assertFalse(is_luxury_property(7, 3000))

    def test_compute_property_score(self):
        score = compute_property_score({"OverallQual": 10, "GrLivArea": 4000, "GarageCars": 3})
        self.assertEqual(score, 100.0)


if __name__ == "__main__":
    unittest.main()
