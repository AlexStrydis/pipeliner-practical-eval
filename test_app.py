"""Unit tests of the sample app (standard-library unittest, Flask test client, no server)."""

import unittest

from app import app


class AppTest(unittest.TestCase):
    """Requests through the Flask test client."""

    def setUp(self) -> None:
        """Create a test client for every test."""
        self.client = app.test_client()

    def test_index_returns_200(self) -> None:
        """The index page answers with status 200."""
        self.assertEqual(self.client.get("/").status_code, 200)

    def test_index_links_every_endpoint(self) -> None:
        """The index page links every endpoint of the app."""
        page = self.client.get("/").get_data(as_text=True)
        for path in ("/search", "/ping", "/hello", "/account"):
            with self.subTest(path=path):
                self.assertIn(f'href="{path}', page)

    def test_search_returns_matching_products(self) -> None:
        """A search returns the names of the matching products as JSON."""
        response = self.client.get("/search?q=app")
        self.assertEqual(response.get_json(), {"results": ["apple"]})
