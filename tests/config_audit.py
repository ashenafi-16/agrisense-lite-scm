# CI ID: AGRI-TST-004 | Version: 1.0
"""Configuration audit helper: automated PCA and FCA checks.

Run from the repository root:

    python tests/config_audit.py

Physical Configuration Audit (PCA): the documents match the repository,
CIs are properly named, and version numbers are consistent.
Functional Configuration Audit (FCA): the CRs are implemented and closed,
the requirements are covered by tests, and the tests pass.

The exit code is 0 when every check passes, otherwise 1. The results are
copied into the Configuration Audit Report (AGRI-DOC-007).
"""

import glob
import io
import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTER = "docs/ci-register/AGRI-DOC-002_CI_Register.md"
CHANGE_LOG = "docs/change-control/AGRI-DOC-004_Change_Log.md"
REQUIREMENTS = "docs/requirements/AGRI-REQ-001_Requirements.md"
CR_DIR = "docs/change-control/requests"
ID_PATTERN = re.compile(r"^AGRI-(DOC|REQ|DES|SRC|DAT|TST|CFG|REL)-\d{3}$")
HEADER_ID = re.compile(r"CI ID[\s:|*]*(AGRI-[A-Z]{3}-\d{3})")
HEADER_VERSION = re.compile(r"Version[\s:|*]*(\d+\.\d+)")
# Files that belong to a registered CI or are change records rather than CIs
NOT_CIS = [
    re.compile(r"^docs/design/mockups/[a-z0-9_-]+\.svg$"),  # images of AGRI-DES-001
    re.compile(r"^docs/audit/evidence/[a-z0-9_-]+\.png$"),  # screenshots of AGRI-DOC-007
    re.compile(r"^docs/change-control/requests/CR-\d{3}_[A-Za-z0-9_]+\.md$"),  # CR records
    re.compile(r"(^|/)\.gitkeep$"),
]

results = []


def check(area, name, passed, detail=""):
    results.append((area, name, bool(passed), detail))


def read(rel_path):
    with open(os.path.join(ROOT, rel_path), encoding="utf-8") as handle:
        return handle.read()


def table_rows(text, first_cell_pattern):
    """Return the cells of markdown table rows whose first cell matches."""
    rows = []
    for line in text.splitlines():
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells and re.match(first_cell_pattern, cells[0]):
                rows.append(cells)
    return rows


def baseline_entries(text):
    """Return {CI ID: version} from a baseline record's contents table.

    A table row may hold several CIs, each written as `CI ID | name | version`.
    """
    entries = {}
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        for i, cell in enumerate(cells[:-2]):
            if ID_PATTERN.match(cell) and re.match(r"^\d+\.\d+$", cells[i + 2]):
                entries[cell] = cells[i + 2]
    return entries


def read_register():
    entries = []
    for cells in table_rows(read(REGISTER), r"^AGRI-"):
        ci_id, name, category, path, version, owner, status = cells[:7]
        entries.append({
            "id": ci_id, "name": name, "category": category, "path": path.strip("`"),
            "version": version, "owner": owner, "status": status,
        })
    return entries


def file_identity(rel_path):
    """Return the (CI ID, version) that a file declares about itself."""
    if rel_path.endswith(".json"):
        meta = json.loads(read(rel_path)).get("_meta", {})
        return meta.get("ci_id"), meta.get("version")
    head = "\n".join(read(rel_path).splitlines()[:40])
    id_match, version_match = HEADER_ID.search(head), HEADER_VERSION.search(head)
    return (id_match.group(1) if id_match else None, version_match.group(1) if version_match else None)


def repository_files():
    try:
        out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        files = [f for f in out.splitlines() if f]
        if files:
            return files
    except (OSError, subprocess.CalledProcessError):
        pass
    files = []
    for folder, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        for name in names:
            files.append(os.path.relpath(os.path.join(folder, name), ROOT).replace(os.sep, "/"))
    return files


def physical_audit(register):
    for folder in ("docs", "src", "tests", "releases"):
        check("PCA", f"Required folder /{folder} exists", os.path.isdir(os.path.join(ROOT, folder)))

    ids = [e["id"] for e in register]
    bad_ids = [i for i in ids if not ID_PATTERN.match(i)]
    check("PCA", "CI IDs follow AGRI-<CAT>-<NNN>", not bad_ids, ", ".join(bad_ids))
    duplicates = sorted({i for i in ids if ids.count(i) > 1})
    check("PCA", "CI IDs are unique", not duplicates, ", ".join(duplicates))

    active = [e for e in register if e["status"] != "Planned"]
    missing = [e["id"] for e in active if not os.path.isfile(os.path.join(ROOT, e["path"]))]
    check("PCA", f"All {len(active)} registered CIs exist at their path", not missing, ", ".join(missing))

    misnamed = []
    for e in active:
        base = os.path.basename(e["path"])
        if e["path"].startswith(("docs/", "releases/")) and not base.startswith(e["id"] + "_"):
            misnamed.append(e["path"])
        if base.endswith(".py") and not re.match(r"^[a-z_][a-z0-9_]*\.py$", base):
            misnamed.append(e["path"])
        if e["path"].startswith("src/web/") and base != base.lower():
            misnamed.append(e["path"])
    check("PCA", "File names follow the SCMP naming conventions", not misnamed, ", ".join(misnamed))

    wrong_id, wrong_version = [], []
    for e in active:
        if not os.path.isfile(os.path.join(ROOT, e["path"])):
            continue
        declared_id, declared_version = file_identity(e["path"])
        if declared_id != e["id"]:
            wrong_id.append(f"{e['path']} declares {declared_id}")
        if declared_version != e["version"]:
            wrong_version.append(f"{e['id']}: file {declared_version} / register {e['version']}")
    check("PCA", "Each file declares its own CI ID", not wrong_id, "; ".join(wrong_id))
    check("PCA", "File versions match the CI Register", not wrong_version, "; ".join(wrong_version))

    registered = {e["path"] for e in register}
    unregistered = [
        f for f in repository_files()
        if f not in registered and not any(p.search(f) for p in NOT_CIS)
    ]
    check("PCA", "Every repository file is a registered CI (or a CR record / image of a CI)",
          not unregistered, ", ".join(unregistered))

    sys.path.insert(0, os.path.join(ROOT, "src"))
    from agrisense import __version__  # noqa: E402

    releases = sorted(
        (os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "releases", "v*")) if os.path.isdir(p)),
        key=lambda name: [int(x) for x in name[1:].split(".")],
    )
    latest = releases[-1] if releases else None
    check("PCA", f"Product version {__version__} matches latest release folder {latest}",
          latest == "v" + __version__)

    records = sorted(glob.glob(os.path.join(ROOT, "docs", "baselines", "AGRI-DOC-*_BL*_Baseline_Record.md")))
    if records:
        latest_record = os.path.relpath(records[-1], ROOT).replace(os.sep, "/")
        versions = {e["id"]: e["version"] for e in active}
        listed = baseline_entries(read(latest_record))
        diffs = [f"{ci} record {v} / register {versions.get(ci)}" for ci, v in listed.items() if versions.get(ci) != v]
        diffs += [f"{ci} not in record" for ci in versions if ci not in listed]
        check("PCA", f"{os.path.basename(latest_record)} lists every CI with the register version",
              listed and not diffs, "; ".join(diffs))


def functional_audit():
    log_rows = table_rows(read(CHANGE_LOG), r"^CR-\d{3}$")
    for cells in log_rows:
        cr_id, status = cells[0], cells[-1]
        record = glob.glob(os.path.join(ROOT, CR_DIR, cr_id + "_*.md"))
        check("FCA", f"{cr_id} has a CR record", record)
        check("FCA", f"{cr_id} is approved, implemented and closed",
              "Approved" in " ".join(cells) and status.startswith("Closed"), status)
    check("FCA", "At least 3 change requests recorded", len(log_rows) >= 3, f"{len(log_rows)} found")

    requirement_ids = sorted(set(re.findall(r"\|\s*(FR-\d{2})\s*\|", read(REQUIREMENTS))))
    test_text = "".join(read(os.path.relpath(p, ROOT)) for p in glob.glob(os.path.join(ROOT, "tests", "test_*.py")))
    untested = [r for r in requirement_ids if r not in test_text]
    check("FCA", f"All {len(requirement_ids)} functional requirements are covered by tests",
          requirement_ids and not untested, ", ".join(untested))

    tests_dir = os.path.join(ROOT, "tests")
    suite = unittest.defaultTestLoader.discover(tests_dir, pattern="test_*.py", top_level_dir=tests_dir)
    outcome = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
    failed = len(outcome.failures) + len(outcome.errors)
    check("FCA", f"Automated test suite passes ({outcome.testsRun} tests)", outcome.testsRun and not failed,
          f"{failed} failed")


def main():
    register = read_register()
    physical_audit(register)
    functional_audit()
    width = max(len(r[1]) for r in results)
    print(f"Configuration audit - {len(register)} CIs in {REGISTER}\n")
    for area, name, passed, detail in results:
        line = f"[{'PASS' if passed else 'FAIL'}] {area}  {name.ljust(width)}"
        print(line + (f"  -> {detail}" if detail and not passed else ""))
    failures = [r for r in results if not r[2]]
    print(f"\n{len(results) - len(failures)} of {len(results)} checks passed.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
