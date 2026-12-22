import unittest

from presets import (
    count_presets,
    filter_presets_by_min_quality,
    get_preset_by_id,
    get_preset_names,
    get_presets,
    list_preset_ids,
)
from validation import parse_house_features


class TestPresets(unittest.TestCase):
    def test_get_presets_returns_three_valid_presets(self):
        presets = get_presets()
        self.assertEqual(len(presets), 3)
        ids = [p["id"] for p in presets]
        self.assertEqual(ids, ["starter", "family", "luxury"])
        for preset in presets:
            parsed = parse_house_features(preset["features"])
            self.assertEqual(len(parsed), 6)

    def test_get_presets_returns_defensive_copy(self):
        presets = get_presets()
        presets[0]["features"]["OverallQual"] = 99
        fresh = get_presets()
        self.assertEqual(fresh[0]["features"]["OverallQual"], 5)

    def test_get_preset_by_id_found_and_missing(self):
        preset = get_preset_by_id("family")
        self.assertIsNotNone(preset)
        self.assertEqual(preset["name"], "Family")
        self.assertIsNone(get_preset_by_id("nonexistent"))

    def test_filter_presets_by_min_quality(self):
        high = filter_presets_by_min_quality(7)
        self.assertEqual([p["id"] for p in high], ["family", "luxury"])

    def test_list_preset_ids(self):
        self.assertEqual(list_preset_ids(), ["starter", "family", "luxury"])

    def test_get_preset_names(self):
        self.assertEqual(get_preset_names(), ["Starter", "Family", "Luxury Villa"])

    def test_count_presets(self):
        self.assertEqual(count_presets(), 3)


if __name__ == "__main__":
    unittest.main()
