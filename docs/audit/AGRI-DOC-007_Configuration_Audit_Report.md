# Configuration Audit Report (PCA and FCA)

| CI ID | AGRI-DOC-007 | Version | 1.0 |
|---|---|---|---|
| Audited configuration | Branch `release/v1.1` (candidate for **BL2** and **v1.1**) | Audit date | 2026-12-07 |
| Lead auditor | Ashenafi Mulugeta (QA Lead) | Co-auditor | Amanuel Yosef (SCM Manager) |
| Result | **Passed – no non-conformances; 4 observations** | Standard | SCMP section 10 |

## 1. Purpose and method
Before BL2 is tagged, the audit confirms that the repository contains exactly what the documents say (**Physical Configuration Audit, PCA**) and that the product does what the requirements and the approved change requests say (**Functional Configuration Audit, FCA**). Two methods were used:

1. **Automated:** `python tests/config_audit.py` (AGRI-TST-004) reads the CI Register, Change Log, requirements and BL2 record, compares them with the files and their headers, and runs the test suite. Result: **22 of 22 checks passed**. Anyone can repeat the audit with the same command.
2. **Manual:** inspection of branches, tags and history, and a browser walkthrough. Release v1.0 and the v1.1 candidate were run side by side to compare the effect of each CR.

## 2. Physical Configuration Audit (PCA)

| # | Check | Method | Result |
|---|---|---|---|
| P-1 | Required folders `/docs`, `/src`, `/tests`, `/releases` exist | Script | **Pass** |
| P-2 | **CIs properly named:** CI IDs follow `AGRI-<CAT>-<NNN>` and are unique; file names follow SCMP section 3.3 | Script | **Pass** (32 CIs) |
| P-3 | **Documents match repository:** every registered CI exists at its path, and every file in `git ls-files` is a registered CI or a record of one (CR records, mockup images, screenshots) | Script | **Pass** (32 of 32) |
| P-4 | **Version numbers consistent:** each file header shows its own CI ID and the register version; the BL2 record lists every CI with the same version | Script | **Pass** |
| P-5 | **Version numbers consistent:** product version 1.1 in `__init__.py` = latest folder `releases/v1.1` = release notes = footer | Script + manual | **Pass** |
| P-6 | Branch names follow SCMP section 5 (`feature/…`, `cr/CR-NNN-…`, `release/vX.Y`) | `git branch -a` | **Pass** |
| P-7 | Tags `BL1` and `v1.0` exist and are annotated; GitHub Release v1.0 has its notes | `git tag -n` | **Pass** |
| P-8 | Commit messages follow `type(CI-ID): description`; every CR commit names its CR | `git log` | **Pass** |

## 3. Functional Configuration Audit (FCA)

### 3.1 Change requests implemented

| CR | Req. | Automated evidence | Manual check: v1.0 → v1.1 | Result |
|---|---|---|---|---|
| CR-001 Validate readings | FR-04 | `test_health` validation tests; `test_api` HTTP 400 tests | P-005: HTTP 500 → HTTP 400 "NIR and Red are both 0". NIR = 5: "Healthy" → HTTP 400 "must be between 0 and 1" | **Pass** |
| CR-002 Barley rule | FR-05 | `test_barley_rule_exists`, `test_debre_berhan_suits_barley` | P-004 crops: "Teff" → "Teff, Barley" | **Pass** |
| CR-003 Login guard + logout | FR-03, FR-08 | `test_plots_require_login`, `test_logout_endpoint`, `test_logout_ends_session` | `/api/plots` without login: 200 → 401; **Log out** returns to login and the old session is refused | **Pass** |

All three CRs are **Approved** and **Closed** in the Change Log; each has a CR record and a GitHub Issue and was merged through its own pull request.

### 3.2 Features match the requirements

| Req. | Feature | Tests | Manual (browser) | Result |
|---|---|---|---|---|
| FR-01 | Login with a valid account | `test_auth`, `test_api` | `farmer1` logs in; plots page opens | **Pass** |
| FR-02 | Invalid login rejected | `test_auth`, `test_api` | "Invalid username or password" | **Pass** |
| FR-03 | Plot list for logged-in users only | `test_api` | 5 plots; redirect to login without a session | **Pass** |
| FR-04 | Check Plot Health (NDVI, status, validation) | `test_health`, `test_api` | P-004 → NDVI 0.273, Stressed | **Pass** |
| FR-05 | Suitable crops | `test_health`, `test_api` | P-004 → Teff, Barley | **Pass** |
| FR-06 | JSON database, hashed passwords | `test_auth`, `test_health` | No plain-text passwords in `users.json` | **Pass** |
| FR-07 | Version shown | `test_api` | Footer shows "v1.1" | **Pass** |
| FR-08 | Logout | `test_auth`, `test_api` | Old token refused after logout | **Pass** |

Automated test suite: **25 of 25 tests pass**; all 8 functional requirements are covered by at least one test. Screenshots of the manual checks (v1.1 candidate):

| Login rejected (FR-02) | Health check with Barley (FR-04, FR-05, CR-002) | Invalid reading rejected (FR-04, CR-001) |
|---|---|---|
| ![](evidence/fca-01-login-rejected.png) | ![](evidence/fca-02-health-check-barley.png) | ![](evidence/fca-03-invalid-reading-rejected.png) |

## 4. Findings
**Non-conformances:** none. **Observations** (recommendations that do not block BL2):

| # | Observation | Recommendation |
|---|---|---|
| O-1 | "No direct pushes to `main` after BL1" is a team rule, not a technical block. | Turn on branch protection for `main` if the GitHub plan allows it. |
| O-2 | SCMP section 5 asks for each PR to be reviewed by a second member. | Each merged PR should show an approval from someone other than its author. |
| O-3 | The crop thresholds are illustrative (requirements, section 6). | Validate them with an agronomist before real use. |
| O-4 | Salted SHA-256 and in-memory sessions suit a demonstration only. | Use a slow password hash and persistent sessions in a future version. |

## 5. Conclusion and sign-off
The `release/v1.1` configuration is complete and consistent: the documents match the repository, all CIs are correctly named and versioned, the three CRs are implemented and closed, and the features meet the requirements. The auditors recommend tagging the merged commit as **BL2** and **v1.1**.

| Role | Name | Signature / date |
|---|---|---|
| Lead auditor (QA Lead) | Ashenafi Mulugeta | |
| SCM Manager | Amanuel Yosef | |
