import unittest

from comparison import (
    bottom_n_houses,
    median_price,
    price_range_percentage,
    price_spread,
    rank_houses_by_price,
    summarize_price_comparison,
    top_n_houses,
)


class TestComparison(unittest.TestCase):
    def test_summarize_price_comparison_computes_stats(self):
        summary = summarize_price_comparison([100.0, 200.0, 300.0])
        self.assertEqual(summary["count"], 3)
        self.assertEqual(summary["min_price"], 100.0)
        self.assertEqual(summary["max_price"], 300.0)
        self.assertEqual(summary["average_price"], 200.0)
        self.assertEqual(summary["deltas_from_average"], [-100.0, 0.0, 100.0])

    def test_summarize_price_comparison_empty_raises(self):
        with self.assertRaises(ValueError):
            summarize_price_comparison([])

    def test_rank_houses_by_price_orders_descending(self):
        ranked = rank_houses_by_price(
            [{"id": "a"}, {"id": "b"}],
            [100.0, 250.0],
        )
        self.assertEqual([r["features"]["id"] for r in ranked], ["b", "a"])

    def test_price_spread(self):
        self.assertEqual(price_spread([100.0, 250.0, 175.0]), 150.0)
        with self.assertRaises(ValueError):
            price_spread([])

    def test_median_price(self):
        self.assertEqual(median_price([100.0, 300.0, 200.0]), 200.0)
        self.assertEqual(median_price([100.0, 200.0]), 150.0)

    def test_top_n_houses(self):
        top = top_n_houses([{"id": "a"}, {"id": "b"}, {"id": "c"}], [100.0, 300.0, 200.0], n=2)
        self.assertEqual([r["features"]["id"] for r in top], ["b", "c"])

    def test_bottom_n_houses(self):
        bottom = bottom_n_houses([{"id": "a"}, {"id": "b"}, {"id": "c"}], [100.0, 300.0, 200.0], n=2)
        self.assertEqual([r["features"]["id"] for r in bottom], ["a", "c"])

    def test_price_range_percentage(self):
        self.assertEqual(price_range_percentage([100.0, 150.0, 200.0]), 100.0)


if __name__ == "__main__":
    unittest.main()
