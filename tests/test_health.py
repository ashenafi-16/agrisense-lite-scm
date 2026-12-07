# CI ID: AGRI-TST-002 | Version: 0.1
"""Unit tests for the core action Check Plot Health (src/agrisense/health.py)."""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

from agrisense import health, storage  # noqa: E402


class NdviTests(unittest.TestCase):
    def test_ndvi_formula(self):
        """FR-04: NDVI = (NIR - Red) / (NIR + Red), rounded to 3 decimals."""
        self.assertEqual(health.ndvi(0.52, 0.08), 0.733)
        self.assertEqual(health.ndvi(0.30, 0.30), 0.0)

    def test_health_status_bands(self):
        """FR-04: NDVI >= 0.6 Healthy, >= 0.3 Moderate, otherwise Stressed."""
        self.assertEqual(health.health_status(0.75), "Healthy")
        self.assertEqual(health.health_status(0.6), "Healthy")
        self.assertEqual(health.health_status(0.45), "Moderate")
        self.assertEqual(health.health_status(0.1), "Stressed")


class SuitabilityTests(unittest.TestCase):
    def test_suitable_crops_for_bishoftu(self):
        """FR-05: a healthy plot with good rainfall and pH suits all crops."""
        crops = health.suitable_crops(0.733, 850, 6.8)
        for crop in ("Teff", "Wheat", "Maize"):
            self.assertIn(crop, crops)

    def test_acidic_soil_excludes_wheat(self):
        """FR-05: soil pH below 6.0 excludes wheat."""
        self.assertNotIn("Wheat", health.suitable_crops(0.5, 1050, 5.6))


class CheckPlotTests(unittest.TestCase):
    def test_check_plot_uses_stored_reading(self):
        """FR-04, FR-06: the check uses the plot's latest reading from plots.json."""
        result = health.check_plot(storage.find_plot("P-001"))
        self.assertEqual(result["ndvi"], 0.733)
        self.assertEqual(result["status"], "Healthy")

    def test_check_plot_accepts_new_reading(self):
        """FR-04: a new field reading can be entered for the check."""
        result = health.check_plot(storage.find_plot("P-001"), nir=0.30, red=0.20)
        self.assertEqual(result["ndvi"], 0.2)
        self.assertEqual(result["status"], "Stressed")


if __name__ == "__main__":
    unittest.main()
