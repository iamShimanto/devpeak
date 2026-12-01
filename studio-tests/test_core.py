"""Studio tests: core structure (Phase 13).

One check per item, via subTests:
- every agent: frontmatter name/description/model_tier valid, and
  the Role/Inputs/Outputs/Handoff sections present.
- every command: frontmatter name/description/cost/model_tier/group
  valid, Chain/Inputs/Done-output sections and done-checklist
  present, and every chain step resolves to a real agent or skill.
- every rule: the file exists, is non-empty, has a title heading.

Pinned counts (update deliberately when the roster grows):
105 agents + 110 commands + 35 rules = 250 checks.
"""
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "scripts"))
# The group/tier/cost lists live in the eval runner — one source of
# truth, not a second copy that can drift.
from run_evals import VALID_COST, VALID_GROUPS, VALID_TIERS  # noqa: E402

from helpers import (ROOT, agent_path, command_path, has_done_checklist,
                     has_section, list_agent_names, list_command_names,
                     list_rule_names, list_skill_names, parse_frontmatter,
                     read_text)

EXPECTED_AGENTS = 105
EXPECTED_COMMANDS = 110
EXPECTED_RULES = 35
CHAIN_REF_RE = re.compile(r"\b(agent|skill):([A-Za-z0-9][A-Za-z0-9\-]*)")


class TestAgents(unittest.TestCase):
    def test_agents(self):
        agents = list_agent_names()
        self.assertEqual(len(agents), EXPECTED_AGENTS,
                         "agent count changed — update EXPECTED_AGENTS, "
                         "the coverage audit and the docs in the same step")
        for name in agents:
            with self.subTest(agent=name):
                text = read_text(agent_path(name))
                fm, body = parse_frontmatter(text)
                self.assertTrue(fm, "%s: missing frontmatter block" % name)
                self.assertEqual(fm.get("name"), name,
                                 "%s: frontmatter name mismatch" % name)
                self.assertTrue(fm.get("description"),
                                "%s: frontmatter is missing "
                                "'description'" % name)
                self.assertIn(fm.get("model_tier"), VALID_TIERS,
                              "%s: model_tier %r is not one of "
                              "strong/default/fast"
                              % (name, fm.get("model_tier")))
                for section in ("role", "inputs", "outputs", "handoff"):
                    self.assertTrue(
                        has_section(body, section),
                        "%s: missing %r section" % (name, section))


class TestCommands(unittest.TestCase):
    def test_commands(self):
        commands = list_command_names()
        agents = set(list_agent_names())
        skills = set(list_skill_names())
        self.assertEqual(len(commands), EXPECTED_COMMANDS,
                         "command count changed — update "
                         "EXPECTED_COMMANDS, the coverage audit and the "
                         "docs in the same step")
        for name in commands:
            with self.subTest(command=name):
                text = read_text(command_path(name))
                fm, body = parse_frontmatter(text)
                self.assertTrue(fm, "%s: missing frontmatter block" % name)
                self.assertEqual(fm.get("name"), name,
                                 "%s: frontmatter name mismatch" % name)
                self.assertTrue(fm.get("description"),
                                "%s: frontmatter is missing "
                                "'description'" % name)
                self.assertIn(fm.get("cost"), VALID_COST,
                              "%s: cost %r is not one of low/medium/high"
                              % (name, fm.get("cost")))
                self.assertIn(fm.get("model_tier"), VALID_TIERS,
                              "%s: model_tier %r is not one of "
                              "strong/default/fast"
                              % (name, fm.get("model_tier")))
                self.assertIn(fm.get("group"), VALID_GROUPS,
                              "%s: group %r is not a known command group"
                              % (name, fm.get("group")))
                for section in ("chain", "inputs", "done output"):
                    self.assertTrue(
                        has_section(body, section),
                        "%s: missing %r section" % (name, section))
                self.assertTrue(has_done_checklist(body),
                                "%s: missing done-checklist section" % name)
                refs = CHAIN_REF_RE.findall(body)
                self.assertTrue(refs, "%s: chain names no agent or "
                                       "skill" % name)
                for kind, ref in refs:
                    if kind == "agent":
                        self.assertIn(ref, agents,
                                      "%s: chain names missing agent %r"
                                      % (name, ref))
                    else:
                        self.assertIn(ref, skills,
                                      "%s: chain names missing skill %r"
                                      % (name, ref))


class TestRules(unittest.TestCase):
    def test_rules(self):
        rules = list_rule_names()
        self.assertEqual(len(rules), EXPECTED_RULES,
                         "rule count changed — update EXPECTED_RULES, the "
                         "coverage audit and the docs in the same step "
                         "(the plan target is 32; the roster is over it, "
                         "see docs/COVERAGE.md)")
        for name in rules:
            with self.subTest(rule=name):
                path = os.path.join(ROOT, "core", "rules", name + ".md")
                text = read_text(path)
                self.assertTrue(text.strip(), "%s: rule file is empty"
                                % name)
                self.assertTrue(
                    re.search(r"(?m)^#\s+\S", text),
                    "%s: rule file has no title heading" % name)


if __name__ == "__main__":
    unittest.main()
