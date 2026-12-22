import unittest

from api_catalog import count_endpoints, get_api_endpoints, get_endpoints_by_method


class TestApiCatalog(unittest.TestCase):
    def test_get_api_endpoints_contains_core_routes(self):
        endpoints = get_api_endpoints()
        paths = {item["path"] for item in endpoints}
        self.assertIn("/health", paths)
        self.assertIn("/api/predict", paths)
        self.assertIn("/api/endpoints", paths)

    def test_get_endpoints_by_method(self):
        posts = get_endpoints_by_method("post")
        self.assertTrue(all(item["method"] == "POST" for item in posts))
        self.assertGreaterEqual(len(posts), 4)

    def test_count_endpoints(self):
        self.assertEqual(count_endpoints(), len(get_api_endpoints()))


if __name__ == "__main__":
    unittest.main()
