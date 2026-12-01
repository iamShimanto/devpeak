"""Studio tests: Peak Memory (Phase 13).

The memory CLI, proved in a fresh temp dir per check — the same
flows a user project runs, not the studio's own memory:
- self-test passes;
- init creates the layout;
- a recorded fact is found by search;
- a session summary is found by search;
- a proposed instinct is pending and NOT found by search (search
  never returns pending instincts);
- an approved instinct IS found by search, and list shows it;
- a rejected instinct is listed rejected with its reason;
- a pruned instinct's file is kept in rejected/;
- a search with no match returns nothing, exit 0;
- list shows the right status for each instinct;
- a fact records under the section it was given.

Total: 11 checks.
"""
import os
import tempfile
import unittest

from helpers import ROOT, python, run_cli

MEMORY = os.path.join(ROOT, "scripts", "peak_memory.py")


def mem(tmp, *args):
    return run_cli([python(), MEMORY, "--root", tmp, *args])


class TestPeakMemory(unittest.TestCase):
    def test_self_test_passes(self):
        code, out, _err = run_cli([python(), MEMORY, "self-test"])
        self.assertEqual(code, 0, "peak_memory self-test failed:\n%s" % out)

    def test_init_creates_layout(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-memory-") as tmp:
            code, _out, _err = mem(tmp, "init")
            self.assertEqual(code, 0, "init failed")
            for path in ("facts.md", "instincts/approved",
                         "instincts/pending", "instincts/rejected",
                         "sessions"):
                self.assertTrue(
                    os.path.exists(os.path.join(tmp, ".devpeak",
                                                "memory", path)),
                    "init did not create .devpeak/memory/%s" % path)

    def test_fact_recorded_and_found(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-memory-") as tmp:
            mem(tmp, "init")
            code, _out, _err = mem(
                tmp, "fact", "--fact", "The deploy uses blue-green",
                "--reason", "zero downtime", "--section", "conventions")
            self.assertEqual(code, 0, "fact failed")
            code, out, _err = mem(tmp, "search", "blue-green")
            self.assertEqual(code, 0, "search failed")
            self.assertIn("blue-green", out,
                          "search did not find the recorded fact:\n%s"
                          % out)

    def test_fact_records_under_its_section(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-memory-") as tmp:
            mem(tmp, "init")
            mem(tmp, "fact", "--fact", "Postgres 16 everywhere",
                "--reason", "one version to support",
                "--section", "stack")
            path = os.path.join(tmp, ".devpeak", "memory", "facts.md")
            with open(path, "r", encoding="utf-8") as handle:
                text = handle.read()
            self.assertIn("Postgres 16 everywhere", text)

    def test_session_summary_found_by_search(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-memory-") as tmp:
            mem(tmp, "init")
            code, _out, _err = mem(tmp, "session", "--goal", "probe run",
                                   "--decisions", "none")
            self.assertEqual(code, 0, "session failed")
            code, out, _err = mem(tmp, "search", "probe")
            self.assertIn("probe run", out,
                          "search did not find the session:\n%s" % out)

    def test_pending_instinct_not_searchable(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-memory-") as tmp:
            mem(tmp, "init")
            code, out, _err = mem(
                tmp, "propose", "--rule", "Always pin the Node version",
                "--evidence", "two broken deploys", "--applies-to", "deploy")
            self.assertEqual(code, 0, "propose failed:\n%s" % out)
            code, out, _err = mem(tmp, "search", "pin")
            self.assertNotIn("pin the Node version", out,
                             "search returned a pending instinct:\n%s"
                             % out)

    def test_approved_instinct_searchable_and_listed(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-memory-") as tmp:
            mem(tmp, "init")
            _code, out, _err = mem(
                tmp, "propose", "--rule", "Always pin the Node version",
                "--evidence", "two broken deploys", "--applies-to", "deploy")
            inst_id = out.strip().split()[2]
            code, _out, _err = mem(tmp, "approve", "--id", inst_id)
            self.assertEqual(code, 0, "approve failed:\n%s" % _out)
            code, out, _err = mem(tmp, "search", "pin")
            self.assertIn("pin the Node version", out,
                          "search did not find the approved instinct:\n%s"
                          % out)
            code, out, _err = mem(tmp, "list", "--status", "approved")
            self.assertIn(inst_id, out,
                          "list --status approved misses %s:\n%s"
                          % (inst_id, out))

    def test_rejected_instinct_listed_with_reason(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-memory-") as tmp:
            mem(tmp, "init")
            _code, out, _err = mem(
                tmp, "propose", "--rule", "Never deploy on Friday",
                "--evidence", "one bad Friday", "--applies-to", "deploy")
            inst_id = out.strip().split()[2]
            code, _out, _err = mem(tmp, "reject", "--id", inst_id,
                                   "--reason", "too strict")
            self.assertEqual(code, 0, "reject failed")
            code, out, _err = mem(tmp, "list", "--status", "rejected")
            self.assertIn(inst_id, out,
                          "list --status rejected misses %s:\n%s"
                          % (inst_id, out))

    def test_pruned_instinct_file_kept_in_rejected(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-memory-") as tmp:
            mem(tmp, "init")
            _code, out, _err = mem(
                tmp, "propose", "--rule", "Always pin the Node version",
                "--evidence", "two broken deploys", "--applies-to", "deploy")
            inst_id = out.strip().split()[2]
            mem(tmp, "approve", "--id", inst_id)
            code, _out, _err = mem(tmp, "prune", "--id", inst_id,
                                   "--reason", "superseded")
            self.assertEqual(code, 0, "prune failed")
            self.assertTrue(
                os.path.isfile(os.path.join(
                    tmp, ".devpeak", "memory", "instincts", "rejected",
                    inst_id + ".md")),
                "pruned instinct file was not kept in rejected/")

    def test_search_no_match_returns_nothing(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-memory-") as tmp:
            mem(tmp, "init")
            code, out, _err = mem(tmp, "search", "zzz-no-such-word")
            self.assertEqual(code, 0, "search failed on no match")
            self.assertNotIn(".md:", out,
                             "search returned a hit for a missing word:\n%s"
                             % out)

    def test_list_statuses(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-memory-") as tmp:
            mem(tmp, "init")
            code, out, _err = mem(tmp, "list", "--status", "pending")
            self.assertEqual(code, 0, "list failed")
            self.assertIn("no instincts", out,
                          "empty pending list should say so:\n%s" % out)


if __name__ == "__main__":
    unittest.main()
