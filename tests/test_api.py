# CI ID: AGRI-TST-003 | Version: 1.2
"""Integration tests for the web API (src/server.py, handle_api)."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

import server  # noqa: E402


def call(method, path, body=None, token=None):
    headers = {"Authorization": "Bearer " + token} if token else {}
    return server.handle_api(method, path, headers, body or {})


class ApiTests(unittest.TestCase):
    def login(self):
        status, payload = call("POST", "/api/login", {"username": "extension1", "password": "field2026"})
        self.assertEqual(status, 200)
        return payload["token"]

    def test_login_endpoint(self):
        """FR-01, FR-02: /api/login accepts valid and rejects invalid credentials."""
        self.login()
        status, payload = call("POST", "/api/login", {"username": "extension1", "password": "x"})
        self.assertEqual(status, 401)
        self.assertIn("error", payload)

    def test_plot_list(self):
        """FR-03: the plot list returns all plots from plots.json."""
        token = self.login()
        status, payload = call("GET", "/api/plots", token=token)
        self.assertEqual(status, 200)
        self.assertEqual(len(payload["plots"]), 5)
        self.assertEqual(payload["plots"][0]["id"], "P-001")

    def test_plots_require_login(self):
        """FR-03 (CR-003): plot data is refused without a valid session token."""
        status, _ = call("GET", "/api/plots")
        self.assertEqual(status, 401)
        status, _ = call("POST", "/api/plots/P-001/check", token="not-a-real-token")
        self.assertEqual(status, 401)

    def test_logout_endpoint(self):
        """FR-08 (CR-003): after /api/logout the old token is rejected."""
        token = self.login()
        status, _ = call("POST", "/api/logout", token=token)
        self.assertEqual(status, 200)
        status, _ = call("GET", "/api/plots", token=token)
        self.assertEqual(status, 401)

    def test_check_plot_endpoint(self):
        """FR-04, FR-05: Check Plot Health returns NDVI, status and suitable crops."""
        token = self.login()
        status, payload = call("POST", "/api/plots/P-003/check", token=token)
        self.assertEqual(status, 200)
        self.assertEqual(payload["status"], "Healthy")
        self.assertIn("Maize", payload["suitable_crops"])

    def test_invalid_reading_returns_400(self):
        """FR-04 (CR-001): an invalid reading gives 400 with an explanation, not 500."""
        token = self.login()
        status, payload = call("POST", "/api/plots/P-001/check", {"nir": 5, "red": 0.1}, token=token)
        self.assertEqual(status, 400)
        self.assertIn("between 0 and 1", payload["error"])

    def test_missing_sensor_data_returns_400(self):
        """FR-04 (CR-001): plot P-005 has no sensor data and must not crash the server."""
        token = self.login()
        status, payload = call("POST", "/api/plots/P-005/check", token=token)
        self.assertEqual(status, 400)
        self.assertIn("missing sensor data", payload["error"])

    def test_unknown_plot(self):
        """FR-04: checking a plot that does not exist returns 404."""
        token = self.login()
        status, _ = call("POST", "/api/plots/P-999/check", token=token)
        self.assertEqual(status, 404)

    def test_version_endpoint(self):
        """FR-07: the application version is available for display."""
        from agrisense import __version__

        status, payload = call("GET", "/api/version")
        self.assertEqual(status, 200)
        self.assertEqual(payload["version"], __version__)


if __name__ == "__main__":
    unittest.main()
