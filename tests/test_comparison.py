import unittest

from comparison import summarize_price_comparison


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


if __name__ == "__main__":
    unittest.main()
