# Requirements Specification – AgriSense Lite

| Field | Value |
|---|---|
| CI ID | AGRI-REQ-001 |
| Version | 1.2 |
| Owner | Anna Abdiyu (Requirements & UI Designer) |
| Date | 2026-12-07 |

### Revision history

| Version | Date | Change | CR |
|---|---|---|---|
| 1.0 | 2026-12-07 | Initial requirements approved for BL1 | – |
| 1.1 | 2026-12-07 | FR-05: Barley added to the evaluated crops | CR-002 |
| 1.2 | 2026-12-07 | FR-03 clarified (server refuses plot data without login); FR-08 logout added | CR-003 |

## 1. Purpose
AgriSense Lite lets a farmer or an agricultural extension worker log in, see a list of farm plots and run a quick **plot health check** based on satellite reflectance values. It is a small prototype that gives the SCM mini project a realistic product to manage.

## 2. Users
- **Farmer:** checks the health of their plots.
- **Extension worker (Development Agent):** reviews plots and advises farmers.

## 3. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | A user shall log in with a username and password stored in `users.json`. | Must |
| FR-02 | The system shall reject an invalid username or password with an error message. | Must |
| FR-03 | After login, the system shall show the plot list page with each plot's ID, name, location, crop, area and date of the last reading. Plot data shall only be available to logged-in users: the server shall refuse plot requests without a valid session. | Must |
| FR-04 | **Core action – Check Plot Health:** for a selected plot the system shall compute NDVI = (NIR − Red) / (NIR + Red) from the stored reading, or from new values typed by the user. It shall show the status (Healthy ≥ 0.6, Moderate ≥ 0.3, otherwise Stressed) and advice. Readings outside 0–1, non-numbers, and NIR = Red = 0 shall be rejected with a clear message. | Must |
| FR-05 | The check shall list the crops suitable for the plot (Teff, Wheat, Maize, Barley), based on NDVI, seasonal rainfall and soil pH. | Should |
| FR-06 | Users and plots shall be stored in simple JSON files (`src/data/users.json`, `src/data/plots.json`); passwords shall be stored only as salted hashes. | Must |
| FR-07 | Every page shall show the application version (for example "v1.0") so testers know which release they are using. | Should |
| FR-08 | A logged-in user shall be able to log out. After logout the session is no longer valid and the user returns to the login page. | Must |

## 4. Non-functional requirements

| ID | Requirement |
|---|---|
| NFR-01 | Runs on Windows, Linux or macOS with Python 3.8+ only; no extra packages. |
| NFR-02 | Works in a current desktop browser (Chrome, Firefox or Edge). |
| NFR-03 | A health check responds in under 1 second on a laptop. |
| NFR-04 | Every source file carries its CI ID and version (see the SCMP, section 3.3). |

## 5. Data
- **User:** username, full name, role, salt, password hash.
- **Plot:** ID (`P-NNN`), name, location, crop, area (ha), seasonal rainfall (mm), soil pH, latest reading (date, NIR, Red).

## 6. Assumptions and limits
- The crop thresholds are simplified, illustrative values, not agronomic advice.
- Satellite readings are entered as sample data. There is no live satellite connection in this prototype.
- The login is for demonstration only and is not production-grade security.

## 7. Traceability

| Requirement | Implemented in (CI) | Verified by (test) |
|---|---|---|
| FR-01, FR-02 | AGRI-SRC-002 `auth.py`, AGRI-SRC-006 `index.html`, AGRI-SRC-009 `login.js` | `test_auth.py`, `test_api.py` |
| FR-03 | AGRI-SRC-001 `server.py`, AGRI-SRC-007 `plots.html`, AGRI-SRC-010 `plots.js` | `test_api.py` |
| FR-04, FR-05 | AGRI-SRC-003 `health.py` | `test_health.py`, `test_api.py` |
| FR-06 | AGRI-DAT-001 `users.json`, AGRI-DAT-002 `plots.json`, AGRI-SRC-004 `storage.py` | `test_auth.py`, `test_health.py` |
| FR-07 | AGRI-SRC-005 `__init__.py`, AGRI-SRC-001 `server.py` | `test_api.py` |
| FR-08 | AGRI-SRC-002 `auth.py`, AGRI-SRC-001 `server.py`, AGRI-SRC-007 `plots.html`, AGRI-SRC-010 `plots.js` | `test_auth.py`, `test_api.py` |
