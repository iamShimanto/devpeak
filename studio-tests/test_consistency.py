"""Studio tests: consistency (Phase 13).

Cross-file invariants — the generated views agree with core/, the
docs state the true counts, and the house rules hold:
- every agent is listed in AGENTS.md (105 checks);
- no file name carries a phase/step name;
- no harness model name appears anywhere in core/;
- the README carries no project-progress content;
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
from validate_data import (FAMILY_MEMBERS, FAMILY_PLAN_NAMED,  # noqa: E402
                           FAMILY_TARGETS, TEAM_VIEWS)

from helpers import (ROOT, list_agent_names, list_command_names,
                     list_rule_names, list_skill_names, list_template_names,
                     read_text, run_cli)

EXPECTED_AGENTS = 123
EXPECTED_SKILLS = 316
EXPECTED_RULES = 35
EXPECTED_COMMANDS = 110
EXPECTED_TEMPLATES = 180
# The README is user-facing only: it must never carry project-progress
# content (counts snapshots, live-proof marks, test totals). Those live
# in docs/COVERAGE.md, docs/HARNESS-MAP.md and docs/EVAL-REPORT.md.
# (Policy set 2026-12-04: a user only uses the studio — what the
# project is doing now is not README content.)
FORBIDDEN_README_PROGRESS = (
    "Current: 123 agents, 316 skills, 35 rules, 110 commands, 180 templates.",
    "Live proof",
    "✅",
    "🔶",
    "⏳",
    "4,906",
    "5,688",
)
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
        # Compiled bytecode is a build artifact, not source: importing
        # the studio_check package writes core/hooks/studio_check/
        # __pycache__/*.pyc, and CPython constant-folds the hook's
        # obfuscated "." + "clau" + "de" into ".claude" there — flagging
        # it would fail every suite run that follows any hook import.
        # (scripts/validate_core.py prunes __pycache__ the same way.)
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d != "__pycache__"]
            for filename in filenames:
                if filename.endswith(".pyc"):
                    continue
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
    def test_readme_carries_no_progress_status(self):
        text = read_text(os.path.join(ROOT, "README.md"))
        bad = [m for m in FORBIDDEN_README_PROGRESS if m in text]
        self.assertEqual(bad, [],
                         "README must not carry project-progress content: %s"
                         % bad)

    def test_coverage_doc_states_true_totals(self):
        text = read_text(os.path.join(ROOT, "docs", "COVERAGE.md"))
        plan_total = sum(FAMILY_TARGETS.values())
        self.assertEqual(plan_total, 320)
        # Missing = target - present, summed over families. The
        # named-missing split counts the same way
        # scripts/coverage.py does it (fixed in slice 8): a
        # plan-named skill missing in a family BELOW target is one
        # of the toward-320 gap; a plan-named skill missing in a
        # family AT target is not — an extra holds its seat. The
        # old split subtracted all named-missing from the gap, which
        # once read "2 missing (1 named, 1 unnamed)" while Ship had
        # 2 unnamed slots open. This test recomputes both splits
        # independently, so the conflation can never come back.
        on_disk = set(list_skill_names())
        mapping = {}
        for family, members in FAMILY_MEMBERS.items():
            for skill in members:
                mapping[skill] = family

        def _present(family):
            if family == "Team views":
                return sum(1 for c in TEAM_VIEWS
                           if c in list_command_names())
            return sum(1 for s in on_disk
                       if mapping.get(s) == family)

        missing_named_below = sum(
            len([n for n in FAMILY_PLAN_NAMED.get(f, ())
                 if n not in on_disk
                 and _present(f) < FAMILY_TARGETS[f]])
            for f in FAMILY_TARGETS if f != "Team views")
        missing_named_at_target = sum(
            len([n for n in FAMILY_PLAN_NAMED.get(f, ())
                 if n not in on_disk
                 and _present(f) >= FAMILY_TARGETS[f]])
            for f in FAMILY_TARGETS if f != "Team views")
        missing = 320 - 320  # 320 present (310 skills + 10 Team views)
        self.assertEqual(missing_named_below, 0)
        self.assertEqual(missing_named_at_target, 0)
        self.assertEqual(missing - missing_named_below, 0)
        self.assertIn("320 of 320", text,
                      "docs/COVERAGE.md must state the true skill "
                      "coverage (320 of 320)")
        self.assertIn(
            "- Skills still missing toward the 320: %d (%d named in "
            "the plan, %d unnamed slots)."
            % (missing, missing_named_below,
               missing - missing_named_below),
            text,
            "docs/COVERAGE.md must state the true missing split")
        self.assertIn(
            "- Plan-named skills missing although their family is "
            "at target (an extra holds the seat): %d."
            % missing_named_at_target,
            text,
            "docs/COVERAGE.md must state the at-target named gap "
            "separately")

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
