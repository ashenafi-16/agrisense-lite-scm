# Software Configuration Management Plan (SCMP)

**Project:** AgriSense Lite – Plot Health Checker (SCM Mini Project)
**Institution:** Addis Ababa Science and Technology University (AASTU), Department of Software Engineering
**Course:** Software Configuration Management – Group 5

| Field | Value |
|---|---|
| CI ID | AGRI-DOC-001 |
| Version | 1.0 |
| Status | Baselined in BL1 |
| Owner | Amanuel Yosef (SCM Manager) |
| Date | 2026-12-07 |
| Reference standard | IEEE Std 828-2012 (tailored for a 5-person student project) |

### Revision history

| Version | Date | Author | Change |
|---|---|---|---|
| 0.1 | 2026-12-07 | Amanuel Yosef | First draft, adapted from the earlier AgriSense SCMP |
| 1.0 | 2026-12-07 | Amanuel Yosef | Reviewed by the team and approved for Baseline 1 (BL1) |

---

## 1. Purpose and scope

### 1.1 Purpose
This plan defines how Group 5 identifies, controls, records and audits every artifact of the **AgriSense Lite** project. It answers four questions for every team member: *what* we put under control, *how* we name and version it, *who* may change it, and *how* a change is approved, built, released and verified.

### 1.2 Scope
AgriSense Lite is a deliberately small prototype of the larger AgriSense idea (satellite-based farm land intelligence). The assignment focuses on SCM processes, not programming complexity, so the product is limited to:

| Required by the brief | AgriSense Lite implementation |
|---|---|
| Login / authentication page | `index.html` login page checked against `users.json` |
| Main service / list page | "Farm plots" page listing plots from `plots.json` |
| One core functional action | **Check Plot Health**: computes NDVI = (NIR − Red)/(NIR + Red), gives a health status (Healthy / Moderate / Stressed) and suitable crops |
| Simple database or JSON file | `src/data/users.json` and `src/data/plots.json` |

Technology: Python 3 standard library (web server and logic) and plain HTML/CSS/JavaScript. No external packages are required.

This plan applies to all documents, source code, data files, tests and release records in the GitHub repository from project start until the final release v1.1 and Baseline 2 (BL2). Satellite pipelines, machine-learning models and the mobile client from the earlier AgriSense concept are **out of scope** for this project.

## 2. Roles and responsibilities

| Member | ID | SCM role | Responsibilities |
|---|---|---|---|
| Amanuel Yosef | ETS 0139/15 | **SCM Manager**, CCB chair | Owns this SCMP, the CI Register, Change Log and baseline records; manages the repository, branches, tags and GitHub Releases; assigns CR numbers |
| Ayanaw Mengesha | ETS 0180/15 | **Backend Developer** | Owns the server, Python modules and JSON data; implements backend CRs |
| Anna Abdiyu | ETS 0154/15 | **Requirements & UI Designer**, CCB member | Owns the requirements document and UI mockups; performs impact analysis for requirement changes |
| Amir Abdela | ETS 0143/15 | **Frontend Developer** | Owns HTML, CSS and JavaScript files; implements UI changes |
| Ashenafi Mulugeta | ETS 0173/15 | **QA Lead & Configuration Auditor**, CCB member | Owns the tests; verifies every CR before merge; leads the PCA and FCA audits |

**CCB:** Amanuel Yosef (chair), Anna Abdiyu and Ashenafi Mulugeta. The owner of the affected CI joins the meeting for impact discussion. A decision needs the chair plus at least one other CCB member. The CCB may meet in person or decide in the comments of the CR issue on GitHub.

## 3. Configuration identification

### 3.1 Selection criteria
An artifact becomes a CI if at least one of the following is true:

1. It is a required deliverable of the assignment (SCMP, CI Register, requirements, mockups, CR records, baseline records, release notes, audit report, final report).
2. Changing it changes the behaviour of the software (source code, data files, configuration).
3. It is needed to verify the software (test scripts).

Temporary files, editor settings and generated archives are **not** CIs and are excluded through `.gitignore`.

### 3.2 CI identifier scheme
Every CI has a permanent identifier of the form **`AGRI-<CAT>-<NNN>`**:

| Code | Category | Examples |
|---|---|---|
| DOC | SCM and project documents | SCMP, CI Register, Change Log, baseline records, audit report, README |
| REQ | Requirements | Requirements specification |
| DES | Design | UI mockups |
| SRC | Source code | `server.py`, `health.py`, HTML/CSS/JS files |
| DAT | Data (database) | `users.json`, `plots.json` |
| TST | Tests | unit tests, integration tests, audit script |
| CFG | Configuration | `.gitignore`, GitHub issue and pull-request templates |
| REL | Release records | release notes for v1.0 and v1.1 |

`NNN` is a three-digit sequence number within the category. Numbers are never reused, even if a CI is retired.

### 3.3 Naming conventions

| Artifact | Convention | Example |
|---|---|---|
| Documents | `<CI ID>_<Title_With_Underscores>.md` stored in a `docs/` sub-folder by type | `docs/scmp/AGRI-DOC-001_SCMP.md` |
| Release notes | `releases/v<X.Y>/<CI ID>_Release_Notes_v<X.Y>.md` | `releases/v1.0/AGRI-REL-001_Release_Notes_v1.0.md` |
| Python code | lowercase `snake_case.py` | `src/agrisense/health.py` |
| Web files | lowercase names in `src/web/` | `src/web/js/plots.js` |
| Data files | lowercase `.json` in `src/data/` | `src/data/plots.json` |
| Tests | `test_<module>.py` in `tests/` | `tests/test_health.py` |
| CR records | `CR-<NNN>_<Short_Title>.md` | `CR-001_Validate_Health_Input.md` |
| Branches | `feature/<name>`, `cr/CR-<NNN>-<name>`, `release/v<X.Y>` | `cr/CR-002-barley-suitability` |
| Tags | Baselines `BL1`, `BL2`; releases `v1.0`, `v1.1` | `git tag -a BL1` |

**Identification inside each file.** Every CI carries its ID and version so that it can be audited without the register:

- Markdown documents: a `CI ID` / `Version` row in the metadata table at the top.
- Code and web files: a first-line comment `CI ID: AGRI-SRC-003 | Version: 1.2`.
- JSON data files: a `_meta` object with `ci_id` and `version`.

### 3.4 Repository structure

```
/docs        SCM documents (scmp, ci-register, requirements, design,
             change-control, baselines, audit, reports)
/src         application source code, web pages and JSON data
/tests       automated tests and the configuration audit script
/releases    release notes for each release (v1.0, v1.1)
/.github     change-request issue template and pull-request template
README.md    project overview, how to run, links to all documents
```

## 4. Versioning rules

**4.1 CI versions** use two parts, **MAJOR.MINOR**:

- **0.x** – draft, under development, not yet baselined or released (for example 0.1, 0.2).
- **1.0** – the first approved version, when the CI enters a baseline or a release.
- **MINOR + 1** (1.0 → 1.1) – any approved change to a baselined or released CI, normally through a CR.
- **MAJOR + 1** (1.x → 2.0) – a complete rewrite or an incompatible change, or a register restructured for a new baseline.

The version in the file header, in the CI Register and in the baseline record must always be identical. The PCA checks this.

**4.2 Product (release) versions** follow the same MAJOR.MINOR form and are shown in the application footer (`/api/version`):

- **v1.0** – first working system.
- **v1.1** – v1.0 plus the approved CRs. These are compatible fixes and additions, so MINOR is incremented.

The product version is stored in `src/agrisense/__init__.py` (`__version__`).

## 5. Branching model

| Branch | Purpose | Created from | Merged into |
|---|---|---|---|
| `main` | Stable history; holds baselines and releases only | – | – |
| `feature/<name>` | Planned new functionality from the requirements | `main` | `main` through a pull request |
| `cr/CR-<NNN>-<name>` | Implementation of one approved Change Request | `main` | `main` through a pull request |
| `release/v<X.Y>` | Release preparation: version number, release notes, records | `main` | `main` through a pull request |

**Rules:**

1. Up to BL1, the SCM Manager commits the repository setup directly to `main`. After BL1, nobody pushes directly to `main`; every change arrives through a pull request (PR). Where the GitHub plan allows, a branch protection rule enforces this.
2. Every PR uses the PR template. It names the CIs changed, the CR or requirement implemented, and confirms that the tests pass and the CI headers and register were updated.
3. A PR should be reviewed by at least one member other than its author. The QA Lead must confirm the tests pass before a `cr/` or `release/` PR is merged.
4. PRs are merged with a merge commit (no squash), so the branch history stays visible as evidence.
5. Commit messages follow `type(CI-ID): description`, for example `fix(AGRI-SRC-003): validate NIR/Red readings (CR-001)`. Types: `feat`, `fix`, `docs`, `test`, `chore`, `release`.
6. Merged branches are kept, not deleted, as evidence for the audit.

## 6. Change control process

### 6.1 When a CR is required
- **CR required:** any change to a CI that is part of a baseline or a published release, for example the SCMP, the requirements, the mockups, or any code, data or test file after release v1.0.
- **No CR required:** work on draft (0.x) CIs in feature branches, and the SCM Manager's routine updates to status-accounting records (CI Register, Change Log, README, release notes). Those updates still go through a PR after BL1.

### 6.2 Procedure

| Step | Who | What happens | Record |
|---|---|---|---|
| 1. Submit | Any member or stakeholder | Opens a GitHub Issue with the *Change Request* template: description, reason, affected CIs, priority | GitHub Issue; Change Log row "Submitted" |
| 2. Identify | SCM Manager | Assigns the next number `CR-NNN` and creates the CR record from the CR Form (AGRI-DOC-003) | `docs/change-control/requests/CR-NNN_*.md` |
| 3. Analyse impact | CI owner(s) | Lists affected CIs, effort, risks, tests and documents to update | CR record, section 2 |
| 4. Decide | CCB | **Approved**, **Rejected** or **Deferred**, with reason and target release | CR record, section 3; Change Log |
| 5. Implement | Assigned developer | Creates `cr/CR-NNN-<name>` from `main`, makes the change, bumps CI versions and headers, updates the register | Commits referencing `CR-NNN` |
| 6. Verify | QA Lead | Runs all tests and checks the change against the CR; adds tests for the CR | PR checklist; CR record, section 5 |
| 7. Merge and close | SCM Manager | Merges the PR (`Closes #issue`), updates the Change Log, and includes the CR in the next release | Merged PR; Change Log "Closed" |

### 6.3 Change Log
The Change Log (AGRI-DOC-004) has one row per CR: ID, date, title, type, requester, affected CIs, CCB decision, branch and PR, new CI versions, target release and status. It is the single summary of all changes.

## 7. Baseline management

Two baselines are planned, as required by the assignment:

| Baseline | Tag | When | Contents |
|---|---|---|---|
| **BL1 – Initial baseline** | `BL1` | After repository setup and approval of the planning documents | Repository structure, README, SCMP, requirements, UI mockups, CR form, Change Log, CI Register, configuration templates |
| **BL2 – Product baseline** | `BL2` | After the CRs are implemented and the audit has passed | Working prototype (all source, data and tests), CR fixes, all documents updated, audit report, release notes |

**Procedure for creating a baseline:**

1. The SCM Manager announces the freeze. No further merges happen until the tag is created.
2. The CIs are verified: a team review for BL1; for BL2, the tests plus the configuration audit (PCA and FCA).
3. The CI Register is updated so that every included CI shows the status "Baselined" and its version.
4. A one-page **Baseline Record** (AGRI-DOC-005 for BL1, AGRI-DOC-006 for BL2) lists the CIs, versions, verification and approvals.
5. An **annotated Git tag** (`git tag -a BL1 -m "..."`) is created on the approved commit and pushed.

Baseline tags are never moved or deleted. After a baseline, its CIs change only through section 6.

## 8. Release management

| Release | Tag | Contents |
|---|---|---|
| **v1.0** | `v1.0` | Initial working system: login, plot list, Check Plot Health, JSON database |
| **v1.1** | `v1.1` | v1.0 plus the approved CRs (CR-001, CR-002, CR-003) |

Release steps:

1. Create `release/vX.Y` from `main`.
2. Set `__version__`, promote the CI versions (0.x → 1.0 for the first release), and write the release notes in `releases/vX.Y/`.
3. Merge through a PR.
4. Create the annotated tag `vX.Y`.
5. Publish a **GitHub Release** for the tag, using the release notes as the description and attaching the source archive.

## 9. Configuration status accounting

The current state of every CI is recorded in the **CI Register** (AGRI-DOC-002), updated at each baseline, release and merged CR. The state of every change is recorded in the **Change Log** (AGRI-DOC-004), the CR records and the GitHub Issues. Baseline records, release notes, GitHub Releases, pull requests, tags and the Git log complete the history.

## 10. Configuration audits

Before BL2 and release v1.1 the QA Lead and the SCM Manager run two audits:

- **Physical Configuration Audit (PCA):** the documents match the repository; every CI exists at its registered path; CI names follow section 3; versions in files, the CI Register and the baseline record are consistent; and the required folders exist.
- **Functional Configuration Audit (FCA):** every approved CR is implemented, tested and closed; every functional requirement is covered by a passing test or a manual check.

The script `tests/config_audit.py` automates the PCA checks and runs the test suite. Manual checks are added to it. Results are written in the Configuration Audit Report (AGRI-DOC-007, 2–3 pages). Non-conformances must be fixed, or accepted by the CCB, before BL2 is tagged.

## 11. Tools

| Purpose | Tool |
|---|---|
| Version control | Git |
| Hosting, issues (CRs), pull requests, tags, releases | GitHub |
| Documents | Markdown (rendered by GitHub) |
| Mockups | SVG wireframes; Visual Studio Code as the editor |
| Implementation | Python 3 (standard library), HTML, CSS, JavaScript |
| Testing | Python `unittest`; `tests/config_audit.py` for the audit |

The GitHub repository is the master copy; every member keeps a clone as a backup.
