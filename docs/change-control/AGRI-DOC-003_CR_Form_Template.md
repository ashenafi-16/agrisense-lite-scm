# Change Request (CR) Form – Template

| Field | Value |
|---|---|
| CI ID | AGRI-DOC-003 |
| Version | 1.0 |
| Owner | Amanuel Yosef (SCM Manager) |
| Date | 2026-12-07 |

> **How to use:** open a GitHub Issue with the **Change Request** template. The SCM Manager then copies this form to `docs/change-control/requests/CR-NNN_<Short_Title>.md` and fills it in as the CR moves through the process in SCMP section 6. Sections 1–3 are completed **before** any work starts. Sections 4–5 are completed during implementation and verification.

---

## 1. Request (completed by the requester)

| Field | Entry |
|---|---|
| CR ID | CR-NNN *(assigned by the SCM Manager)* |
| Title | |
| GitHub Issue | # |
| Requested by / role | |
| Date submitted | |
| Type | ☐ Defect ☐ Enhancement ☐ Documentation |
| Priority | ☐ High ☐ Medium ☐ Low |
| Affected CIs (ID, name, current version) | |

**Description of the change:**

**Reason / justification (problem observed, requirement, stakeholder need):**

## 2. Impact analysis (completed by the CI owner)

| Field | Entry |
|---|---|
| CIs to be changed (ID → new version) | |
| Requirements affected | |
| Documents to update | |
| Tests to add or change | |
| Estimated effort | |
| Risks / side effects | |
| Analysed by / date | |

## 3. CCB decision

| Field | Entry |
|---|---|
| Decision | ☐ Approved ☐ Rejected ☐ Deferred |
| Reason / conditions | |
| Target release | |
| Assigned to | |
| CCB members | |
| Decision date | |

## 4. Implementation (completed by the developer)

| Field | Entry |
|---|---|
| Branch | `cr/CR-NNN-<short-name>` |
| Pull request | # |
| Commits | |
| CIs changed (old → new version) | |

## 5. Verification and closure (completed by the QA Lead and SCM Manager)

| Field | Entry |
|---|---|
| Tests run / result | |
| Verified by / date | |
| Included in release | |
| Change Log updated | ☐ Yes |
| Status | ☐ Submitted ☐ Approved ☐ In progress ☐ Verified ☐ Closed ☐ Rejected |
