# CR-003: Require login for plot data and add a Log out button

> Change Request record, made from the CR Form template (AGRI-DOC-003). Submitted as GitHub Issue #8.

## 1. Request

| Field | Entry |
|---|---|
| CR ID | CR-003 |
| Title | Require login for plot data and add a Log out button |
| GitHub Issue | #8 |
| Requested by / role | Amir Abdela (Frontend Developer) |
| Date submitted | 2026-12-07 |
| Type | Defect + Enhancement |
| Priority | High |
| Affected CIs (ID, name, current version) | AGRI-SRC-001 server.py 1.1, AGRI-SRC-002 auth.py 1.0, AGRI-SRC-007 plots.html 1.0, AGRI-SRC-010 plots.js 1.1, AGRI-REQ-001 1.1, AGRI-DES-001 1.0 |

**Description of the change:**

1. **Defect:** in v1.0 the plot API (`/api/plots` and the health check) answers without a login. Anyone who knows the URL can read the plot data, which breaks FR-03.
2. **Enhancement:** there is no way to log out. Extension offices share computers, so the next person stays logged in as the previous user.

Requested change: the server must refuse plot requests without a valid session token (HTTP 401). Add `/api/logout` and a **Log out** button. The plot page must send the token and return to the login page when there is no valid session.

**Reason / justification:** Defect against FR-03, and a security and privacy need for shared computers.

## 2. Impact analysis

| Field | Entry |
|---|---|
| CIs to be changed (ID → new version) | AGRI-SRC-001 server.py 1.1 → 1.2; AGRI-SRC-002 auth.py 1.0 → 1.1; AGRI-SRC-007 plots.html 1.0 → 1.1; AGRI-SRC-010 plots.js 1.1 → 1.2; AGRI-REQ-001 1.1 → 1.2; AGRI-DES-001 1.0 → 1.1; AGRI-TST-001 test_auth.py 1.0 → 1.1; AGRI-TST-003 test_api.py 1.1 → 1.2 |
| Requirements affected | FR-03 clarified; new FR-08 (logout) |
| Documents to update | Requirements, UI mockup (Log out button), Change Log, CI Register |
| Tests to add or change | New tests: plot API returns 401 without or with an invalid token; logout invalidates the token (unit and API) |
| Estimated effort | About 3 hours |
| Risks / side effects | Medium. The change touches every plot request. Users of v1.0 must log in again after the upgrade. The CR changes three tracks (backend, frontend, documents), so it is a Level 2 change. |
| Analysed by | Ayanaw Mengesha (server, auth), Amir Abdela (pages), Anna Abdiyu (requirements, mockup) |

## 3. CCB decision

| Field | Entry |
|---|---|
| Decision | **Approved** |
| Reason / conditions | Approved as High priority. Must be merged after CR-002 and verified by the QA Lead before release v1.1. |
| Target release | v1.1 |
| Assigned to | Ayanaw Mengesha (API), Amir Abdela (UI), Anna Abdiyu (documents) |
| CCB members | Amanuel Yosef (chair), Anna Abdiyu, Ashenafi Mulugeta |
| Decision date | 2026-12-07 |

## 4. Implementation

| Field | Entry |
|---|---|
| Branch | `cr/CR-003-logout-session-guard` (created from `main`) |
| Pull request | The pull request from this branch (number recorded in the Change Log at closure) |
| Commits | `fix(AGRI-SRC-001): require login for plot API and add logout endpoint (CR-003)`; `feat(AGRI-SRC-007): add Log out button and session guard to plots page (CR-003)`; `docs(AGRI-DOC-004): record CR-003 in change log and CI register` |
| CIs changed (old → new version) | AGRI-SRC-001 server.py 1.1 → 1.2; AGRI-SRC-002 auth.py 1.0 → 1.1; AGRI-SRC-007 plots.html 1.0 → 1.1; AGRI-SRC-010 plots.js 1.1 → 1.2; AGRI-REQ-001 1.1 → 1.2; AGRI-DES-001 1.0 → 1.1; AGRI-TST-001 test_auth.py 1.0 → 1.1; AGRI-TST-003 test_api.py 1.1 → 1.2 |

## 5. Verification and closure

| Field | Entry |
|---|---|
| Tests run / result | Full test suite passed (25 tests). Manual check: opening plots.html without logging in returns to the login page; Log out works. |
| Verified by | Ashenafi Mulugeta (QA Lead) |
| Included in release | v1.1 |
| Change Log updated | Yes |
| Status | **Verified (awaiting merge)** |
