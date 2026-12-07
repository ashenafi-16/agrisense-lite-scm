# Configuration Item (CI) Register

| Field | Value |
|---|---|
| CI ID | AGRI-DOC-002 |
| Version | 2.0 |
| Owner | Amanuel Yosef (SCM Manager) |
| Date | 2026-12-07 |
| Reflects | BL2 |

This register lists every configuration item (CI) of AgriSense Lite with its current version, owner, category and status. It is updated at each baseline, each release and each merged change request (SCMP sections 3 and 9). The version in this table must equal the version written inside the file. `tests/config_audit.py` checks this.

**Categories:** DOC = SCM/project document, REQ = requirements, DES = design, SRC = source code, DAT = data (JSON database), TST = test, CFG = configuration, REL = release record. **Status values:** Planned, Baselined (BL1/BL2), Released (v1.0), Changed by CR-NNN, Active record (SCM records that the SCM Manager keeps up to date).

## 1. Configuration items

| CI ID | CI name | Category | Location | Version | Owner | Status |
|---|---|---|---|---|---|---|
| AGRI-DOC-001 | Software Configuration Management Plan | DOC | `docs/scmp/AGRI-DOC-001_SCMP.md` | 1.0 | Amanuel Yosef | Baselined (BL2) |
| AGRI-DOC-002 | CI Register | DOC | `docs/ci-register/AGRI-DOC-002_CI_Register.md` | 2.0 | Amanuel Yosef | Baselined (BL2) |
| AGRI-DOC-003 | Change Request Form (template) | DOC | `docs/change-control/AGRI-DOC-003_CR_Form_Template.md` | 1.0 | Amanuel Yosef | Baselined (BL2) |
| AGRI-DOC-004 | Change Log | DOC | `docs/change-control/AGRI-DOC-004_Change_Log.md` | 1.4 | Amanuel Yosef | Baselined (BL2) |
| AGRI-DOC-005 | Baseline Record BL1 | DOC | `docs/baselines/AGRI-DOC-005_BL1_Baseline_Record.md` | 1.0 | Amanuel Yosef | Baselined (BL2) |
| AGRI-DOC-006 | Baseline Record BL2 | DOC | `docs/baselines/AGRI-DOC-006_BL2_Baseline_Record.md` | 1.0 | Amanuel Yosef | Baselined (BL2) |
| AGRI-DOC-007 | Configuration Audit Report | DOC | `docs/audit/AGRI-DOC-007_Configuration_Audit_Report.md` | 1.0 | Ashenafi Mulugeta | Baselined (BL2) |
| AGRI-DOC-008 | Final Project Report | DOC | `docs/reports/AGRI-DOC-008_Final_Project_Report.md` | 1.0 | Amanuel Yosef | Baselined (BL2) |
| AGRI-DOC-009 | README (project overview) | DOC | `README.md` | 1.2 | Amanuel Yosef | Baselined (BL2) |
| AGRI-REQ-001 | Requirements Specification | REQ | `docs/requirements/AGRI-REQ-001_Requirements.md` | 1.2 | Anna Abdiyu | Baselined (BL2) |
| AGRI-DES-001 | UI Mockups (login, plots) | DES | `docs/design/AGRI-DES-001_UI_Mockups.md` | 1.1 | Anna Abdiyu | Baselined (BL2) |
| AGRI-SRC-001 | Web server and API | SRC | `src/server.py` | 1.2 | Ayanaw Mengesha | Baselined (BL2) |
| AGRI-SRC-002 | Authentication module | SRC | `src/agrisense/auth.py` | 1.1 | Ayanaw Mengesha | Baselined (BL2) |
| AGRI-SRC-003 | Plot health check (core action) | SRC | `src/agrisense/health.py` | 1.2 | Ayanaw Mengesha | Baselined (BL2) |
| AGRI-SRC-004 | JSON storage module | SRC | `src/agrisense/storage.py` | 1.0 | Ayanaw Mengesha | Baselined (BL2) |
| AGRI-SRC-005 | Package and product version | SRC | `src/agrisense/__init__.py` | 1.1 | Ayanaw Mengesha | Baselined (BL2) |
| AGRI-SRC-006 | Login page | SRC | `src/web/index.html` | 1.0 | Amir Abdela | Baselined (BL2) |
| AGRI-SRC-007 | Plot list page | SRC | `src/web/plots.html` | 1.1 | Amir Abdela | Baselined (BL2) |
| AGRI-SRC-008 | Stylesheet | SRC | `src/web/css/style.css` | 1.0 | Anna Abdiyu | Baselined (BL2) |
| AGRI-SRC-009 | Login script | SRC | `src/web/js/login.js` | 1.0 | Amir Abdela | Baselined (BL2) |
| AGRI-SRC-010 | Plot list and health check script | SRC | `src/web/js/plots.js` | 1.2 | Amir Abdela | Baselined (BL2) |
| AGRI-DAT-001 | User database (JSON) | DAT | `src/data/users.json` | 1.0 | Ayanaw Mengesha | Baselined (BL2) |
| AGRI-DAT-002 | Plot database (JSON) | DAT | `src/data/plots.json` | 1.0 | Ayanaw Mengesha | Baselined (BL2) |
| AGRI-TST-001 | Login unit tests | TST | `tests/test_auth.py` | 1.1 | Ashenafi Mulugeta | Baselined (BL2) |
| AGRI-TST-002 | Health check unit tests | TST | `tests/test_health.py` | 1.2 | Ashenafi Mulugeta | Baselined (BL2) |
| AGRI-TST-003 | API integration tests | TST | `tests/test_api.py` | 1.2 | Ashenafi Mulugeta | Baselined (BL2) |
| AGRI-TST-004 | Configuration audit script | TST | `tests/config_audit.py` | 1.0 | Ashenafi Mulugeta | Baselined (BL2) |
| AGRI-CFG-001 | Git ignore rules | CFG | `.gitignore` | 1.0 | Amanuel Yosef | Baselined (BL2) |
| AGRI-CFG-002 | GitHub CR issue template | CFG | `.github/ISSUE_TEMPLATE/change_request.md` | 1.0 | Amanuel Yosef | Baselined (BL2) |
| AGRI-CFG-003 | GitHub pull request template | CFG | `.github/pull_request_template.md` | 1.0 | Amanuel Yosef | Baselined (BL2) |
| AGRI-REL-001 | Release Notes v1.0 | REL | `releases/v1.0/AGRI-REL-001_Release_Notes_v1.0.md` | 1.0 | Amanuel Yosef | Baselined (BL2) |
| AGRI-REL-002 | Release Notes v1.1 | REL | `releases/v1.1/AGRI-REL-002_Release_Notes_v1.1.md` | 1.0 | Amanuel Yosef | Baselined (BL2) |

Controlled CIs: **32**.

## 2. Baselines and releases

| Name | Type | Git tag | Contents |
|---|---|---|---|
| BL1 | Baseline | `BL1` | Repository setup, planning documents, CI list |
| v1.0 | Release | `v1.0` | Initial working system (GitHub Release with release notes) |
| v1.1 | Release | `v1.1` | v1.0 + CR-001, CR-002, CR-003 (GitHub Release with release notes) |
| BL2 | Baseline | `BL2` | Working prototype + CR fixes, audited |

## 3. Change requests

Change requests and their effect on CI versions are recorded in the Change Log ([AGRI-DOC-004](../change-control/AGRI-DOC-004_Change_Log.md)): CR-001, CR-002, CR-003.

## 4. Revision history

| Version | Change |
|---|---|
| 1.0 | Initial register; planning CIs baselined in BL1, product CIs planned |
| 1.1 | Release v1.0: source, data and test CIs promoted to 1.0 and released |
| 1.2 | CR-001 implemented (health.py, server.py, plots.js, tests) |
| 1.3 | CR-002 implemented (health.py, requirements, tests) |
| 1.4 | CR-003 implemented (server, auth, plots page, requirements, mockups, tests) |
| 2.0 | Baseline BL2 and release v1.1: all CIs baselined; audit and final reports added |
