import unittest

from api_catalog import get_api_endpoints


class TestApiCatalog(unittest.TestCase):
    def test_get_api_endpoints_contains_core_routes(self):
        endpoints = get_api_endpoints()
        paths = {item["path"] for item in endpoints}
        self.assertIn("/health", paths)
        self.assertIn("/api/predict", paths)
        self.assertIn("/api/endpoints", paths)


if __name__ == "__main__":
    unittest.main()
