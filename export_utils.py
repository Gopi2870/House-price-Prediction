"""CSV export helpers for house price predictions."""

import csv
import io
import json
from typing import Any, Dict, List

from validation import FEATURE_SPECS, parse_house_features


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


def parse_csv_houses(csv_text: str) -> List[Dict[str, float]]:
    """Parse CSV text into a list of validated house feature dicts."""
    if not isinstance(csv_text, str) or not csv_text.strip():
        raise ValueError("CSV text must not be empty.")

    reader = csv.DictReader(io.StringIO(csv_text.strip()))
    feature_names = [name for name, _, _ in FEATURE_SPECS]
    rows: List[Dict[str, float]] = []
    for raw_row in reader:
        values = parse_house_features(raw_row)
        rows.append(dict(zip(feature_names, values)))
    if not rows:
        raise ValueError("CSV contains no data rows.")
    return rows


def predictions_to_json(items: List[Dict[str, Any]], prices: List[float]) -> str:
    """Serialize house feature dicts and predicted prices to a JSON string."""
    records = [
        {"features": dict(item), "estimated_price": round(float(price), 2)}
        for item, price in zip(items, prices)
    ]
    return json.dumps({"predictions": records}, indent=2)


def export_history_csv(history_items: List[Dict[str, Any]]) -> str:
    """Export PredictionHistory records to a CSV string."""
    items = [entry["features"] for entry in history_items]
    prices = [entry["price"] for entry in history_items]
    return predictions_to_csv(items, prices)
