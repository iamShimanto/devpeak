"""Studio tests: commands (Phase 13).

One check per command: the generated command index
(core/commands/INDEX.md) and the quick reference (docs/COMMANDS.md)
both list it. Plus two count checks: 110 command files on disk,
110 entries in each list.

Pinned count: 110 commands + 1 = 111 checks. Update
EXPECTED_COMMANDS deliberately when the roster grows. (Chain
resolution lives in test_core.py — each assertion in exactly one
place.)
"""
import os
import re
import unittest

from helpers import ROOT, list_command_names, read_text

EXPECTED_COMMANDS = 110
INDEX_ENTRY_RE = re.compile(r"(?m)^- \*\*([A-Za-z0-9][A-Za-z0-9\-]*)\*\*")
QUICK_REF_ENTRY_RE = re.compile(r"(?m)^- `/([A-Za-z0-9][A-Za-z0-9\-]*)`")


class TestCommandLists(unittest.TestCase):
    def test_commands_listed(self):
        commands = list_command_names()
        self.assertEqual(len(commands), EXPECTED_COMMANDS,
                         "command count changed — update "
                         "EXPECTED_COMMANDS, the coverage audit and the "
                         "docs in the same step")
        index = read_text(os.path.join(ROOT, "core", "commands",
                                       "INDEX.md"))
        quick_ref = read_text(os.path.join(ROOT, "docs", "COMMANDS.md"))
        for name in commands:
            with self.subTest(command=name):
                self.assertIn("- **%s**" % name, index,
                              "core/commands/INDEX.md does not list %s"
                              % name)
                self.assertIn("`/%s`" % name, quick_ref,
                              "docs/COMMANDS.md does not list %s" % name)

    def test_command_list_counts(self):
        index = read_text(os.path.join(ROOT, "core", "commands",
                                       "INDEX.md"))
        quick_ref = read_text(os.path.join(ROOT, "docs", "COMMANDS.md"))
        self.assertEqual(len(INDEX_ENTRY_RE.findall(index)),
                         EXPECTED_COMMANDS,
                         "core/commands/INDEX.md lists %d commands, "
                         "expected %d"
                         % (len(INDEX_ENTRY_RE.findall(index)),
                            EXPECTED_COMMANDS))
        self.assertEqual(len(QUICK_REF_ENTRY_RE.findall(quick_ref)),
                         EXPECTED_COMMANDS,
                         "docs/COMMANDS.md lists %d commands, expected %d"
                         % (len(QUICK_REF_ENTRY_RE.findall(quick_ref)),
                            EXPECTED_COMMANDS))


if __name__ == "__main__":
    unittest.main()
