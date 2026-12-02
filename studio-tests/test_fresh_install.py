"""Studio tests: the fresh-install record (Phase 14).

scripts/fresh-install-results.json + docs/FRESH-INSTALL.md are the
record of the last fresh-install run (`python3
scripts/fresh_install_test.py`):
- the record exists, names a commit, and passed, covering all 17
  harness installs (1 check);
- every gate step inside the fresh clone exited 0 (8 checks, one per
  step);
- every harness install is inside the 5-minute budget with no
  failures (17 checks, one per harness);
- the published doc matches a fresh render from the JSON (1 check);
- validate_core.py --skip-fresh-install-check lets the
  fresh-install test's own gate run in a clone where the record does
  not exist yet, while the same missing record fails without the flag
  (2 checks).
- a harness whose view directory is missing from the clone gets a
  clean FAIL row naming the missing dir instead of crashing the
  whole run with FileNotFoundError (1 check).

Total: 30 checks.

Why this file is separate, and why the runner can exclude it: the
record is the fresh-install test's own output, so the gate it runs
inside a fresh clone cannot depend on the record existing yet — the
clone has no record until the test writes one. The runner
(studio-tests/run_tests.py) therefore excludes this file when the
environment variable DEVPEAK_SKIP_FRESH_INSTALL_TESTS=1 is set, and
scripts/fresh_install_test.py sets it for the clone's gate run only.
Everywhere else — a developer's run, CI — the file runs, and a
missing record fails (validate_core.py enforces presence on the real
repo too). A skipped test counts as a failure in this runner, so
skipping is not used here: the exclusion is explicit, named, and
limited to the one run that produces the record.
"""
import json
import os
import shutil
import sys
import tempfile
import unittest

from helpers import ROOT, read_text, run_cli


class TestFreshInstallRecord(unittest.TestCase):
    RESULTS = os.path.join(ROOT, "scripts", "fresh-install-results.json")
    DOC = os.path.join(ROOT, "docs", "FRESH-INSTALL.md")

    def _load(self):
        with open(self.RESULTS, encoding="utf-8") as handle:
            return json.load(handle)

    def test_record_exists_and_passed(self):
        self.assertTrue(os.path.isfile(self.RESULTS),
                        "no fresh-install record — run "
                        "scripts/fresh_install_test.py")
        results = self._load()
        self.assertTrue(results.get("pass"),
                        "the fresh-install record says the run failed")
        self.assertTrue(results.get("commit"),
                        "the fresh-install record names no commit")
        self.assertEqual(len(results.get("harnesses", [])), 17,
                         "the record must cover all 17 harness installs")

    def test_gate_steps_all_passed(self):
        results = self._load()
        self.assertEqual(len(results.get("gate", [])), 8,
                         "the record must carry all 8 gate steps")
        for step in results["gate"]:
            with self.subTest(step=step["step"]):
                self.assertEqual(step["exit"], 0,
                                 "gate step %s exited %d"
                                 % (step["step"], step["exit"]))

    def test_installs_within_budget(self):
        results = self._load()
        budget = results.get("install_budget_s", 300)
        for row in results.get("harnesses", []):
            with self.subTest(harness=row["harness"]):
                self.assertEqual(row["failures"], [],
                                 "harness %s failed: %s"
                                 % (row["harness"], row["failures"]))
                self.assertLess(row["install_seconds"], budget,
                                "harness %s install took %.1f s, over the "
                                "%d s budget"
                                % (row["harness"], row["install_seconds"],
                                   budget))

    def test_doc_matches_render(self):
        results = self._load()
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import fresh_install_test
        self.assertEqual(
            fresh_install_test.normalize(read_text(self.DOC)),
            fresh_install_test.normalize(
                fresh_install_test.render_doc(results)),
            "docs/FRESH-INSTALL.md is stale — run "
            "scripts/fresh_install_test.py")

    def test_skip_flag(self):
        results_path = self.RESULTS
        validator = os.path.join(ROOT, "scripts", "validate_core.py")
        had_record = os.path.isfile(results_path)
        original = read_text(results_path) if had_record else None
        try:
            if had_record:
                os.remove(results_path)
            # Both cases also pass --skip-report-check: the report
            # check is a separate check, held constant here so this
            # test isolates the fresh-install flag (the report may be
            # stale whenever the studio-tests run rewrites
            # last-run.json — see TestReportCheckFlag).
            cases = (
                ([sys.executable, validator, "--skip-report-check",
                  "--skip-fresh-install-check"], 0),
                ([sys.executable, validator, "--skip-report-check"], 1),
            )
            for argv, expected in cases:
                label = ("skip-fresh-install-check"
                         if "--skip-fresh-install-check" in argv
                         else "no-skip")
                with self.subTest(flag=label):
                    code, out, _err = run_cli(argv)
                    self.assertEqual(
                        code, expected,
                        "validate_core %s exited %d, expected %d:\n%s"
                        % (" ".join(argv[2:]), code, expected, out))
        finally:
            if had_record:
                with open(results_path, "w", encoding="utf-8") as handle:
                    handle.write(original)
        if had_record:
            self.assertEqual(read_text(results_path), original,
                             "the results file was not restored byte-for-byte")


class TestMissingViewDir(unittest.TestCase):
    def test_missing_view_dir_is_a_fail_row_not_a_crash(self):
        # A harness whose view directory is missing from the clone
        # used to crash the whole run with FileNotFoundError (copy2
        # on a missing source) and no results file. check_harness
        # must return a clean FAIL row naming the missing dir.
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import fresh_install_test
        tmp = tempfile.mkdtemp(prefix="devpeak-missing-view-")
        try:
            clone = os.path.join(tmp, "devpeak")
            project = os.path.join(tmp, "project")
            os.makedirs(os.path.join(clone, "core", "skills", "start"))
            os.makedirs(os.path.join(clone, "core", "agents"))
            os.makedirs(os.path.join(clone, "core", "rules"))
            os.makedirs(os.path.join(clone, "core", "commands"))
            with open(os.path.join(clone, "core", "skills", "start",
                                   "SKILL.md"), "w",
                      encoding="utf-8") as handle:
                handle.write("# x\n")
            with open(os.path.join(clone, "AGENTS.md"), "w",
                      encoding="utf-8") as handle:
                handle.write("# x\n")
            # NOTE: .qwen/ is deliberately absent from the clone.
            os.makedirs(project)
            core = {"skills": 1, "agents": 0, "rules": 0, "commands": 0}
            harness = {"name": "Qwen Code CLI",
                       "copies": [(".qwen", ".qwen"),
                                  ("AGENTS.md", "AGENTS.md")],
                       "counts": [],
                       "hook_mode": "constitution",
                       "hook_wiring": "AGENTS.md"}
            row = fresh_install_test.check_harness(
                clone, project, harness, core)
            self.assertEqual(row["harness"], "Qwen Code CLI")
            self.assertEqual(len(row["failures"]), 1,
                             "expected exactly the missing-dir failure, "
                             "got %r" % (row["failures"],))
            self.assertIn("view dir missing", row["failures"][0])
            self.assertIn(".qwen", row["failures"][0])
            for key in ("install_seconds", "within_budget", "checks",
                        "failures"):
                self.assertIn(key, row, "FAIL row is missing %r" % key)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
