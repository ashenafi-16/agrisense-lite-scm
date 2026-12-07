# Baseline Record – BL2 (Product Baseline)

| CI ID | AGRI-DOC-006 | Version | 1.0 |
|---|---|---|---|
| Baseline | **BL2 – Working prototype + CR fixes** | Git tags | `BL2` and `v1.1` (same commit on `main`) |
| Date | 2026-12-07 | Prepared by | Amanuel Yosef (SCM Manager) |

**1. Purpose and changes since BL1.** BL2 freezes the working prototype and all SCM records; it is delivered as release **v1.1** and replaces `BL1`. Since BL1: prototype built on two `feature/` branches and released as **v1.0**; **CR-001** (input validation), **CR-002** (Barley rule) and **CR-003** (login guard, logout) merged from `cr/` branches; PCA and FCA audit passed (AGRI-DOC-007).

**2. Contents (32 CIs).** Full names and paths are in the CI Register (AGRI-DOC-002 v2.0); CR records, mockup images and audit screenshots belong to AGRI-DOC-004, AGRI-DES-001 and AGRI-DOC-007.

| CI ID | CI name | Ver. | CI ID | CI name | Ver. |
|---|---|---|---|---|---|
| AGRI-DOC-001 | SCM Plan | 1.0 | AGRI-SRC-005 | `__init__.py` | 1.1 |
| AGRI-DOC-002 | CI Register | 2.0 | AGRI-SRC-006 | `index.html` | 1.0 |
| AGRI-DOC-003 | CR Form | 1.0 | AGRI-SRC-007 | `plots.html` | 1.1 |
| AGRI-DOC-004 | Change Log | 1.4 | AGRI-SRC-008 | `style.css` | 1.0 |
| AGRI-DOC-005 | BL1 Record | 1.0 | AGRI-SRC-009 | `login.js` | 1.0 |
| AGRI-DOC-006 | BL2 Record | 1.0 | AGRI-SRC-010 | `plots.js` | 1.2 |
| AGRI-DOC-007 | Audit Report | 1.0 | AGRI-DAT-001 | `users.json` | 1.0 |
| AGRI-DOC-008 | Final Report | 1.0 | AGRI-DAT-002 | `plots.json` | 1.0 |
| AGRI-DOC-009 | README | 1.2 | AGRI-TST-001 | `test_auth.py` | 1.1 |
| AGRI-REQ-001 | Requirements | 1.2 | AGRI-TST-002 | `test_health.py` | 1.2 |
| AGRI-DES-001 | UI Mockups | 1.1 | AGRI-TST-003 | `test_api.py` | 1.2 |
| AGRI-SRC-001 | `server.py` | 1.2 | AGRI-TST-004 | `config_audit.py` | 1.0 |
| AGRI-SRC-002 | `auth.py` | 1.1 | AGRI-CFG-001 | `.gitignore` | 1.0 |
| AGRI-SRC-003 | `health.py` | 1.2 | AGRI-CFG-002 | CR issue template | 1.0 |
| AGRI-SRC-004 | `storage.py` | 1.0 | AGRI-CFG-003 | PR template | 1.0 |
| AGRI-REL-001 | Release Notes v1.0 | 1.0 | AGRI-REL-002 | Release Notes v1.1 | 1.0 |

**3. Verification before tagging.** ✔ Tests: 25 of 25 pass. ✔ `tests/config_audit.py`: all PCA and FCA checks pass. ✔ All CRs approved, implemented, verified and closed. ✔ Versions above equal the CI Register and file headers.

**4. Approval of BL2**

| SCM Manager | Requirements & UI Designer (CCB) | QA Lead & Auditor (CCB) |
|---|---|---|
| Amanuel Yosef | Anna Abdiyu | Ashenafi Mulugeta |
| Signature / date: | Signature / date: | Signature / date: |
