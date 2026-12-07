# CI ID: AGRI-SRC-004 | Version: 1.0
"""Read-only access to the JSON data files in src/data/ (the project database)."""

import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")


def _load(filename):
    with open(os.path.join(DATA_DIR, filename), encoding="utf-8") as handle:
        return json.load(handle)


def load_users():
    """Return the list of user records from users.json."""
    return _load("users.json")["users"]


def load_plots():
    """Return the list of farm plot records from plots.json."""
    return _load("plots.json")["plots"]


def find_plot(plot_id):
    """Return one plot by its ID (for example 'P-001'), or None."""
    for plot in load_plots():
        if plot["id"] == plot_id:
            return plot
    return None


def plot_summary(plot):
    """Fields shown on the plot list page."""
    return {
        "id": plot["id"],
        "name": plot["name"],
        "location": plot["location"],
        "crop": plot["crop"],
        "area_ha": plot["area_ha"],
        "latest_reading": plot["latest_reading"],
    }
