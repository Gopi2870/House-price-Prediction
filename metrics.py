"""In-memory request and prediction metrics."""

from typing import Dict


class RequestMetrics:
    """Tracks prediction and error counts in memory."""

    def __init__(self) -> None:
        self.predictions = 0
        self.batch_predictions = 0
        self.validation_errors = 0

    def record_prediction(self) -> None:
        self.predictions += 1

    def record_batch(self, count: int) -> None:
        self.batch_predictions += int(count)

    def record_validation_error(self) -> None:
        self.validation_errors += 1

    def snapshot(self) -> Dict[str, int]:
        return {
            "predictions": self.predictions,
            "batch_predictions": self.batch_predictions,
            "validation_errors": self.validation_errors,
        }

    def reset(self) -> None:
        self.predictions = 0
        self.batch_predictions = 0
        self.validation_errors = 0

    def total_predictions(self) -> int:
        """Return total single and batch predictions recorded."""
        return self.predictions + self.batch_predictions
