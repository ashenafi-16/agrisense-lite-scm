# AgriSense Lite – SCM Mini Project (Group 5)

<sub>CI ID: AGRI-DOC-009 | Version: 1.2 | Owner: Amanuel Yosef (SCM Manager)</sub>

**AgriSense Lite** is a small plot health checker for smallholder farms. A user logs in, sees a list of farm plots and runs
**Check Plot Health**, which calculates NDVI from satellite reflectance (NIR and Red) and suggests suitable crops.
The project was built for the AASTU *Software Configuration Management* course. Its main purpose is to show SCM practice:
configuration identification, version control with Git and GitHub, change control, baselines, releases and audits.

## How to run

Requirements: Python 3.8 or newer. No packages need to be installed.

```bash
python src/server.py
```

Then open <http://localhost:8000> and log in with a demo account:

| Username | Password | Role |
|---|---|---|
| `farmer1` | `agri2026` | Farmer |
| `extension1` | `field2026` | Extension worker |

Run the tests:

```bash
python -m unittest discover -s tests -v
```

Run the configuration audit (PCA and FCA checks):

```bash
python tests/config_audit.py
```

## SCM evidence on GitHub

| What the brief requires | Where to find it |
|---|---|
| Folder structure `/docs /src /tests /releases` | Repository root |
| At least 5 commits | *Commits* tab (the history of `main`) |
| `main` + 2 feature branches | *Branches*: `feature/login-page`, `feature/plot-health-check` (plus `cr/…` and `release/…` branches) |
| Merged pull requests | *Pull requests → Closed*: 2 features, 3 CRs, 2 releases |
| 3 change requests | *Issues* (CR-001, CR-002, CR-003), [Change Log](docs/change-control/AGRI-DOC-004_Change_Log.md) |
| Baselines BL1, BL2 | *Tags* `BL1`, `BL2`, plus the baseline records |
| Releases v1.0, v1.1 | *Releases* page, with notes in [`releases/`](releases/) |
| Configuration audit | [Audit report](docs/audit/AGRI-DOC-007_Configuration_Audit_Report.md) |

**Current version: v1.1** (baseline BL2).

## Repository structure

```
docs/       SCM documents: SCMP, CI register, requirements, UI mockups,
            change control (CR form, change log, CR records), baselines,
            audit report, final report
src/        application: server.py, agrisense/ (Python modules),
            web/ (HTML, CSS, JS), data/ (JSON database)
tests/      unit and integration tests + configuration audit script
releases/   release notes for each release
.github/    change-request issue template and pull-request template
```

## Documents

| Document | CI ID |
|---|---|
| [Software Configuration Management Plan (SCMP)](docs/scmp/AGRI-DOC-001_SCMP.md) | AGRI-DOC-001 |
| [CI Register](docs/ci-register/AGRI-DOC-002_CI_Register.md) | AGRI-DOC-002 |
| [Requirements](docs/requirements/AGRI-REQ-001_Requirements.md) | AGRI-REQ-001 |
| [UI Mockups](docs/design/AGRI-DES-001_UI_Mockups.md) | AGRI-DES-001 |
| [Change Request Form (template)](docs/change-control/AGRI-DOC-003_CR_Form_Template.md) | AGRI-DOC-003 |
| [Change Log (and CR records)](docs/change-control/AGRI-DOC-004_Change_Log.md) | AGRI-DOC-004 |
| [Baseline Record BL1](docs/baselines/AGRI-DOC-005_BL1_Baseline_Record.md) | AGRI-DOC-005 |
| [Release Notes v1.0](releases/v1.0/AGRI-REL-001_Release_Notes_v1.0.md) | AGRI-REL-001 |
| [Release Notes v1.1](releases/v1.1/AGRI-REL-002_Release_Notes_v1.1.md) | AGRI-REL-002 |
| [Configuration Audit Report (PCA + FCA)](docs/audit/AGRI-DOC-007_Configuration_Audit_Report.md) | AGRI-DOC-007 |
| [Baseline Record BL2](docs/baselines/AGRI-DOC-006_BL2_Baseline_Record.md) | AGRI-DOC-006 |
| [Final Project Report](docs/reports/AGRI-DOC-008_Final_Project_Report.md) | AGRI-DOC-008 |

## Team (Group 5)

| Name | ID | SCM role |
|---|---|---|
| Amanuel Yosef | ETS 0139/15 | SCM Manager, CCB chair |
| Ayanaw Mengesha | ETS 0180/15 | Backend Developer |
| Anna Abdiyu | ETS 0154/15 | Requirements & UI Designer, CCB member |
| Amir Abdela | ETS 0143/15 | Frontend Developer |
| Ashenafi Mulugeta | ETS 0173/15 | QA Lead & Configuration Auditor, CCB member |
