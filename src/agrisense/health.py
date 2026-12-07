# CI ID: AGRI-SRC-003 | Version: 1.2
"""Core action: Check Plot Health.

NDVI (Normalised Difference Vegetation Index) is calculated from the
near-infrared (NIR) and red reflectance of a plot:

    NDVI = (NIR - Red) / (NIR + Red)

The thresholds below are simplified, illustrative values for the
prototype, not agronomic advice.
"""

# Crop suitability rules: minimum NDVI, rainfall range (mm/season), soil pH range
CROP_RULES = {
    "Teff": {"ndvi_min": 0.25, "rain_min": 400, "rain_max": 1200, "ph_min": 5.0, "ph_max": 7.5},
    "Wheat": {"ndvi_min": 0.30, "rain_min": 500, "rain_max": 1100, "ph_min": 6.0, "ph_max": 7.5},
    "Maize": {"ndvi_min": 0.35, "rain_min": 600, "rain_max": 1200, "ph_min": 5.5, "ph_max": 7.5},
    # CR-002: Barley added for highland farms (e.g. Debre Berhan)
    "Barley": {"ndvi_min": 0.25, "rain_min": 400, "rain_max": 1000, "ph_min": 6.0, "ph_max": 8.0},
}

ADVICE = {
    "Healthy": "Vegetation is vigorous. Continue current practice.",
    "Moderate": "Some stress detected. Scout the field and check moisture and nutrients.",
    "Stressed": "Severe stress. Inspect the plot soon for drought, pests or disease.",
}


def validate_reading(nir, red):
    """Reject readings that cannot give a valid NDVI (CR-001).

    Reflectance is a fraction between 0 and 1. If NIR and Red are both 0
    the sensor recorded nothing and NDVI cannot be calculated.
    """
    for name, value in (("NIR", nir), ("Red", red)):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{name} reflectance must be a number")
        if not 0 <= value <= 1:
            raise ValueError(f"{name} reflectance must be between 0 and 1 (got {value})")
    if nir + red == 0:
        raise ValueError("Invalid reading: NIR and Red are both 0 (missing sensor data)")


def ndvi(nir, red):
    """Return NDVI rounded to 3 decimals. Raises ValueError for invalid readings."""
    validate_reading(nir, red)
    return round((nir - red) / (nir + red), 3)


def health_status(ndvi_value):
    if ndvi_value >= 0.6:
        return "Healthy"
    if ndvi_value >= 0.3:
        return "Moderate"
    return "Stressed"


def suitable_crops(ndvi_value, rainfall_mm, soil_ph):
    """Return the crops whose rules are all met by the plot."""
    return [
        crop
        for crop, rule in CROP_RULES.items()
        if ndvi_value >= rule["ndvi_min"]
        and rule["rain_min"] <= rainfall_mm <= rule["rain_max"]
        and rule["ph_min"] <= soil_ph <= rule["ph_max"]
    ]


def check_plot(plot, nir=None, red=None):
    """Run the health check for a plot.

    New field readings (nir, red) may be supplied; otherwise the plot's
    latest stored reading is used.
    """
    reading = plot["latest_reading"]
    nir = reading["nir"] if nir is None else nir
    red = reading["red"] if red is None else red
    value = ndvi(nir, red)
    status = health_status(value)
    return {
        "plot_id": plot["id"],
        "plot_name": plot["name"],
        "nir": nir,
        "red": red,
        "ndvi": value,
        "status": status,
        "advice": ADVICE[status],
        "suitable_crops": suitable_crops(value, plot["rainfall_mm"], plot["soil_ph"]),
    }
