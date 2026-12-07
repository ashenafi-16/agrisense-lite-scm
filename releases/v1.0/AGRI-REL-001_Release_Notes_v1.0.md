# Release Notes – AgriSense Lite v1.0

| Field | Value |
|---|---|
| CI ID | AGRI-REL-001 |
| Version | 1.0 |
| Release | **v1.0 – Initial working system** |
| Git tag | `v1.0` |
| Date | 2026-12-07 |
| Prepared by | Amanuel Yosef (SCM Manager) |

## What's included
- **Login page** (FR-01, FR-02): log in with a demo account; a wrong password shows an error.
- **Farm plots page** (FR-03): a list of 5 sample plots with ID, name, location, crop, area and the date of the last reading.
- **Check Plot Health** (FR-04, FR-05): NDVI from the stored or newly entered NIR/Red values, a Healthy / Moderate / Stressed status with advice, and suitable crops (Teff, Wheat, Maize).
- **JSON database** (FR-06): `src/data/users.json` (salted password hashes) and `src/data/plots.json`.
- **Version display** (FR-07): the footer shows "v1.0".

Features delivered through pull requests from `feature/login-page` and `feature/plot-health-check`.

## CI versions in this release
All source, data and test CIs were promoted from draft (0.x) to **1.0**: AGRI-SRC-001 to AGRI-SRC-010, AGRI-DAT-001, AGRI-DAT-002 and AGRI-TST-001 to AGRI-TST-003. The full list is in the CI Register (AGRI-DOC-002, version 1.1).

## How to install and run
1. Download the source archive attached to this GitHub Release, or clone the repository and check out the tag `v1.0`.
2. Run `python src/server.py` (Python 3.8+; no packages needed).
3. Open <http://localhost:8000> and log in as `farmer1` / `agri2026` or `extension1` / `field2026`.

Tests: `python -m unittest discover -s tests -v` (15 tests, all passing at release).

## Known limitations
- Demonstration data only; the crop thresholds are illustrative.
- The login is for demonstration and is not production-grade security.
