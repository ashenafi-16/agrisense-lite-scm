# CI ID: AGRI-TST-002 | Version: 1.2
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


class ReadingValidationTests(unittest.TestCase):
    """CR-001: invalid readings must be rejected with a clear message."""

    def test_out_of_range_reading_rejected(self):
        """FR-04: reflectance outside 0-1 is rejected."""
        with self.assertRaises(ValueError):
            health.ndvi(5, 0.1)
        with self.assertRaises(ValueError):
            health.ndvi(0.4, -0.2)

    def test_zero_reading_rejected(self):
        """FR-04: NIR = Red = 0 (sensor dropout) is rejected instead of crashing."""
        with self.assertRaisesRegex(ValueError, "both 0"):
            health.ndvi(0, 0)

    def test_non_number_rejected(self):
        """FR-04: text or true/false values are rejected."""
        with self.assertRaises(ValueError):
            health.ndvi("0.5", 0.1)
        with self.assertRaises(ValueError):
            health.ndvi(True, 0.1)


class SuitabilityTests(unittest.TestCase):
    def test_suitable_crops_for_bishoftu(self):
        """FR-05: a healthy plot with good rainfall and pH suits all crops."""
        crops = health.suitable_crops(0.733, 850, 6.8)
        for crop in ("Teff", "Wheat", "Maize"):
            self.assertIn(crop, crops)

    def test_barley_rule_exists(self):
        """FR-05 (CR-002): Barley is one of the evaluated crops."""
        self.assertIn("Barley", health.CROP_RULES)

    def test_debre_berhan_suits_barley(self):
        """FR-05 (CR-002): the Debre Berhan barley farm (P-004) is suitable for barley."""
        result = health.check_plot(storage.find_plot("P-004"))
        self.assertIn("Barley", result["suitable_crops"])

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
