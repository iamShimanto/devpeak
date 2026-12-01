"""Studio tests: golden runs (Phase 13).

One check per skill: the golden-run section carries all five
markers — Input, Expected output, Pass criteria, Cost, Context —
as bold labels (`- **Input:** ...`). A skill whose golden run is
missing a marker has not proven what it costs or how it is judged.

Pinned count: 268 skills = 268 checks. Update EXPECTED_SKILLS
deliberately when the roster grows.
"""
import re
import unittest

from helpers import (has_section, list_skill_names, parse_frontmatter,
                     read_text, skill_path)

EXPECTED_SKILLS = 268
GOLDEN_LABELS = ("**Input:**", "**Expected output:**",
                 "**Pass criteria:**", "**Cost:**", "**Context:**")
GOLDEN_HEADING_RE = re.compile(r"(?m)^##\s+golden run\s*$", re.IGNORECASE)
NEXT_SECTION_RE = re.compile(r"(?m)^##\s+\S")


def golden_run_section(body):
    """The text of the golden-run section, or "" when it is missing."""
    match = GOLDEN_HEADING_RE.search(body)
    if not match:
        return ""
    rest = body[match.end():]
    nxt = NEXT_SECTION_RE.search(rest)
    return rest[:nxt.start()] if nxt else rest


class TestGoldenRuns(unittest.TestCase):
    def test_golden_runs(self):
        skills = list_skill_names()
        self.assertEqual(len(skills), EXPECTED_SKILLS,
                         "skill count changed — update EXPECTED_SKILLS, "
                         "the coverage audit and the docs in the same step")
        for name in skills:
            with self.subTest(skill=name):
                text = read_text(skill_path(name))
                _fm, body = parse_frontmatter(text)
                self.assertTrue(has_section(body, "golden run"),
                                "%s: missing 'golden run' section" % name)
                section = golden_run_section(body)
                for label in GOLDEN_LABELS:
                    self.assertIn(label, section,
                                  "%s: golden run is missing %s"
                                  % (name, label))


if __name__ == "__main__":
    unittest.main()
