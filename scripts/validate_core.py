#!/usr/bin/env python3
"""Validate the DevPeak core content.

Checks:
  - every core/agents/*.md has frontmatter with name, description and
    model_tier in {strong, default, fast}, plus role / inputs / outputs /
    handoff sections
  - every core/skills/*/SKILL.md has frontmatter name (equal to its
    directory name) and description, plus a done-checklist section
  - every core/skills/*/SKILL.md frontmatter also carries invoked-by in
    {user, model, both} and cost in {low, medium, high}, and its body
    carries a skip-excuses section, a red-flags section, and a
    golden-run section (the v6 skill anatomy)
  - every core/rules/*.md exists and has a heading
  - no harness model names anywhere in core/ (opus, sonnet, haiku, gemini,
    carbon, neon, hydrogen, gpt-4, gpt-5, claude -- case-insensitive).
    The word "claude" is allowed only in adapters/ and scripts/, never
    in core/.
  - no file or directory name contains phase / step / numbered-prefix
    patterns (phase names belong in the changelog, not in the tree)
  - every relative .md link in core files resolves to an existing file

Usage:
  python3 scripts/validate_core.py        (run from the repo root)

Exit 0 on pass, exit 1 with clear errors on fail. Stdlib only.
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE = os.path.join(ROOT, "core")
CORE_AGENTS = os.path.join(CORE, "agents")
CORE_SKILLS = os.path.join(CORE, "skills")
CORE_RULES = os.path.join(CORE, "rules")

VALID_TIERS = {"strong", "default", "fast"}
VALID_INVOKED_BY = {"user", "model", "both"}
VALID_COST = {"low", "medium", "high"}

# Harness model names: forbidden anywhere in core/. Word boundaries keep
# ordinary words safe (for example "neon" inside another word is fine,
# the standalone tier name is not).
FORBIDDEN_MODELS = re.compile(
    r"\b(opus|sonnet|haiku|gemini|carbon|neon|hydrogen|gpt-4|gpt-5|claude)\b",
    re.IGNORECASE)

BAD_NAME = re.compile(r"phase|step", re.IGNORECASE)
NUMBERED_PREFIX = re.compile(r"^\d+-")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def parse_frontmatter(text):
    """Return (frontmatter dict, body text) for a Markdown file."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, text
    for end in range(1, len(lines)):
        if lines[end].strip() == "---":
            fm = {}
            for line in lines[1:end]:
                if ":" in line:
                    key, value = line.split(":", 1)
                    fm[key.strip()] = value.strip().strip('"').strip("'")
            return fm, "\n".join(lines[end + 1:])
    return {}, text


def read_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        return handle.read()


def has_section(body, word):
    """True if body has a heading or `key:` line for the given section."""
    pattern = re.compile(
        r"(?m)^\s*(?:#{1,6}\s+)?[*_]{0,2}" + word +
        r"[*_]{0,2}\b\s*[:\-]?",
        re.IGNORECASE)
    return bool(pattern.search(body))


def has_done_checklist(body):
    """True if body has a done-checklist section (heading or plain line)."""
    heading = re.compile(r"(?m)^\s*#{1,6}\s+.*\bdone\b", re.IGNORECASE)
    plain = re.compile(r"(?m)^\s*[*_]{0,2}done[ -]?checklist", re.IGNORECASE)
    return bool(heading.search(body) or plain.search(body))


def has_anatomy_section(body, words):
    """True if body has a heading for the given v6 anatomy section."""
    pattern = re.compile(r"(?m)^\s*#{1,6}\s+" + words + r"\b", re.IGNORECASE)
    return bool(pattern.search(body))


class Checker:
    def __init__(self):
        self.errors = []
        self.counts = {"agents": 0, "skills": 0, "rules": 0}

    def fail(self, message):
        self.errors.append(message)
        print("FAIL: " + message)

    # ------------------------------------------------------------ agents
    def check_agents(self):
        if not os.path.isdir(CORE_AGENTS):
            self.fail("core/agents/ directory is missing")
            return
        files = sorted(f for f in os.listdir(CORE_AGENTS) if f.endswith(".md"))
        if not files:
            self.fail("no agent files found in core/agents/")
            return
        for name in files:
            path = os.path.join(CORE_AGENTS, name)
            rel = os.path.relpath(path, ROOT)
            text = read_text(path)
            fm, body = parse_frontmatter(text)
            if not fm:
                self.fail("%s: missing frontmatter block" % rel)
                continue
            for field in ("name", "description", "model_tier"):
                if not fm.get(field):
                    self.fail("%s: frontmatter is missing %r" % (rel, field))
            tier = fm.get("model_tier", "")
            if tier and tier not in VALID_TIERS:
                self.fail("%s: model_tier %r is not one of strong/default/fast"
                          % (rel, tier))
            for section in ("role", "inputs", "outputs", "handoff"):
                if not has_section(body, section):
                    self.fail("%s: missing %r section" % (rel, section))
            self.counts["agents"] += 1

    # ------------------------------------------------------------ skills
    def check_skills(self):
        if not os.path.isdir(CORE_SKILLS):
            self.fail("core/skills/ directory is missing")
            return
        names = sorted(os.listdir(CORE_SKILLS))
        if not names:
            self.fail("no skill folders found in core/skills/")
            return
        for name in names:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            rel = os.path.relpath(skill_path, ROOT)
            if not os.path.isfile(skill_path):
                self.fail("core/skills/%s: SKILL.md is missing" % name)
                continue
            text = read_text(skill_path)
            fm, body = parse_frontmatter(text)
            if not fm:
                self.fail("%s: missing frontmatter block" % rel)
                continue
            if not fm.get("description"):
                self.fail("%s: frontmatter is missing 'description'" % rel)
            if not fm.get("name"):
                self.fail("%s: frontmatter is missing 'name'" % rel)
            elif fm["name"] != name:
                self.fail("%s: frontmatter name %r does not match directory "
                          "name %r" % (rel, fm["name"], name))
            if not has_done_checklist(body):
                self.fail("%s: missing done-checklist section" % rel)
            invoked = fm.get("invoked-by", "")
            if not invoked:
                self.fail("%s: frontmatter is missing 'invoked-by'" % rel)
            elif invoked not in VALID_INVOKED_BY:
                self.fail("%s: invoked-by %r is not one of user/model/both"
                          % (rel, invoked))
            cost = fm.get("cost", "")
            if not cost:
                self.fail("%s: frontmatter is missing 'cost'" % rel)
            elif cost not in VALID_COST:
                self.fail("%s: cost %r is not one of low/medium/high"
                          % (rel, cost))
            for section in ("skip excuses", "red flags", "golden run"):
                if not has_anatomy_section(body, section):
                    self.fail("%s: missing %r section" % (rel, section))
            self.counts["skills"] += 1

    # ------------------------------------------------------------ rules
    def check_rules(self):
        if not os.path.isdir(CORE_RULES):
            self.fail("core/rules/ directory is missing")
            return
        files = sorted(f for f in os.listdir(CORE_RULES) if f.endswith(".md"))
        if not files:
            self.fail("no rule files found in core/rules/")
            return
        for name in files:
            path = os.path.join(CORE_RULES, name)
            rel = os.path.relpath(path, ROOT)
            text = read_text(path)
            if not re.search(r"(?m)^#\s+\S", text):
                self.fail("%s: no top-level heading found" % rel)
            self.counts["rules"] += 1

    # ------------------------------------------- forbidden model names
    def check_no_model_names(self):
        if not os.path.isdir(CORE):
            return
        for dirpath, _dirnames, filenames in os.walk(CORE):
            for filename in sorted(filenames):
                path = os.path.join(dirpath, filename)
                rel = os.path.relpath(path, ROOT)
                try:
                    text = read_text(path)
                except OSError:
                    continue
                for lineno, line in enumerate(text.splitlines(), start=1):
                    match = FORBIDDEN_MODELS.search(line)
                    if match:
                        self.fail(
                            "%s:%d: harness model name %r is forbidden in "
                            "core/ — use model_tier in core and put the "
                            "model name in adapters/" % (rel, lineno, match.group(0)))

    # ------------------------------------------------- forbidden names
    def check_names(self):
        for dirpath, dirnames, filenames in os.walk(ROOT):
            if ".git" in dirpath.split(os.sep):
                dirnames[:] = []
                continue
            dirnames[:] = [d for d in dirnames
                           if d not in (".git", "__pycache__")]
            entries = [(os.path.join(dirpath, d), True) for d in dirnames]
            entries += [(os.path.join(dirpath, f), False) for f in filenames]
            for path, _is_dir in entries:
                rel = os.path.relpath(path, ROOT)
                for part in rel.split(os.sep):
                    if BAD_NAME.search(part):
                        self.fail("%s: name contains a phase/step word — "
                                  "name files by job, not by build order"
                                  % rel)
                        break
                    if NUMBERED_PREFIX.match(part):
                        self.fail("%s: name starts with a numbered prefix — "
                                  "name files by job, not by build order"
                                  % rel)
                        break

    # -------------------------------------------------------- md links
    def check_links(self):
        if not os.path.isdir(CORE):
            return
        for dirpath, _dirnames, filenames in os.walk(CORE):
            for filename in sorted(filenames):
                if not filename.endswith(".md"):
                    continue
                path = os.path.join(dirpath, filename)
                rel = os.path.relpath(path, ROOT)
                text = read_text(path)
                for target in LINK_RE.findall(text):
                    if target.startswith(("http://", "https://", "mailto:", "#", "/")):
                        continue
                    target = target.split("#", 1)[0].split("?", 1)[0]
                    if not target.endswith(".md"):
                        continue
                    resolved = os.path.normpath(
                        os.path.join(dirpath, target))
                    if not os.path.isfile(resolved):
                        self.fail("%s: link to %r does not resolve "
                                  "(looked for %s)"
                                  % (rel, target,
                                     os.path.relpath(resolved, ROOT)))

    # ------------------------------------------------------------ run
    def run(self):
        print("validate_core: checking core/ ...")
        self.check_agents()
        self.check_skills()
        self.check_rules()
        self.check_no_model_names()
        self.check_names()
        self.check_links()
        if self.errors:
            print("validate_core: FAILED — %d error(s) "
                  "(%d agents, %d skills, %d rules checked)"
                  % (len(self.errors), self.counts["agents"],
                     self.counts["skills"], self.counts["rules"]))
            return 1
        print("validate_core: OK — %d agents, %d skills, %d rules, "
              "0 errors" % (self.counts["agents"], self.counts["skills"],
                            self.counts["rules"]))
        return 0


if __name__ == "__main__":
    sys.exit(Checker().run())
