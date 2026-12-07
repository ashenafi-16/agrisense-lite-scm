# CR-001: Validate NIR/Red readings in Check Plot Health

> Change Request record, made from the CR Form template (AGRI-DOC-003). Submitted as GitHub Issue #4.

## 1. Request

| Field | Entry |
|---|---|
| CR ID | CR-001 |
| Title | Validate NIR/Red readings in Check Plot Health |
| GitHub Issue | #4 |
| Requested by / role | Ashenafi Mulugeta (QA Lead) |
| Date submitted | 2026-12-07 |
| Type | Defect |
| Priority | High |
| Affected CIs (ID, name, current version) | AGRI-SRC-003 health.py 1.0, AGRI-SRC-001 server.py 1.0, AGRI-SRC-010 plots.js 1.0 |

**Description of the change:**

While testing release v1.0, two faults were found in the core action **Check Plot Health**:

1. Readings outside the valid reflectance range are accepted. For example, NIR = 5 and Red = 0.1 give NDVI 0.961 and the status *Healthy*, which is a wrong result.
2. Plot **P-005 (Adama Demo Plot)** has a missing sensor reading (NIR = Red = 0). Checking it divides by zero, the server answers HTTP 500, and the page only shows "Health check failed".

Requested change: validate the readings before calculating NDVI (numbers only, between 0 and 1, not both 0). Return HTTP 400 with a clear explanation, and show that explanation on the page.

**Reason / justification:** Release v1.0 does not meet FR-04, which says invalid readings shall be rejected with a clear message. A wrong "Healthy" result could mislead a farmer.

## 2. Impact analysis

| Field | Entry |
|---|---|
| CIs to be changed (ID → new version) | AGRI-SRC-003 health.py 1.0 → 1.1; AGRI-SRC-001 server.py 1.0 → 1.1; AGRI-SRC-010 plots.js 1.0 → 1.1; AGRI-TST-002 test_health.py 1.0 → 1.1; AGRI-TST-003 test_api.py 1.0 → 1.1 |
| Requirements affected | None. The change makes the software meet the existing FR-04. |
| Documents to update | Change Log, CI Register |
| Tests to add or change | New tests for out-of-range, zero and non-number readings; API tests for HTTP 400 on invalid input and on plot P-005 |
| Estimated effort | About 2 hours |
| Risks / side effects | Low. Valid readings give exactly the same results as before. |
| Analysed by | Ayanaw Mengesha (owner of health.py and server.py) |

## 3. CCB decision

| Field | Entry |
|---|---|
| Decision | **Approved** |
| Reason / conditions | Approved as High priority, because it is a defect against FR-04 and gives misleading output. |
| Target release | v1.1 |
| Assigned to | Ayanaw Mengesha (backend), Amir Abdela (plots.js) |
| CCB members | Amanuel Yosef (chair), Anna Abdiyu, Ashenafi Mulugeta |
| Decision date | 2026-12-07 |

## 4. Implementation

| Field | Entry |
|---|---|
| Branch | `cr/CR-001-validate-health-input` (created from `main`) |
| Pull request | The pull request from this branch (number recorded in the Change Log at closure) |
| Commits | `fix(AGRI-SRC-003): validate NIR/Red readings before NDVI (CR-001)`; `docs(AGRI-DOC-004): record CR-001 in change log and CI register` |
| CIs changed (old → new version) | AGRI-SRC-003 health.py 1.0 → 1.1; AGRI-SRC-001 server.py 1.0 → 1.1; AGRI-SRC-010 plots.js 1.0 → 1.1; AGRI-TST-002 test_health.py 1.0 → 1.1; AGRI-TST-003 test_api.py 1.0 → 1.1 |

## 5. Verification and closure

| Field | Entry |
|---|---|
| Tests run / result | Full test suite passed (20 tests). Manual check: P-005 now shows "Invalid reading: NIR and Red are both 0 (missing sensor data)". |
| Verified by | Ashenafi Mulugeta (QA Lead) |
| Included in release | v1.1 |
| Change Log updated | Yes |
| Status | **Verified (awaiting merge)** |
