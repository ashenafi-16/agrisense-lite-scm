# Final Project Report – AgriSense Lite SCM Mini Project

| Field | Value |
|---|---|
| CI ID | AGRI-DOC-008 |
| Version | 1.0 |
| Course | Software Configuration Management, AASTU Department of Software Engineering |
| Group | Group 5 |
| Date | 2026-12-07 |

## 1. Introduction
This report summarises how Group 5 applied Software Configuration Management (SCM) to a small software project, **AgriSense Lite**, using Git, GitHub and a set of SCM documents. The product is intentionally simple: a login page, a farm plot list, one core action (**Check Plot Health**, which computes NDVI from satellite reflectance and suggests suitable crops) and a JSON database. As the brief requires, the emphasis is on the SCM process: planning, identification, version control, change control, baselines, releases and audits.

AgriSense Lite is a scoped-down version of the team's earlier AgriSense concept (Google Earth Engine pipelines, machine-learning forecasts and a mobile app). That concept was too large to build and audit within this assignment. The team therefore kept the domain and the CI identification scheme and reduced the product to something that could be fully controlled and audited.

## 2. Team and roles

| Member | ID | Role |
|---|---|---|
| Amanuel Yosef | ETS 0139/15 | SCM Manager, CCB chair |
| Ayanaw Mengesha | ETS 0180/15 | Backend Developer |
| Anna Abdiyu | ETS 0154/15 | Requirements & UI Designer, CCB member |
| Amir Abdela | ETS 0143/15 | Frontend Developer |
| Ashenafi Mulugeta | ETS 0173/15 | QA Lead & Configuration Auditor, CCB member |

## 3. What was delivered

| # | Deliverable | Result | Where |
|---|---|---|---|
| 1 | SCM Plan | SCMP v1.0 (IEEE 828 tailored): scope, roles, CI identification and naming, versioning, branching, change control, baselines, releases, audits, tools | [AGRI-DOC-001](../scmp/AGRI-DOC-001_SCMP.md) |
| 2 | CI identification | CI Register with ID, name, category, location, version, owner and status for 32 CIs. Every file also carries its CI ID and version in its header | [AGRI-DOC-002](../ci-register/AGRI-DOC-002_CI_Register.md) |
| 3 | GitHub repository | `/docs /src /tests /releases`; `main` + 2 feature branches + 3 CR branches + 2 release branches; 21 content commits; 7 merged pull requests | GitHub repository |
| 4 | Change control | CR form, 3 CRs (GitHub Issues and CR records), Change Log | [AGRI-DOC-003](../change-control/AGRI-DOC-003_CR_Form_Template.md), [AGRI-DOC-004](../change-control/AGRI-DOC-004_Change_Log.md) |
| 5 | Baselines | `BL1` (setup, documents, CI list) and `BL2` (prototype + CR fixes), each with a one-page record | [BL1](../baselines/AGRI-DOC-005_BL1_Baseline_Record.md), [BL2](../baselines/AGRI-DOC-006_BL2_Baseline_Record.md) |
| 6 | Releases | `v1.0` (initial system) and `v1.1` (after the CRs), published as GitHub Releases with release notes and a source archive | [`releases/`](../../releases/) |
| 7 | Configuration audit | PCA and FCA, automated with `tests/config_audit.py`, plus manual checks | [AGRI-DOC-007](../audit/AGRI-DOC-007_Configuration_Audit_Report.md) |

## 4. How the SCM process ran

1. **Planning and BL1.** The SCM Manager set up the repository and committed the SCMP, requirements, mockups, CR form, Change Log, CI Register and README. After a team review these were tagged as **BL1**. From then on, `main` only received changes through pull requests.
2. **Development.** The two features were built on `feature/login-page` and `feature/plot-health-check` with draft CI versions (0.x) and merged through pull requests.
3. **Release v1.0.** On `release/v1.0` all product CIs were promoted to 1.0, the product version was set to 1.0 and release notes were written. After the merge the commit was tagged `v1.0` and published as a GitHub Release.
4. **Change control.** Testing and review of v1.0 produced three change requests:
   - **CR-001 (defect):** invalid readings were accepted, and a missing reading crashed the health check with HTTP 500.
   - **CR-002 (enhancement):** Barley was missing from the suitability rules.
   - **CR-003 (defect + enhancement):** plot data was readable without logging in, and there was no logout.

   Each CR was submitted as a GitHub Issue, analysed, approved by the CCB, implemented on its own `cr/` branch, verified by the QA Lead and merged through a PR that closed the issue. The CCB ordered CR-001 → CR-002 → CR-003 because CR-001 and CR-002 both change `health.py`. Each branch started from the updated `main`, so no merge conflicts occurred.
5. **Audit, v1.1 and BL2.** On `release/v1.1` the product version was raised to 1.1, the CRs were closed, the register was raised to 2.0 and the audit was run. All checks passed. After the merge the same commit was tagged **BL2** and **v1.1**, and v1.1 was published.

## 5. Version history of key CIs

| CI | BL1 | v1.0 | CR-001 | CR-002 | CR-003 | v1.1 / BL2 |
|---|---|---|---|---|---|---|
| `health.py` (AGRI-SRC-003) | planned | 1.0 | 1.1 | 1.2 | 1.2 | 1.2 |
| `server.py` (AGRI-SRC-001) | planned | 1.0 | 1.1 | 1.1 | 1.2 | 1.2 |
| `plots.js` (AGRI-SRC-010) | planned | 1.0 | 1.1 | 1.1 | 1.2 | 1.2 |
| Requirements (AGRI-REQ-001) | 1.0 | 1.0 | 1.0 | 1.1 | 1.2 | 1.2 |
| CI Register (AGRI-DOC-002) | 1.0 | 1.1 | 1.2 | 1.3 | 1.4 | 2.0 |

## 6. Lessons learned
- **Put the ID and version inside every file.** Because each file declares its own CI ID and version, the PCA can be automated: the script compares 32 files against the register in a second instead of a manual line-by-line check.
- **Small, ordered CRs avoid conflicts.** Sequencing two CRs that touch the same file, and starting each `cr/` branch from the latest `main`, kept the history linear and easy to audit.
- **Scope to what you can control.** Reducing the earlier AgriSense concept to a "Lite" prototype made it possible to deliver every SCM artifact and to pass the audit honestly.
- **Records drift unless they have a place in the workflow.** Updating the Change Log and CI Register inside each CR branch, rather than at the end, kept the documents consistent with the code.

## 7. Conclusion
All seven deliverables of the assignment are in the repository, and the configuration audit confirms that the documents, CI names, versions and implemented changes are consistent. Baseline **BL2** / release **v1.1** is the final configuration of the project.
