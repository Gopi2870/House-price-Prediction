import unittest

from error_helpers import (
    build_error_payload,
    is_api_request,
    is_client_error,
    is_server_error,
)


class TestErrorHelpers(unittest.TestCase):
    def test_is_api_request_true_for_api_paths(self):
        self.assertTrue(is_api_request("/api/predict"))
        self.assertTrue(is_api_request("/api/presets"))

    def test_is_api_request_false_for_web_paths(self):
        self.assertFalse(is_api_request("/"))
        self.assertFalse(is_api_request("/predict"))

    def test_build_error_payload_structure(self):
        payload = build_error_payload("Not found", 404)
        self.assertEqual(payload, {"error": "Not found", "status": 404})

    def test_is_client_error(self):
        self.assertTrue(is_client_error(400))
        self.assertTrue(is_client_error(404))
        self.assertFalse(is_client_error(500))

    def test_is_server_error(self):
        self.assertTrue(is_server_error(500))
        self.assertTrue(is_server_error(503))
        self.assertFalse(is_server_error(404))


if __name__ == "__main__":
    unittest.main()
