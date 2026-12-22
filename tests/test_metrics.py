import unittest

from metrics import RequestMetrics


class TestRequestMetrics(unittest.TestCase):
    def test_metrics_initial_snapshot_is_zero(self):
        m = RequestMetrics()
        self.assertEqual(
            m.snapshot(),
            {"predictions": 0, "batch_predictions": 0, "validation_errors": 0},
        )

    def test_metrics_records_counts(self):
        m = RequestMetrics()
        m.record_prediction()
        m.record_batch(4)
        m.record_validation_error()
        self.assertEqual(
            m.snapshot(),
            {"predictions": 1, "batch_predictions": 4, "validation_errors": 1},
        )
        self.assertEqual(m.total_predictions(), 5)
        self.assertAlmostEqual(m.error_rate(), 1 / 6, places=4)
        self.assertTrue(m.has_errors())
        m.reset()
        self.assertEqual(
            m.snapshot(),
            {"predictions": 0, "batch_predictions": 0, "validation_errors": 0},
        )


if __name__ == "__main__":
    unittest.main()
