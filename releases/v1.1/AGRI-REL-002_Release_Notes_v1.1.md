# Release Notes – AgriSense Lite v1.1

| Field | Value |
|---|---|
| CI ID | AGRI-REL-002 |
| Version | 1.0 |
| Release | **v1.1 – after CR implementations** |
| Git tag | `v1.1` (same commit as baseline `BL2`) |
| Date | 2026-12-07 |
| Prepared by | Amanuel Yosef (SCM Manager) |

## Changes since v1.0

| CR | Type | Change | Requirement |
|---|---|---|---|
| [CR-001](../../docs/change-control/requests/CR-001_Validate_Health_Input.md) | Defect | Check Plot Health now rejects invalid readings (outside 0–1, not a number, or NIR = Red = 0) with a clear message and HTTP 400. Plot P-005 (missing sensor data) no longer causes a server error. | FR-04 |
| [CR-002](../../docs/change-control/requests/CR-002_Add_Barley_Suitability.md) | Enhancement | Barley added to the crop suitability rules; the Debre Berhan farm (P-004) now shows Barley. | FR-05 |
| [CR-003](../../docs/change-control/requests/CR-003_Logout_And_Session_Guard.md) | Defect + Enhancement | Plot data now requires a valid login (HTTP 401 otherwise); new **Log out** button; the plots page returns to login when the session is missing. | FR-03, FR-08 |

## CI versions changed

| CI ID | CI | v1.0 | v1.1 |
|---|---|---|---|
| AGRI-SRC-001 | `server.py` | 1.0 | 1.2 |
| AGRI-SRC-002 | `auth.py` | 1.0 | 1.1 |
| AGRI-SRC-003 | `health.py` | 1.0 | 1.2 |
| AGRI-SRC-005 | `__init__.py` (product version 1.1) | 1.0 | 1.1 |
| AGRI-SRC-007 | `plots.html` | 1.0 | 1.1 |
| AGRI-SRC-010 | `plots.js` | 1.0 | 1.2 |
| AGRI-TST-001 | `test_auth.py` | 1.0 | 1.1 |
| AGRI-TST-002 | `test_health.py` | 1.0 | 1.2 |
| AGRI-TST-003 | `test_api.py` | 1.0 | 1.2 |
| AGRI-TST-004 | `config_audit.py` (new) | – | 1.0 |
| AGRI-REQ-001 | Requirements | 1.0 | 1.2 |
| AGRI-DES-001 | UI Mockups | 1.0 | 1.1 |

## Upgrade notes
- Users who were logged in under v1.0 must log in again, because the plot pages now require a session token.
- No changes to the JSON data files.

## How to run
`python src/server.py`, then open <http://localhost:8000>. Tests: `python -m unittest discover -s tests -v` (25 tests). Audit: `python tests/config_audit.py`.

## Verification
Before release, the Physical and Functional Configuration Audits were run. See the [Configuration Audit Report](../../docs/audit/AGRI-DOC-007_Configuration_Audit_Report.md).
