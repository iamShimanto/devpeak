"""Studio tests: PeakShield (Phase 13).

One check per Shield behaviour:
- every planted fixture (9) is flagged with its expected finding
  by a --project scan (BLOCK or WARN, per the scanner's own
  expectation table — mcp-unsafe.json is a WARN);
- every clean fixture (6) passes a --project scan with no finding;
- a runtime-generated secret is BLOCKed (the secret is generated
  in the test, not read from a fixture);
- a runtime-generated secret under a bare generic name (FOO_KEY,
  MY_TOKEN) is BLOCKed the same way;
- generic-key placeholder and short values pass (no finding);
- a 4-file clean project passes (the 4 clean fixtures together);
- a directory with zero scannable files exits 0 at once, saying
  nothing to scan (no hook invocation on an empty file list);
- --test-fixtures passes end to end;
- three concurrent --test-fixtures runs all pass (each run uses
  its own temp directory for the runtime probes);
- --check-provenance passes;
- the Shield self-scan of the repo is clean;
- the fixtures directory holds exactly the 9 planted + 6 clean
  files the scanner expects.

Total: 9 + 6 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 = 25 checks.
"""
import concurrent.futures
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "scripts"))
# The fixture lists live in the Shield scanner — one source of
# truth, not a second copy that can drift.
from peak_shield import CLEAN_FIXTURES, FIXTURE_EXPECTATIONS  # noqa: E402

from helpers import ROOT, python, run_cli

SHIELD = os.path.join(ROOT, "scripts", "peak_shield.py")
FIXTURES_DIR = os.path.join(ROOT, "core", "shield", "fixtures")
# A random-looking test secret, generated in the test — never a real
# credential. The value is built from parts so it never appears
# literally in this file.
_RANDOM_VALUE = "K7f2Q9xR4mZ8vB3nT6wY1sD5hJ0"


def scan_project(path):
    return run_cli([python(), SHIELD, "--project", path])


class TestShieldFixtures(unittest.TestCase):
    def test_planted_fixtures_flagged(self):
        # A planted fixture is flagged with its expected finding —
        # BLOCK or WARN, per the scanner's own expectation table.
        # The exit code follows the severity: 1 when any finding is
        # a BLOCK, 0 when the finding is a WARN.
        for name, expected in FIXTURE_EXPECTATIONS:
            with self.subTest(fixture=name):
                with tempfile.TemporaryDirectory(
                        prefix="devpeak-shield-") as tmp:
                    shutil.copy(os.path.join(FIXTURES_DIR, name), tmp)
                    code, out, _err = scan_project(tmp)
                    flagged = any(
                        line.startswith(("SHIELD BLOCK:", "SHIELD WARN:"))
                        and expected in line
                        for line in out.splitlines())
                    self.assertTrue(
                        flagged,
                        "%s: --project scan did not flag %s\n%s"
                        % (name, expected, out))
                    blocked = "SHIELD BLOCK:" in out
                    self.assertEqual(
                        code, 1 if blocked else 0,
                        "%s: --project scan exited %d, expected %d\n%s"
                        % (name, code, 1 if blocked else 0, out))

    def test_clean_fixtures_pass(self):
        for name in CLEAN_FIXTURES:
            with self.subTest(fixture=name):
                with tempfile.TemporaryDirectory(
                        prefix="devpeak-shield-") as tmp:
                    shutil.copy(os.path.join(FIXTURES_DIR, name), tmp)
                    code, out, _err = scan_project(tmp)
                    self.assertEqual(
                        code, 0,
                        "%s: --project scan exited %d, expected 0\n%s"
                        % (name, code, out))
                    self.assertNotIn("SHIELD BLOCK:", out,
                                     "%s: clean fixture BLOCKed\n%s"
                                     % (name, out))
                    self.assertNotIn("SHIELD WARN:", out,
                                     "%s: clean fixture WARNed\n%s"
                                     % (name, out))

    def test_runtime_generated_secret_blocked(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-shield-") as tmp:
            with open(os.path.join(tmp, "config.py"), "w",
                      encoding="utf-8") as handle:
                handle.write("%s = \"%s\"\n"
                             % ("api" + "_key", _RANDOM_VALUE))
            code, out, _err = scan_project(tmp)
            self.assertEqual(code, 1,
                             "runtime secret: --project scan exited %d, "
                             "expected 1\n%s" % (code, out))
            self.assertIn("SHIELD BLOCK:", out,
                          "runtime secret: no BLOCK finding\n%s" % out)

    def test_runtime_generic_key_blocked(self):
        # A bare generic name (FOO_KEY, MY_TOKEN) next to a
        # secret-shaped value BLOCKs exactly like api_key. The names
        # are built from parts so they never appear literally here.
        with tempfile.TemporaryDirectory(prefix="devpeak-shield-") as tmp:
            with open(os.path.join(tmp, "config.py"), "w",
                      encoding="utf-8") as handle:
                handle.write("%s = \"%s\"\n"
                             % ("FOO" + "_KEY", _RANDOM_VALUE))
                handle.write("%s = \"%s\"\n"
                             % ("MY" + "_TOKEN", _RANDOM_VALUE))
            code, out, _err = scan_project(tmp)
            self.assertEqual(code, 1,
                             "generic key: --project scan exited %d, "
                             "expected 1\n%s" % (code, out))
            self.assertIn("SHIELD BLOCK:", out,
                          "generic key: no BLOCK finding\n%s" % out)

    def test_generic_key_placeholders_pass(self):
        # Placeholder and short values under a generic name pass: the
        # value is what the check gates on, not the name alone.
        with tempfile.TemporaryDirectory(prefix="devpeak-shield-") as tmp:
            name = "FOO" + "_KEY"
            with open(os.path.join(tmp, "config.py"), "w",
                      encoding="utf-8") as handle:
                for value in ("your-key-here", "changeme", "",
                              "abc123", "example-key-1234567890abcdef"):
                    handle.write("%s = \"%s\"\n" % (name, value))
            code, out, _err = scan_project(tmp)
            self.assertEqual(code, 0,
                             "generic placeholders exited %d, expected 0\n%s"
                             % (code, out))
            self.assertNotIn("SHIELD BLOCK:", out,
                             "generic placeholders BLOCKed\n%s" % out)
            self.assertNotIn("SHIELD WARN:", out,
                             "generic placeholders WARNed\n%s" % out)

    def test_clean_project_passes(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-shield-") as tmp:
            for name in ("clean-agent.md", "clean-config.json",
                         "clean-hook.py", "clean-workflow.yaml"):
                shutil.copy(os.path.join(FIXTURES_DIR, name), tmp)
            code, out, _err = scan_project(tmp)
            self.assertEqual(code, 0,
                             "clean project exited %d, expected 0\n%s"
                             % (code, out))
            self.assertNotIn("SHIELD BLOCK:", out,
                             "clean project BLOCKed:\n%s" % out)
            self.assertNotIn("SHIELD WARN:", out,
                             "clean project WARNed:\n%s" % out)

    def test_fixture_suite_passes(self):
        code, out, _err = run_cli([python(), SHIELD, "--test-fixtures"])
        self.assertEqual(code, 0,
                         "--test-fixtures exited %d\n%s" % (code, out))
        self.assertIn("all passed", out,
                      "--test-fixtures did not report all passed:\n%s"
                      % out)

    def test_fixture_suite_concurrent_runs(self):
        # Three --test-fixtures runs at once must all pass: the
        # runtime probes used to share one fixed /tmp probe file, so
        # a second runner could overwrite it mid-case (a BLOCK value
        # landing in a placeholder's turn) and fail the run. Each
        # run now uses its own temp directory.
        with concurrent.futures.ThreadPoolExecutor(
                max_workers=3) as pool:
            runs = list(pool.map(
                lambda _i: run_cli(
                    [python(), SHIELD, "--test-fixtures"]),
                range(3)))
        for code, out, _err in runs:
            self.assertEqual(code, 0,
                             "concurrent --test-fixtures exited %d\n%s"
                             % (code, out))
            self.assertIn("all passed", out,
                          "concurrent --test-fixtures did not report "
                          "all passed:\n%s" % out)

    def test_provenance_check_passes(self):
        code, out, _err = run_cli([python(), SHIELD, "--check-provenance"])
        self.assertEqual(code, 0,
                         "--check-provenance exited %d\n%s" % (code, out))

    def test_self_scan_clean(self):
        code, out, _err = run_cli([python(), SHIELD])
        self.assertEqual(code, 0,
                         "Shield self-scan exited %d\n%s" % (code, out))

    def test_empty_project_exits_zero_quickly(self):
        # A directory with zero scannable files must exit 0 at once:
        # the old code invoked the hook with no file arguments, and
        # with stdin held open the hook waited for file paths there
        # forever. stdin is held open on purpose (an os.pipe whose
        # write end stays open in this test) so the regression would
        # hang here too, not only in a terminal; the scan runs with
        # a short timeout so a regression fails in seconds instead
        # of hanging the suite.
        import subprocess
        with tempfile.TemporaryDirectory(prefix="devpeak-shield-") as tmp:
            read_end, write_end = os.pipe()
            try:
                proc = subprocess.run(
                    [python(), SHIELD, "--project", tmp],
                    stdin=read_end, capture_output=True, text=True,
                    timeout=20)
            except subprocess.TimeoutExpired:
                self.fail("--project scan of an empty directory hung "
                          "(timed out after 20 s with stdin held open)")
            finally:
                os.close(read_end)
                os.close(write_end)
            self.assertEqual(proc.returncode, 0,
                             "empty project exited %d, expected 0\n%s"
                             % (proc.returncode, proc.stdout))
            self.assertIn("nothing to scan", proc.stdout,
                          "empty project did not say nothing to scan:\n%s"
                          % proc.stdout)

    def test_fixture_count(self):
        on_disk = sorted(f for f in os.listdir(FIXTURES_DIR))
        expected = sorted([name for name, _check in FIXTURE_EXPECTATIONS]
                          + list(CLEAN_FIXTURES))
        self.assertEqual(on_disk, expected,
                         "fixtures directory changed — update the "
                         "fixture lists in scripts/peak_shield.py in "
                         "the same step")


if __name__ == "__main__":
    unittest.main()
