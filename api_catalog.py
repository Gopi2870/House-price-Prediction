"""API endpoint catalog for self-documentation."""

from typing import Dict, List

API_ENDPOINTS: List[Dict[str, str]] = [
    {"method": "GET", "path": "/health", "summary": "Service health check"},
    {"method": "GET", "path": "/api/model-info", "summary": "Model type and feature schema"},
    {"method": "GET", "path": "/api/model-importance", "summary": "Sorted feature coefficients"},
    {"method": "GET", "path": "/api/presets", "summary": "List all house presets"},
    {"method": "GET", "path": "/api/presets/<preset_id>", "summary": "Get a single preset"},
    {"method": "GET", "path": "/api/metrics", "summary": "In-memory request metrics"},
    {"method": "GET", "path": "/api/history", "summary": "Recent prediction history"},
    {"method": "GET", "path": "/api/endpoints", "summary": "List available API endpoints"},
    {"method": "POST", "path": "/api/predict", "summary": "Single house price prediction"},
    {"method": "POST", "path": "/api/predict/batch", "summary": "Batch house price prediction"},
    {"method": "POST", "path": "/api/compare", "summary": "Compare multiple house prices"},
    {"method": "POST", "path": "/api/export/csv", "summary": "Export predictions as CSV"},
    {"method": "POST", "path": "/api/affordability", "summary": "Monthly mortgage estimator"},
]


def get_api_endpoints() -> List[Dict[str, str]]:
    """Return a copy of the documented API endpoints."""
    return [dict(item) for item in API_ENDPOINTS]


def get_endpoints_by_method(method: str) -> List[Dict[str, str]]:
    """Return documented API endpoints matching the given HTTP method."""
    target = method.strip().upper()
    return [dict(item) for item in API_ENDPOINTS if item["method"] == target]


def count_endpoints() -> int:
    """Return the total number of documented API endpoints."""
    return len(API_ENDPOINTS)
