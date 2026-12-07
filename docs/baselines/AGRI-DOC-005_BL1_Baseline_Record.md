# Baseline Record – BL1 (Initial Baseline)

| CI ID | AGRI-DOC-005 | Version | 1.0 |
|---|---|---|---|
| Baseline | **BL1 – Repository setup + initial documents + CI list** | Git tag | `BL1` (annotated tag on `main`) |
| Date | 2026-12-07 | Prepared by | Amanuel Yosef (SCM Manager) |

**1. Purpose.** BL1 freezes the agreed starting point of the project: the repository structure, the SCM plan, the requirements, the UI design and the change-control tools. Development of the prototype starts from this baseline. From now on, the CIs below change only through an approved Change Request (SCMP section 6).

**2. Contents (11 CIs)**

| CI ID | CI name | Version | Location |
|---|---|---|---|
| AGRI-DOC-001 | Software Configuration Management Plan | 1.0 | `docs/scmp/` |
| AGRI-DOC-002 | CI Register | 1.0 | `docs/ci-register/` |
| AGRI-DOC-003 | Change Request Form (template) | 1.0 | `docs/change-control/` |
| AGRI-DOC-004 | Change Log | 1.0 | `docs/change-control/` |
| AGRI-DOC-005 | Baseline Record BL1 (this document) | 1.0 | `docs/baselines/` |
| AGRI-DOC-009 | README (project overview) | 1.0 | `README.md` |
| AGRI-REQ-001 | Requirements Specification | 1.0 | `docs/requirements/` |
| AGRI-DES-001 | UI Mockups (login, plots) | 1.0 | `docs/design/` |
| AGRI-CFG-001 | Git ignore rules | 1.0 | `.gitignore` |
| AGRI-CFG-002 | GitHub CR issue template | 1.0 | `.github/ISSUE_TEMPLATE/` |
| AGRI-CFG-003 | GitHub pull request template | 1.0 | `.github/` |

The required folders `/docs`, `/src`, `/tests` and `/releases` are in place. The source, data and test CIs are listed in the CI Register with the status *Planned*.

**3. Verification before tagging.**
✔ Every document above carries its CI ID and version 1.0 in its header, matching the CI Register. ✔ File names follow the SCMP naming conventions (`<CI ID>_<Title>.md`). ✔ The required folders exist. ✔ The SCMP, requirements and mockups were reviewed by the team.

**4. Approval**

| Role | Name | Decision | Signature / date |
|---|---|---|---|
| SCM Manager | Amanuel Yosef | Approve BL1 | |
| Requirements & UI Designer (CCB) | Anna Abdiyu | Approve BL1 | |
| QA Lead (CCB) | Ashenafi Mulugeta | Approve BL1 | |
