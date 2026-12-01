#!/usr/bin/env python3
"""Run the studio-tests suite (Phase 13) and count every check.

Usage:
    python3 studio-tests/run_tests.py

The suite is unittest, one check per item via subTests. unittest's
own "tests run" counts a test method once no matter how many
subTests it ran, so this runner counts every subTest as one check
and prints the true total. It writes studio-tests/last-run.json
(total, passed, failed, per-file counts, git head, timestamp) —
the input scripts/eval_report.py reads for the published report.
Exit 1 on any failure. Stdlib only.

One exclusion exists, and only one: when the environment variable
DEVPEAK_SKIP_FRESH_INSTALL_TESTS=1 is set, test_fresh_install.py is
dropped from the suite. That file checks the fresh-install record,
which is the fresh-install test's own output — the gate it runs
inside a fresh clone cannot depend on the record existing yet, and
a skipped test counts as a failure in this runner, so skipping is
not an option. scripts/fresh_install_test.py sets the variable for
the clone's gate run only; every other run (developer, CI) runs the
file, and a missing record fails there.
"""
import json
import os
import subprocess
import sys
import unittest
from datetime import datetime, timezone

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TESTS_DIR)
LAST_RUN_PATH = os.path.join(TESTS_DIR, "last-run.json")


class CountingResult(unittest.TextTestResult):
    """A TestResult that counts every subTest as one check.

    A test method with subTests counts its subTests, not itself.
    A method without subTests counts as one check. A method-level
    failure (an assertion outside any subTest) counts as one check
    too, unless a subTest already recorded the failure. Every check
    is recorded in self.records with its test id and pass/fail, so
    the runner can aggregate per-file counts.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.checks = 0
        self.passed = 0
        self.failed_checks = []
        self.records = []
        self._seen_subtests = set()
        self._failed_subtests = set()

    def _record(self, test, subtest, err):
        self.checks += 1
        label = test.id()
        if subtest is not None:
            label = "%s [%s]" % (label, subtest)
        if err is None:
            self.passed += 1
            self.records.append({"test": label, "ok": True})
        else:
            self.failed_checks.append(
                {"test": label,
                 "error": self._exc_info_to_string(err, test)})
            self.records.append({"test": label, "ok": False})

    def addSubTest(self, test, subtest, err):
        super().addSubTest(test, subtest, err)
        self._seen_subtests.add(id(test))
        if err is not None:
            self._failed_subtests.add(id(test))
        self._record(test, subtest, err)

    def addSuccess(self, test):
        super().addSuccess(test)
        if id(test) not in self._seen_subtests:
            self._record(test, None, None)

    def addFailure(self, test, err):
        super().addFailure(test, err)
        if id(test) not in self._failed_subtests:
            self._record(test, None, err)

    def addError(self, test, err):
        super().addError(test, err)
        if id(test) not in self._failed_subtests:
            self._record(test, None, err)

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        if id(test) not in self._failed_subtests:
            self.checks += 1
            self.failed_checks.append(
                {"test": test.id(), "error": "skipped: %s" % reason})
            self.records.append({"test": test.id(), "ok": False})


def git_head():
    try:
        out = subprocess.run(["git", "rev-parse", "--short", "HEAD"],
                             cwd=ROOT, capture_output=True, text=True,
                             timeout=10)
        return out.stdout.strip() or "unknown"
    except Exception:  # noqa: BLE001 — any failure means unknown
        return "unknown"


def aggregate_per_file(result):
    """Per-file check counts from the recorded checks. The module is
    the first component of the test id."""
    per_file = {}
    for record in result.records:
        module = record["test"].split(".")[0]
        counts = per_file.setdefault(module, {"total": 0, "passed": 0,
                                              "failed": 0})
        counts["total"] += 1
        if record["ok"]:
            counts["passed"] += 1
        else:
            counts["failed"] += 1
    return per_file


def _filter_suite(suite, skip_fresh_install):
    """Drop test_fresh_install when the exclusion is set (see the
    module docstring). Suites nest, so filter recursively."""
    if not skip_fresh_install:
        return suite
    kept = unittest.TestSuite()
    for test in suite:
        if isinstance(test, unittest.TestSuite):
            kept.addTest(_filter_suite(test, skip_fresh_install))
        elif not test.id().split(".")[0] == "test_fresh_install":
            kept.addTest(test)
    return kept


def main():
    sys.path.insert(0, TESTS_DIR)
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=TESTS_DIR, pattern="test_*.py",
                            top_level_dir=TESTS_DIR)
    suite = _filter_suite(
        suite,
        os.environ.get("DEVPEAK_SKIP_FRESH_INSTALL_TESTS") == "1")
    runner = unittest.TextTestRunner(
        verbosity=1, resultclass=CountingResult)
    result = runner.run(suite)

    per_file = aggregate_per_file(result)
    total = result.checks
    passed = result.passed
    failed = total - passed
    print("STUDIO TESTS: %d/%d checks passed" % (passed, total))
    for module in sorted(per_file):
        counts = per_file[module]
        print("  %s: %d/%d" % (module, counts["passed"], counts["total"]))
    if result.failed_checks:
        print("STUDIO TESTS: failures:")
        for failure in result.failed_checks:
            print("  - %s" % failure["test"])

    last_run = {
        "generated_by": "studio-tests/run_tests.py",
        "generated_at": datetime.now(timezone.utc).isoformat().replace(
            "+00:00", "Z"),
        "git_head": git_head(),
        "total": total,
        "passed": passed,
        "failed": failed,
        "files": per_file,
        "failures": [{"test": f["test"], "error": f["error"]}
                     for f in result.failed_checks],
    }
    with open(LAST_RUN_PATH, "w", encoding="utf-8") as handle:
        json.dump(last_run, handle, indent=2, sort_keys=True)
        handle.write("\n")
    print("STUDIO TESTS: wrote %s"
          % os.path.relpath(LAST_RUN_PATH, ROOT))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
