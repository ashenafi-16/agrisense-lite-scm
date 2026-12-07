# CR-002: Add Barley to the crop suitability rules

> Change Request record, made from the CR Form template (AGRI-DOC-003). Submitted as GitHub Issue #6.

## 1. Request

| Field | Entry |
|---|---|
| CR ID | CR-002 |
| Title | Add Barley to the crop suitability rules |
| GitHub Issue | #6 |
| Requested by / role | Anna Abdiyu (Requirements & UI Designer) |
| Date submitted | 2026-12-07 |
| Type | Enhancement |
| Priority | Medium |
| Affected CIs (ID, name, current version) | AGRI-SRC-003 health.py 1.1, AGRI-REQ-001 Requirements 1.0, AGRI-TST-002 test_health.py 1.1 |

**Description of the change:**

The plot list includes **P-004 Debre Berhan Barley Farm**, a highland barley farm, but the suitability engine only evaluates Teff, Wheat and Maize, so barley is never recommended. Requested change: add a Barley rule (NDVI ≥ 0.25, seasonal rainfall 400–1000 mm, soil pH 6.0–8.0) and update FR-05 in the requirements.

**Reason / justification:** Barley is a major highland crop in Ethiopia. A suitability list that leaves it out is incomplete for highland users such as the Debre Berhan farm.

## 2. Impact analysis

| Field | Entry |
|---|---|
| CIs to be changed (ID → new version) | AGRI-SRC-003 health.py 1.1 → 1.2; AGRI-REQ-001 Requirements 1.0 → 1.1; AGRI-TST-002 test_health.py 1.1 → 1.2 |
| Requirements affected | FR-05 (crop list extended) |
| Documents to update | Requirements (FR-05), Change Log, CI Register |
| Tests to add or change | New tests: Barley rule exists; P-004 is suitable for Barley |
| Estimated effort | About 1 hour |
| Risks / side effects | Low. The results for the existing crops do not change. |
| Analysed by | Ayanaw Mengesha (health.py) and Anna Abdiyu (requirements) |

## 3. CCB decision

| Field | Entry |
|---|---|
| Decision | **Approved** |
| Reason / conditions | Approved. Condition: implement after CR-001 is merged, because both CRs change health.py. The branch must start from the updated main to avoid a merge conflict. |
| Target release | v1.1 |
| Assigned to | Ayanaw Mengesha |
| CCB members | Amanuel Yosef (chair), Anna Abdiyu, Ashenafi Mulugeta |
| Decision date | 2026-12-07 |

## 4. Implementation

| Field | Entry |
|---|---|
| Branch | `cr/CR-002-barley-suitability` (created from `main`) |
| Pull request | The pull request from this branch (number recorded in the Change Log at closure) |
| Commits | `feat(AGRI-SRC-003): add Barley suitability rule (CR-002)`; `docs(AGRI-DOC-004): record CR-002 in change log and CI register` |
| CIs changed (old → new version) | AGRI-SRC-003 health.py 1.1 → 1.2; AGRI-REQ-001 Requirements 1.0 → 1.1; AGRI-TST-002 test_health.py 1.1 → 1.2 |

## 5. Verification and closure

| Field | Entry |
|---|---|
| Tests run / result | Full test suite passed (22 tests). Manual check: P-004 now lists Teff, Barley. |
| Verified by | Ashenafi Mulugeta (QA Lead) |
| Included in release | v1.1 |
| Change Log updated | Yes |
| Status | **Verified (awaiting merge)** |
