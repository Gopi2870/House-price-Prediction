"""Error response helpers for API and web routes."""

from typing import Any, Dict


def is_api_request(path: str) -> bool:
    """Return True if the request path targets an API endpoint."""
    return isinstance(path, str) and path.startswith("/api/")


def build_error_payload(message: str, status_code: int) -> Dict[str, Any]:
    """Build a consistent JSON error payload."""
    return {"error": message, "status": int(status_code)}


def is_client_error(status_code: int) -> bool:
    """Return True if status_code is in the 4xx client error range."""
    return 400 <= int(status_code) < 500


def is_server_error(status_code: int) -> bool:
    """Return True if status_code is in the 5xx server error range."""
    return 500 <= int(status_code) < 600
