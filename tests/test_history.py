import unittest

from history import PredictionHistory


class TestPredictionHistory(unittest.TestCase):
    def test_add_and_recent_orders_newest_first(self):
        hist = PredictionHistory(max_items=3)
        hist.add({"OverallQual": 5}, 100.0)
        hist.add({"OverallQual": 7}, 200.0)
        recent = hist.recent()
        self.assertEqual(len(recent), 2)
        self.assertEqual(recent[0]["price"], 200.0)

    def test_ring_buffer_respects_max_items(self):
        hist = PredictionHistory(max_items=2)
        hist.add({"OverallQual": 1}, 10.0)
        hist.add({"OverallQual": 2}, 20.0)
        hist.add({"OverallQual": 3}, 30.0)
        self.assertEqual(len(hist.recent()), 2)
        hist.clear()
        self.assertEqual(hist.recent(), [])

    def test_average_predicted_price(self):
        hist = PredictionHistory()
        self.assertEqual(hist.average_predicted_price(), 0.0)
        hist.add({"OverallQual": 5}, 100.0)
        hist.add({"OverallQual": 7}, 200.0)
        self.assertEqual(hist.average_predicted_price(), 150.0)

    def test_price_bounds(self):
        hist = PredictionHistory()
        self.assertEqual(hist.price_bounds(), {"min": 0.0, "max": 0.0})
        hist.add({"OverallQual": 5}, 120.0)
        hist.add({"OverallQual": 8}, 340.0)
        self.assertEqual(hist.price_bounds(), {"min": 120.0, "max": 340.0})
        self.assertEqual(hist.count(), 2)
        self.assertEqual(hist.latest()["price"], 340.0)
        self.assertEqual(len(hist.filter_above_price(200.0)), 1)
        self.assertEqual(len(hist.filter_below_price(200.0)), 1)


if __name__ == "__main__":
    unittest.main()
