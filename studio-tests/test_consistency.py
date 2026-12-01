"""Studio tests: consistency (Phase 13).

Cross-file invariants — the generated views agree with core/, the
docs state the true counts, and the house rules hold:
- every agent is listed in AGENTS.md (105 checks);
- no file name carries a phase/step name;
- no harness model name appears anywhere in core/;
- the README states the current counts;
- docs/COVERAGE.md states the true coverage totals;
- the generated indexes list every skill, agent and command;
- validate_core.py --skip-report-check lets the eval harness check
  a stale report (the harness regenerates the report at the end of
  its own run); without the flag, the same stale report fails.

Total: 105 + 10 = 115 checks.
"""
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "scripts"))
# The forbidden-model list lives in the validator — one source of
# truth, not a second copy that can drift.
from validate_core import FORBIDDEN_MODELS  # noqa: E402
from validate_data import FAMILY_PLAN_NAMED, FAMILY_TARGETS  # noqa: E402

from helpers import (ROOT, list_agent_names, list_command_names,
                     list_rule_names, list_skill_names, list_template_names,
                     read_text, run_cli)

EXPECTED_AGENTS = 105
EXPECTED_SKILLS = 250
EXPECTED_RULES = 35
EXPECTED_COMMANDS = 110
EXPECTED_TEMPLATES = 180
# The current-counts line the README must carry (added in Phase 13;
# update it in the same step as the roster).
CURRENT_COUNTS_LINE = ("Current: 105 agents, 250 skills, 35 rules, "
                       "110 commands, 180 templates.")
PHASE_STEP_NAME_RE = re.compile(r"(phase|step)[-_ ]?\d", re.IGNORECASE)
TREE_DIRS = ("core", "scripts", "docs", "studio-tests", "examples")


class TestAgentRosterInViews(unittest.TestCase):
    def test_agents_listed_in_agents_md(self):
        text = read_text(os.path.join(ROOT, "AGENTS.md"))
        for name in list_agent_names():
            with self.subTest(agent=name):
                self.assertIn("- **%s**" % name, text,
                              "AGENTS.md does not list agent %s" % name)


class TestHouseRules(unittest.TestCase):
    def test_no_phase_step_names_in_file_names(self):
        bad = []
        for tree in TREE_DIRS:
            base = os.path.join(ROOT, tree)
            if not os.path.isdir(base):
                continue
            for dirpath, _dirnames, filenames in os.walk(base):
                if ".git" in dirpath:
                    continue
                for filename in filenames:
                    if PHASE_STEP_NAME_RE.search(filename):
                        bad.append(os.path.join(dirpath, filename))
        self.assertEqual(bad, [],
                         "files named after a phase/step: %s" % bad)

    def test_no_harness_model_names_in_core(self):
        bad = []
        base = os.path.join(ROOT, "core")
        for dirpath, _dirnames, filenames in os.walk(base):
            for filename in filenames:
                path = os.path.join(dirpath, filename)
                for lineno, line in enumerate(read_text(path).split("\n"),
                                              start=1):
                    match = FORBIDDEN_MODELS.search(line)
                    if match:
                        bad.append("%s:%d: %r"
                                   % (os.path.relpath(path, ROOT),
                                      lineno, match.group(0)))
        self.assertEqual(bad, [],
                         "harness model names in core/: %s" % bad[:5])


class TestDocsStateTrueCounts(unittest.TestCase):
    def test_readme_states_current_counts(self):
        text = read_text(os.path.join(ROOT, "README.md"))
        self.assertIn(CURRENT_COUNTS_LINE, text,
                      "README must carry the current-counts line: %r"
                      % CURRENT_COUNTS_LINE)

    def test_coverage_doc_states_true_totals(self):
        text = read_text(os.path.join(ROOT, "docs", "COVERAGE.md"))
        plan_total = sum(FAMILY_TARGETS.values())
        self.assertEqual(plan_total, 320)
        # Missing = target - present, summed over families; named-missing
        # = plan-named skills not on disk; unnamed = the rest. The same
        # arithmetic scripts/coverage.py uses — the doc must state it.
        on_disk = set(list_skill_names())
        missing_named = sum(
            len([n for n in FAMILY_PLAN_NAMED.get(f, ())
                 if n not in on_disk])
            for f in FAMILY_TARGETS if f != "Team views")
        missing = 320 - 255  # 255 present (245 skills + 10 Team views)
        self.assertEqual(missing_named, 22)
        self.assertEqual(missing - missing_named, 43)
        self.assertIn("255 of 320", text,
                      "docs/COVERAGE.md must state the true skill "
                      "coverage (255 of 320)")
        self.assertIn(
            "- Skills still missing: %d (%d named in the plan, %d "
            "unnamed slots)." % (missing, missing_named,
                                 missing - missing_named),
            text,
            "docs/COVERAGE.md must state the true missing split")

    def test_counts_on_disk(self):
        self.assertEqual(len(list_skill_names()), EXPECTED_SKILLS)
        self.assertEqual(len(list_agent_names()), EXPECTED_AGENTS)
        self.assertEqual(len(list_rule_names()), EXPECTED_RULES)
        self.assertEqual(len(list_command_names()), EXPECTED_COMMANDS)
        self.assertEqual(len(list_template_names()), EXPECTED_TEMPLATES)


class TestGeneratedIndexes(unittest.TestCase):
    def test_skill_index_lists_every_skill(self):
        text = read_text(os.path.join(ROOT, "core", "skills", "INDEX.md"))
        for name in list_skill_names():
            self.assertIn("| %s |" % name, text,
                          "core/skills/INDEX.md does not list %s" % name)

    def test_agent_index_lists_every_agent(self):
        text = read_text(os.path.join(ROOT, "core", "agents", "INDEX.md"))
        for name in list_agent_names():
            # Roster seats are table rows; the 4 agents outside the
            # roster are a bullet list at the end of the index.
            self.assertTrue(
                ("| %s |" % name) in text or ("- %s" % name) in text,
                "core/agents/INDEX.md does not list %s" % name)

    def test_command_index_lists_every_command(self):
        text = read_text(os.path.join(ROOT, "core", "commands", "INDEX.md"))
        for name in list_command_names():
            self.assertIn("- **%s**" % name, text,
                          "core/commands/INDEX.md does not list %s" % name)


class TestReportCheckFlag(unittest.TestCase):
    """validate_core.py --skip-report-check (Phase 13 fix).

    The eval harness regenerates the report at the end of its own
    run, so its in-run validate must not fail on the previous run's
    report. Without the flag a stale report fails; with it, the
    same stale report passes. The report is restored byte-for-byte
    even if an assertion fails. Both cases also pass
    --skip-fresh-install-check: the fresh-install record is a
    separate check, held constant here so this test isolates the
    report flag (the fresh-install test's own gate runs in a clone
    where the record does not exist yet — see
    test_fresh_install.py).
    """

    def test_stale_report_flag(self):
        report = os.path.join(ROOT, "docs", "EVAL-REPORT.md")
        original = read_text(report)
        validator = os.path.join(ROOT, "scripts", "validate_core.py")
        try:
            with open(report, "a", encoding="utf-8") as handle:
                handle.write("\n<!-- stale-marker -->\n")
            cases = (
                ([sys.executable, validator, "--skip-report-check",
                  "--skip-fresh-install-check"], 0),
                ([sys.executable, validator,
                  "--skip-fresh-install-check"], 1),
            )
            for argv, expected in cases:
                label = ("skip-report-check" if "--skip-report-check"
                         in argv else "no-skip")
                with self.subTest(flag=label):
                    code, out, _err = run_cli(argv)
                    self.assertEqual(
                        code, expected,
                        "validate_core %s exited %d, expected %d:\n%s"
                        % (" ".join(argv[2:]), code, expected, out))
        finally:
            with open(report, "w", encoding="utf-8") as handle:
                handle.write(original)
        self.assertEqual(read_text(report), original,
                         "the report was not restored byte-for-byte")


if __name__ == "__main__":
    unittest.main()
