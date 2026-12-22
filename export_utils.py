"""CSV export helpers for house price predictions."""

import csv
import io
from typing import Any, Dict, List

from validation import FEATURE_SPECS


def predictions_to_csv(items: List[Dict[str, Any]], prices: List[float]) -> str:
    """Serialize house feature dicts and predicted prices to a CSV string."""
    feature_names = [name for name, _, _ in FEATURE_SPECS]
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(feature_names + ["EstimatedPrice"])

    for item, price in zip(items, prices):
        row = [item.get(name, "") for name in feature_names] + [f"{float(price):.2f}"]
        writer.writerow(row)

    return output.getvalue()
