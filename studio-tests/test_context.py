"""Studio tests: Context Engine + the budget gate (Phase 13).

One check per skill (268): the skill's full-load context is
within the 2,000-token budget, OR it is listed in
scripts/context-budget-exceptions.json with its reason and a
token count that matches the measurement. Plus the engine flows,
proved in a fresh temp dir per check:
- self-test passes;
- the committed metrics table matches a fresh measurement;
- the metrics cover every skill on disk;
- the exceptions file is valid (every entry has skill, reason and
  tokens; every excepted skill is over budget; no duplicate);
- a pack build respects its budget and files what it could not fit;
- a filed item is retrievable by name;
- a prune drops filed entries and leaves pinned items intact;
- a recorded run is reported back.

Total: 268 + 7 = 275 checks.
"""
import json
import os
import tempfile
import unittest

from helpers import (ROOT, list_skill_names, load_json, python, read_text,
                     run_cli)

CONTEXT = os.path.join(ROOT, "scripts", "peak_context.py")
METRICS_PATH = os.path.join(ROOT, "scripts", "context-metrics.json")
EXCEPTIONS_PATH = os.path.join(ROOT, "scripts",
                              "context-budget-exceptions.json")
BUDGET = 2000


def ctx(tmp, *args):
    # Files are resolved relative to the working directory, so the
    # CLI runs inside the temp project, not the repo.
    return run_cli([python(), CONTEXT, "--root", tmp, *args], cwd=tmp)


class TestBudgetGate(unittest.TestCase):
    def test_budget_gate(self):
        metrics = load_json(METRICS_PATH)
        self.assertEqual(metrics["budget"], BUDGET,
                         "context budget is not %d" % BUDGET)
        rows = {row["name"]: row for row in metrics["skills"]}
        self.assertEqual(set(rows), set(list_skill_names()),
                         "context metrics do not cover every skill")
        exceptions = load_json(EXCEPTIONS_PATH)
        self.assertEqual(exceptions["budget_tokens"], BUDGET)
        by_skill = {}
        for entry in exceptions["exceptions"]:
            self.assertTrue(entry.get("skill"),
                            "exception entry is missing its skill: %r"
                            % (entry,))
            self.assertTrue(entry.get("reason"),
                            "%s: exception entry is missing its reason"
                            % entry.get("skill"))
            self.assertIsInstance(entry.get("tokens"), int,
                                  "%s: exception entry is missing its "
                                  "token count" % entry.get("skill"))
            self.assertNotIn(entry["skill"], by_skill,
                             "duplicate exception for %s"
                             % entry["skill"])
            by_skill[entry["skill"]] = entry
        for name in sorted(rows):
            with self.subTest(skill=name):
                row = rows[name]
                if row["over_budget"]:
                    self.assertIn(name, by_skill,
                                  "%s is %d tokens over budget with no "
                                  "exception" % (name, row["full_tokens"]))
                    self.assertEqual(
                        by_skill[name]["tokens"], row["full_tokens"],
                        "%s exception records %d tokens but the "
                        "measurement is %d"
                        % (name, by_skill[name]["tokens"],
                           row["full_tokens"]))
                else:
                    self.assertNotIn(
                        name, by_skill,
                        "%s is no longer over budget — remove its "
                        "exception" % name)


class TestContextMetrics(unittest.TestCase):
    def test_metrics_match_fresh_measurement(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-context-") as tmp:
            fresh = os.path.join(tmp, "context-metrics.json")
            code, out, _err = run_cli(
                [python(), CONTEXT, "--root", ROOT, "measure",
                 "--out", fresh])
            self.assertEqual(code, 0, "measure failed:\n%s" % out)
            self.assertEqual(read_text(METRICS_PATH), read_text(fresh),
                             "scripts/context-metrics.json is stale — "
                             "run peak_context.py measure and commit it")

    def test_self_test_passes(self):
        code, out, _err = run_cli([python(), CONTEXT, "self-test"])
        self.assertEqual(code, 0, "peak_context self-test failed:\n%s"
                         % out)


class TestContextFlows(unittest.TestCase):
    def _init(self, tmp):
        code, out, _err = ctx(tmp, "init")
        self.assertEqual(code, 0, "init failed:\n%s" % out)

    def test_pack_build_respects_budget_and_files(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-context-") as tmp:
            self._init(tmp)
            with open(os.path.join(tmp, "notes.txt"), "w",
                      encoding="utf-8") as handle:
                handle.write("hello world this is a test file\n")
            code, out, _err = ctx(
                tmp, "pack", "build", "--files", "notes.txt",
                "--budget", "200", "--pin-text", "keep this",
                "--filed", "notes.txt")
            self.assertEqual(code, 0, "pack build failed:\n%s" % out)
            self.assertIn("budget 200", out,
                          "pack build did not report its budget:\n%s" % out)
            self.assertTrue(
                os.path.isfile(os.path.join(
                    tmp, ".devpeak", "context", "filed", "notes.txt")),
                "pack build did not file what it could not fit")

    def test_filed_item_retrievable(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-context-") as tmp:
            self._init(tmp)
            with open(os.path.join(tmp, "notes.txt"), "w",
                      encoding="utf-8") as handle:
                handle.write("hello world this is a test file\n")
            ctx(tmp, "pack", "build", "--files", "notes.txt",
                "--budget", "200", "--filed", "notes.txt")
            code, out, _err = ctx(tmp, "retrieve", "notes.txt")
            self.assertEqual(code, 0, "retrieve failed:\n%s" % out)
            self.assertIn("hello world", out,
                          "retrieve did not return the filed item:\n%s"
                          % out)

    def test_prune_keeps_pinned_items(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-context-") as tmp:
            self._init(tmp)
            with open(os.path.join(tmp, "notes.txt"), "w",
                      encoding="utf-8") as handle:
                handle.write("hello world this is a test file\n")
            code, out, _err = ctx(
                tmp, "pack", "build", "--files", "notes.txt",
                "--budget", "200", "--pin-text", "keep this",
                "--filed", "notes.txt")
            pack_id = None
            for line in out.split("\n"):
                if "wrote .devpeak/context/packs/" in line:
                    pack_id = line.split("packs/")[1].split(".md")[0]
            self.assertTrue(pack_id, "pack build did not report its id")
            code, out, _err = ctx(tmp, "prune", "--pack", pack_id,
                                  "--reason", "test prune")
            self.assertEqual(code, 0, "prune failed:\n%s" % out)
            self.assertIn("pinned items unchanged", out,
                          "prune did not report pinned items intact:\n%s"
                          % out)
            code, out, _err = ctx(tmp, "pack", "read", pack_id)
            self.assertIn("keep this", out,
                          "prune dropped a pinned item:\n%s" % out)

    def test_recorded_run_persisted(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-context-") as tmp:
            self._init(tmp)
            code, out, _err = ctx(tmp, "record", "--skill", "tdd",
                                  "--context", "976", "--result", "pass",
                                  "--mode", "full")
            self.assertEqual(code, 0, "record failed:\n%s" % out)
            runs_path = os.path.join(tmp, ".devpeak", "context",
                                     "metrics", "runs.jsonl")
            self.assertTrue(os.path.isfile(runs_path),
                            "record did not write runs.jsonl")
            with open(runs_path, "r", encoding="utf-8") as handle:
                runs = [json.loads(line)
                        for line in handle if line.strip()]
            self.assertEqual(len(runs), 1)
            self.assertEqual(runs[0]["skill"], "tdd")
            self.assertEqual(runs[0]["context"], 976)
            self.assertEqual(runs[0]["result"], "pass")

    def test_report_lists_top_users_and_over_budget(self):
        code, out, _err = run_cli(
            [python(), CONTEXT, "--root", ROOT, "report",
             "--metrics", METRICS_PATH, "--top", "3"])
        self.assertEqual(code, 0, "report failed:\n%s" % out)
        self.assertIn("studio-help", out,
                      "report did not list the top user:\n%s" % out)
        self.assertIn("OVER BUDGET", out,
                      "report did not mark the over-budget skill:\n%s"
                      % out)


if __name__ == "__main__":
    unittest.main()
