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
  - every core/commands/*.md has frontmatter name (equal to its file
    name), description, cost in {low, medium, high}, model_tier in
    {strong, default, fast} and group in the 7 plan groups, plus chain /
    inputs / done-output sections and a done-checklist; every agent: /
    skill: named in its Chain section exists in core/; and
    core/commands/INDEX.md lists exactly the command files on disk
  - PeakShield is complete: the 20 Security-family skills and the 7
    security agents exist, core/shield/PROVENANCE.md lists every
    skill on disk with all six provenance columns filled, and the
    release gate is wired (the /release command chains shield-scan,
    and the release-standards rule states that a red Shield result
    blocks the tag)
  - Peak Memory is well formed: core/memory/FORMAT.md and
    core/memory/instinct-schema.md exist with the sections and fields the
    format promises, the 6 memory templates exist with when-to-use notes,
    the worked examples exist, and scripts/peak_memory.py exists
  - the Context Engine and the Research system are complete: the 16
    Research-family skills and the 5 context skills exist, the
    research-lead / researcher / context-engineer agents exist,
    core/context/POLICY.md and PACK-FORMAT.md exist with the sections
    the policy promises, the 10 research + reports templates exist with
    when-to-use notes, the research-standards rule states the
    research-first gate, /spec and /plan chain the gate, /context and
    /research chain the new crew and carry no Requires note, and
    scripts/peak_context.py and scripts/peak_research.py exist
  - Ship and operate is complete: the 24 Ship-family skills and the 8
    ship agents exist, the 14 Docker + CI + nginx templates exist with
    when-to-use notes, scripts/peak_ship.py exists, /docker and /ci
    chain the new crew and carry no Requires note, and the ship
    commands chain the new skills
  - Prototype and explore is complete: the 12 Prototype-family skills
    exist, the prototyper agent exists, and the distinction lines
    between near-neighbour skills (prototype vs spike, experiment vs
    experiment-design, cut-scope vs mvp-scope, wireframe vs
    clickable-prototype, prototype-review vs code-review,
    prototype-measure vs experiment and context-measure) stay visible
  - no harness model names anywhere in core/ (opus, sonnet, haiku, gemini,
    carbon, neon, hydrogen, gpt-4, gpt-5, claude -- case-insensitive).
    The word "claude" is allowed only in adapters/ and scripts/, never
    in core/.
  - no file or directory name contains phase / step / numbered-prefix
    patterns (phase names belong in the changelog, not in the tree)
  - every relative .md link in core files resolves to an existing file
  - the coverage audit files match a fresh generation, the published
    eval report matches the latest runs, and the fresh-install record
    (results JSON + docs/FRESH-INSTALL.md) exists, passed, and matches
    a fresh render from the JSON

Usage:
  python3 scripts/validate_core.py        (run from the repo root)

Exit 0 on pass, exit 1 with clear errors on fail. Stdlib only.
"""

import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from validate_data import (
    AI_AGENTS, AI_SKILLS, AI_TEMPLATES, BACKEND_AGENTS,
    BACKEND_SKILLS, CONTEXT_SKILLS, DATA_AGENTS, DATA_SKILLS,
    FAMILY_MEMBERS, FRONTEND_AGENTS, FRONTEND_SKILLS,
    DOCS_AGENTS, DOCS_SKILLS, GROWTH_SKILLS, INTEGRATION_SKILLS,
    MOBILE_SKILLS, MOBILE_TEMPLATES, PROTOTYPE_AGENTS,
    PROTOTYPE_SKILLS, QUALITY_REVIEW_AGENTS,
    QUALITY_REVIEW_SKILLS, QUALITY_TESTING_AGENTS,
    QUALITY_TESTING_SKILLS, RESEARCH_AGENTS,
    RESEARCH_SKILLS, RESEARCH_TEMPLATES, SECURITY_AGENTS,
    SECURITY_EXAMPLES, SECURITY_SKILLS, SECURITY_TEMPLATES,
    SHIP_AGENTS, SHIP_SKILLS, SHIP_TEMPLATES, START_PLAN_AGENTS,
    START_PLAN_SKILLS, TEMPLATE_GROUPS)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE = os.path.join(ROOT, "core")
CORE_AGENTS = os.path.join(CORE, "agents")
CORE_SKILLS = os.path.join(CORE, "skills")
CORE_RULES = os.path.join(CORE, "rules")
CORE_COMMANDS = os.path.join(CORE, "commands")
CORE_COMMANDS_INDEX = os.path.join(CORE_COMMANDS, "INDEX.md")
CORE_MEMORY = os.path.join(CORE, "memory")
CORE_TEMPLATES = os.path.join(CORE, "templates")
PEAK_MEMORY_SCRIPT = os.path.join(ROOT, "scripts", "peak_memory.py")

MEMORY_TEMPLATES = ("session-summary.md", "project-memory.md",
                    "instinct.md", "memory-search-result.md",
                    "handover.md", "incident-memory.md")
INSTINCT_SCHEMA_FIELDS = ("id", "rule", "evidence", "status",
                          "proposed-by", "decided-by", "applies-to",
                          "supersedes")

PEAK_SECURITY_SCRIPT = os.path.join(ROOT, "scripts", "peak_security.py")
COMPLIANCE_CHECKLIST = os.path.join(CORE, "shield",
                                    "compliance-checklist.md")
EXAMPLES_DIR = os.path.join(ROOT, "examples")
CORE_CONTEXT = os.path.join(CORE, "context")
PEAK_CONTEXT_SCRIPT = os.path.join(ROOT, "scripts", "peak_context.py")
PEAK_RESEARCH_SCRIPT = os.path.join(ROOT, "scripts", "peak_research.py")
PEAK_SHIP_SCRIPT = os.path.join(ROOT, "scripts", "peak_ship.py")
PEAK_RAG_SCRIPT = os.path.join(ROOT, "scripts", "peak_rag.py")
RAG_EVAL_SET = os.path.join(ROOT, "core", "ai", "rag-eval-set.json")
PROVENANCE_PATH = os.path.join(CORE, "shield", "PROVENANCE.md")

VALID_GROUPS = {"start-plan", "build", "quality", "security", "ship",
                "memory-docs", "team"}

CHAIN_AGENT_RE = re.compile(r"agent:([A-Za-z0-9][A-Za-z0-9\-]*)")
CHAIN_SKILL_RE = re.compile(r"skill:([A-Za-z0-9][A-Za-z0-9\-]*)")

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
    def __init__(self, skip_report_check=False, skip_fresh_install_check=False):
        # skip_report_check: the eval harness regenerates the report
        # at the end of its own run, so its in-run validate must not
        # fail on the previous run's report (see run_evals.py). The
        # standalone run — and CI — always checks the report.
        # skip_fresh_install_check: the fresh-install test runs this
        # validator inside a fresh clone, and the record it produces
        # is the test's own output — the clone's gate cannot depend
        # on it existing yet (see scripts/fresh_install_test.py).
        # The standalone run — and CI — always checks the record.
        self.errors = []
        self.skip_report_check = skip_report_check
        self.skip_fresh_install_check = skip_fresh_install_check
        self.counts = {"agents": 0, "skills": 0, "rules": 0, "commands": 0}

    def fail(self, message):
        self.errors.append(message)
        print("FAIL: " + message)

    # ------------------------------------------------------------ agents
    def check_agents(self):
        if not os.path.isdir(CORE_AGENTS):
            self.fail("core/agents/ directory is missing")
            return
        files = sorted(f for f in os.listdir(CORE_AGENTS)
                       if f.endswith(".md") and f != "INDEX.md")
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
        # INDEX.md is the generated skill index (scripts/coverage.py),
        # not a skill folder — same convention as the command index.
        names = sorted(n for n in os.listdir(CORE_SKILLS)
                       if n != "INDEX.md")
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

    # ---------------------------------------------------------- commands
    def check_commands(self):
        if not os.path.isdir(CORE_COMMANDS):
            self.fail("core/commands/ directory is missing")
            return
        files = sorted(f for f in os.listdir(CORE_COMMANDS)
                       if f.endswith(".md") and f != "INDEX.md")
        if not files:
            self.fail("no command files found in core/commands/")
            return
        agents = {f[:-3] for f in os.listdir(CORE_AGENTS)
                  if f.endswith(".md")} if os.path.isdir(CORE_AGENTS) else set()
        skills = {d for d in os.listdir(CORE_SKILLS)
                  if os.path.isdir(os.path.join(CORE_SKILLS, d))} \
            if os.path.isdir(CORE_SKILLS) else set()
        seen = set()
        for name in files:
            stem = name[:-3]
            path = os.path.join(CORE_COMMANDS, name)
            rel = os.path.relpath(path, ROOT)
            text = read_text(path)
            fm, body = parse_frontmatter(text)
            if not fm:
                self.fail("%s: missing frontmatter block" % rel)
                continue
            if stem in seen:
                self.fail("%s: duplicate command name %r" % (rel, stem))
            seen.add(stem)
            if not fm.get("description"):
                self.fail("%s: frontmatter is missing 'description'" % rel)
            if not fm.get("name"):
                self.fail("%s: frontmatter is missing 'name'" % rel)
            elif fm["name"] != stem:
                self.fail("%s: frontmatter name %r does not match file "
                          "name %r" % (rel, fm["name"], stem))
            cost = fm.get("cost", "")
            if not cost:
                self.fail("%s: frontmatter is missing 'cost'" % rel)
            elif cost not in VALID_COST:
                self.fail("%s: cost %r is not one of low/medium/high"
                          % (rel, cost))
            tier = fm.get("model_tier", "")
            if not tier:
                self.fail("%s: frontmatter is missing 'model_tier'" % rel)
            elif tier not in VALID_TIERS:
                self.fail("%s: model_tier %r is not one of "
                          "strong/default/fast" % (rel, tier))
            group = fm.get("group", "")
            if not group:
                self.fail("%s: frontmatter is missing 'group'" % rel)
            elif group not in VALID_GROUPS:
                self.fail("%s: group %r is not one of %s"
                          % (rel, group, sorted(VALID_GROUPS)))
            for section in ("chain", "inputs", "done output"):
                if not has_section(body, section):
                    self.fail("%s: missing %r section" % (rel, section))
            if not has_done_checklist(body):
                self.fail("%s: missing done-checklist section" % rel)
            # Chain references: only the Chain section counts, so prose
            # elsewhere never fails the check. Every agent:/skill: named
            # there must exist in core/ today.
            chain = self.chain_section(body)
            for agent in sorted(set(CHAIN_AGENT_RE.findall(chain))):
                if agent not in agents:
                    self.fail("%s: chain names agent %r, which does not "
                              "exist in core/agents/" % (rel, agent))
            for skill in sorted(set(CHAIN_SKILL_RE.findall(chain))):
                if skill not in skills:
                    self.fail("%s: chain names skill %r, which does not "
                              "exist in core/skills/" % (rel, skill))
            if not CHAIN_AGENT_RE.search(chain) \
                    and not CHAIN_SKILL_RE.search(chain):
                self.fail("%s: chain section names no agent or skill" % rel)
            self.counts["commands"] += 1
        # The command index must list exactly the files on disk.
        if not os.path.isfile(CORE_COMMANDS_INDEX):
            self.fail("core/commands/INDEX.md is missing — run "
                      "scripts/sync_harnesses.py to regenerate it")
        else:
            index_text = read_text(CORE_COMMANDS_INDEX)
            listed = set(re.findall(r"(?m)^- \*\*([A-Za-z0-9][A-Za-z0-9\-]*)\*\*",
                                    index_text))
            on_disk = {f[:-3] for f in files}
            for missing in sorted(on_disk - listed):
                self.fail("core/commands/INDEX.md does not list command "
                          "%r, which exists on disk" % missing)
            for extra in sorted(listed - on_disk):
                self.fail("core/commands/INDEX.md lists command %r, which "
                          "does not exist on disk" % extra)

    @staticmethod
    def chain_section(body):
        """Body text of the Chain section only (up to the next heading)."""
        match = re.search(r"(?m)^#{1,6}\s+chain\b.*$",
                          body, re.IGNORECASE)
        if not match:
            return ""
        rest = body[match.end():]
        nxt = re.search(r"(?m)^#{1,6}\s+\S", rest)
        return rest[:nxt.start()] if nxt else rest

    # ------------------------------------------------------------ shield
    def check_shield(self):
        """PeakShield completeness: Security family, security agents,
        provenance record, and the release gate."""
        for name in SECURITY_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Security family is missing skill %r" % name)
        for name in SECURITY_AGENTS:
            agent_path = os.path.join(CORE_AGENTS, name + ".md")
            if not os.path.isfile(agent_path):
                self.fail("Security roster is missing agent %r" % name)
        if not os.path.isfile(PROVENANCE_PATH):
            self.fail("core/shield/PROVENANCE.md is missing — run "
                      "scripts/peak_shield.py --write-provenance")
            return
        rows = {}
        for line in read_text(PROVENANCE_PATH).splitlines():
            if not line.startswith("| "):
                continue
            cells = [cell.strip() for cell in line.split("|")[1:-1]]
            if len(cells) != 6 or cells[0] in ("Skill", "---"):
                continue
            rows[cells[0]] = cells
        on_disk = {d for d in os.listdir(CORE_SKILLS)
                   if os.path.isdir(os.path.join(CORE_SKILLS, d))}
        for name in sorted(on_disk - set(rows)):
            self.fail("core/shield/PROVENANCE.md has no row for skill "
                      "%r" % name)
        for name in sorted(set(rows) - on_disk):
            self.fail("core/shield/PROVENANCE.md lists skill %r, which "
                      "does not exist on disk" % name)
        for name, cells in sorted(rows.items()):
            if any(not cell for cell in cells):
                self.fail("core/shield/PROVENANCE.md row for skill %r "
                          "has an empty column" % name)
            if cells[4] not in ("PASS", "FAIL", "not run"):
                self.fail("core/shield/PROVENANCE.md row for skill %r: "
                          "static eval %r is not PASS/FAIL/not run"
                          % (name, cells[4]))
            if cells[3] not in ("yes", "no"):
                self.fail("core/shield/PROVENANCE.md row for skill %r: "
                          "golden run %r is not yes/no" % (name, cells[3]))
        release_path = os.path.join(CORE_COMMANDS, "release.md")
        if os.path.isfile(release_path):
            _fm, body = parse_frontmatter(read_text(release_path))
            chain = self.chain_section(body)
            if "skill:shield-scan" not in chain:
                self.fail("core/commands/release.md: the release gate "
                          "is missing — its Chain must name "
                          "skill:shield-scan")
        rule_path = os.path.join(CORE_RULES, "release-standards.md")
        if os.path.isfile(rule_path):
            rule_text = read_text(rule_path)
            if "Release gate" not in rule_text \
                    or "blocks the tag" not in rule_text:
                self.fail("core/rules/release-standards.md: the release "
                          "gate is not stated — it must say a red Shield "
                          "result blocks the tag")

    # ---------------------------------------------- security depth (P11)
    def check_security_depth(self):
        """Security + compliance depth: the review tool, the checklist,
        the depth templates, the 12 worked examples, and the command
        wiring that makes the depth executable."""
        if not os.path.isfile(PEAK_SECURITY_SCRIPT):
            self.fail("scripts/peak_security.py is missing")
        if not os.path.isfile(COMPLIANCE_CHECKLIST):
            self.fail("core/shield/compliance-checklist.md is missing")
        for template in SECURITY_TEMPLATES:
            path = os.path.join(CORE_TEMPLATES, template)
            if not os.path.isfile(path):
                self.fail("core/templates/%s is missing" % template)
                continue
            if "When to use" not in read_text(path):
                self.fail("core/templates/%s: missing when-to-use note"
                          % template)
        # The depth skills point at the depth they add, so the family
        # is one family with executable depth, not two families.
        depth_links = {
            "pentest-prep": "pentest-run",
            "compliance-check": "peak_security.py",
            "supply-chain-audit": "supply-chain-sign",
            "threat-model": "THREAT-MODEL.md",
        }
        for skill, marker in sorted(depth_links.items()):
            path = os.path.join(CORE_SKILLS, skill, "SKILL.md")
            if os.path.isfile(path) and marker not in read_text(path):
                self.fail("core/skills/%s/SKILL.md: must name %s, so the "
                          "depth it adds stays reachable" % (skill, marker))
        for name in SECURITY_EXAMPLES:
            directory = os.path.join(EXAMPLES_DIR, name)
            if not os.path.isdir(directory):
                self.fail("examples/%s is missing" % name)
                continue
            for required in ("README.md", "THREAT-MODEL.md",
                             "package.json"):
                if not os.path.isfile(os.path.join(directory, required)):
                    self.fail("examples/%s/%s is missing"
                              % (name, required))
            readme = os.path.join(directory, "README.md")
            if os.path.isfile(readme) \
                    and "## Data" not in read_text(readme):
                self.fail("examples/%s/README.md: missing the ## Data "
                          "section" % name)
        # The commands chain the depth.
        expected = {
            "pentest-prep": ("skill:pentest-run",),
            "compliance": ("agent:shield-engineer",),
            "shield": ("agent:security-auditor",),
            "deps": ("skill:supply-chain-sign",),
            "security-review": ("skill:threat-model",),
        }
        for command, refs in sorted(expected.items()):
            path = os.path.join(CORE_COMMANDS, command + ".md")
            if not os.path.isfile(path):
                self.fail("core/commands/%s.md is missing" % command)
                continue
            _fm, body = parse_frontmatter(read_text(path))
            chain = self.chain_section(body)
            for ref in refs:
                if ref not in chain:
                    self.fail("core/commands/%s.md: its Chain must name "
                              "%s" % (command, ref))

    # ----------------------------------------------------------- memory
    def check_memory(self):
        """Peak Memory format, instinct schema, templates, examples."""
        if not os.path.isdir(CORE_MEMORY):
            self.fail("core/memory/ directory is missing")
            return
        format_path = os.path.join(CORE_MEMORY, "FORMAT.md")
        if not os.path.isfile(format_path):
            self.fail("core/memory/FORMAT.md is missing")
        else:
            _fm, body = parse_frontmatter(read_text(format_path))
            for section in ("layout", "sessions", "facts", "instincts",
                            "search", "guardrails"):
                if not has_section(body, section):
                    self.fail("core/memory/FORMAT.md: missing %r section"
                              % section)
        schema_path = os.path.join(CORE_MEMORY, "instinct-schema.md")
        if not os.path.isfile(schema_path):
            self.fail("core/memory/instinct-schema.md is missing")
        else:
            schema_text = read_text(schema_path)
            for field in INSTINCT_SCHEMA_FIELDS:
                if "`%s`" % field not in schema_text:
                    self.fail("core/memory/instinct-schema.md: missing "
                              "field %r" % field)
            for status in ("pending", "approved", "rejected"):
                if status not in schema_text:
                    self.fail("core/memory/instinct-schema.md: missing "
                              "status %r" % status)
        for template in MEMORY_TEMPLATES:
            path = os.path.join(CORE_TEMPLATES, template)
            if not os.path.isfile(path):
                self.fail("core/templates/%s is missing" % template)
                continue
            if "When to use:" not in read_text(path):
                self.fail("core/templates/%s: missing when-to-use note"
                          % template)
        example = os.path.join(CORE_MEMORY, "examples",
                               "approved-instinct-example.md")
        if not os.path.isfile(example):
            self.fail("core/memory/examples/approved-instinct-example.md "
                      "is missing")
        else:
            fm, _body = parse_frontmatter(read_text(example))
            if fm.get("status") != "approved":
                self.fail("core/memory/examples/approved-instinct-example.md: "
                          "status is not 'approved'")
            if not re.match(r"^inst-\d{8}-\d{3}$", fm.get("id", "")):
                self.fail("core/memory/examples/approved-instinct-example.md: "
                          "id %r is not inst-YYYYMMDD-nnn"
                          % fm.get("id", ""))
        if not os.path.isfile(PEAK_MEMORY_SCRIPT):
            self.fail("scripts/peak_memory.py is missing")

    # ------------------------------------------- context + research
    def check_research(self):
        """Context Engine + Research system: families, crew, format,
        the research-first gate, and the command wiring."""
        for name in RESEARCH_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Research family is missing skill %r" % name)
        for name in CONTEXT_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Context family is missing skill %r" % name)
        for name in RESEARCH_AGENTS:
            agent_path = os.path.join(CORE_AGENTS, name + ".md")
            if not os.path.isfile(agent_path):
                self.fail("Research roster is missing agent %r" % name)
        if not os.path.isdir(CORE_CONTEXT):
            self.fail("core/context/ directory is missing")
            return
        policy_path = os.path.join(CORE_CONTEXT, "POLICY.md")
        if not os.path.isfile(policy_path):
            self.fail("core/context/POLICY.md is missing")
        else:
            _fm, body = parse_frontmatter(read_text(policy_path))
            for section in ("budgets", "pinning", "pruning", "metrics",
                            "layout"):
                if not has_section(body, section):
                    self.fail("core/context/POLICY.md: missing %r section"
                              % section)
        format_path = os.path.join(CORE_CONTEXT, "PACK-FORMAT.md")
        if not os.path.isfile(format_path):
            self.fail("core/context/PACK-FORMAT.md is missing")
        else:
            _fm, body = parse_frontmatter(read_text(format_path))
            for section in ("pinned", "summaries", "filed", "left out",
                            "history"):
                if not has_section(body, section):
                    self.fail("core/context/PACK-FORMAT.md: missing %r "
                              "section" % section)
        for example in ("context-pack-example.md", "metrics-example.md"):
            if not os.path.isfile(os.path.join(CORE_CONTEXT, "examples",
                                               example)):
                self.fail("core/context/examples/%s is missing" % example)
        for template in RESEARCH_TEMPLATES:
            path = os.path.join(CORE_TEMPLATES, template)
            if not os.path.isfile(path):
                self.fail("core/templates/%s is missing" % template)
                continue
            if "When to use:" not in read_text(path):
                self.fail("core/templates/%s: missing when-to-use note"
                          % template)
        # The research-first gate: the rule states it, /spec and /plan
        # chain it, and the eval rule records context with it.
        rule_path = os.path.join(CORE_RULES, "research-standards.md")
        if not os.path.isfile(rule_path):
            self.fail("core/rules/research-standards.md is missing")
        else:
            rule_text = read_text(rule_path)
            if "research-first gate" not in rule_text \
                    or "refused" not in rule_text:
                self.fail("core/rules/research-standards.md: the gate is "
                          "not stated — it must say a plan with a missing "
                          "citation is refused")
        eval_path = os.path.join(CORE_RULES, "eval-standards.md")
        if os.path.isfile(eval_path):
            eval_text = read_text(eval_path)
            if "Context:" not in eval_text \
                    or "context-metrics.json" not in eval_text:
                self.fail("core/rules/eval-standards.md: the context "
                          "rule is missing — golden runs must record "
                          "context, in context-metrics.json")
        chains = {}
        for command in ("spec", "plan", "context", "research", "compare",
                        "golden"):
            path = os.path.join(CORE_COMMANDS, command + ".md")
            if not os.path.isfile(path):
                self.fail("core/commands/%s.md is missing" % command)
                continue
            _fm, body = parse_frontmatter(read_text(path))
            chains[command] = self.chain_section(body)
        for command in ("spec", "plan"):
            chain = chains.get(command, "")
            if "agent:research-lead" not in chain:
                self.fail("core/commands/%s.md: the research-first gate "
                          "is missing — its Chain must name "
                          "agent:research-lead" % command)
            if "skill:research-first" not in chain:
                self.fail("core/commands/%s.md: its Chain must name "
                          "skill:research-first" % command)
        chain = chains.get("context", "")
        for ref in ("agent:context-engineer", "skill:context-pack",
                    "skill:context-prune", "skill:context-measure"):
            if ref not in chain:
                self.fail("core/commands/context.md: its Chain must name "
                          "%s" % ref)
        chain = chains.get("research", "")
        for ref in ("agent:research-lead", "skill:research-first",
                    "skill:docs-check", "skill:evidence-pack"):
            if ref not in chain:
                self.fail("core/commands/research.md: its Chain must "
                          "name %s" % ref)
        if "skill:compare-options" not in chains.get("compare", ""):
            self.fail("core/commands/compare.md: its Chain must name "
                      "skill:compare-options")
        if "skill:context-measure" not in chains.get("golden", ""):
            self.fail("core/commands/golden.md: its Chain must name "
                      "skill:context-measure")
        # /context and /research no longer front a later phase: their
        # Requires notes are gone.
        for command in ("context", "research"):
            path = os.path.join(CORE_COMMANDS, command + ".md")
            if os.path.isfile(path):
                _fm, body = parse_frontmatter(read_text(path))
                if re.search(r"(?m)^## Requires\b", body):
                    self.fail("core/commands/%s.md: still carries a "
                              "Requires note — the system it fronted is "
                              "built now" % command)
        # The licence line: research-time comparison vs release-time audit.
        check_path = os.path.join(CORE_SKILLS, "license-check", "SKILL.md")
        audit_path = os.path.join(CORE_SKILLS, "licence-audit", "SKILL.md")
        if os.path.isfile(check_path) \
                and "licence-audit" not in read_text(check_path):
            self.fail("core/skills/license-check/SKILL.md: must name "
                      "licence-audit, so the line between comparing "
                      "candidates and auditing what ships stays visible")
        if os.path.isfile(audit_path) \
                and "license-check" not in read_text(audit_path):
            self.fail("core/skills/licence-audit/SKILL.md: must name "
                      "license-check, so the line between auditing what "
                      "ships and comparing candidates stays visible")
        if not os.path.isfile(PEAK_CONTEXT_SCRIPT):
            self.fail("scripts/peak_context.py is missing")
        if not os.path.isfile(PEAK_RESEARCH_SCRIPT):
            self.fail("scripts/peak_research.py is missing")

    # ------------------------------------------------------------ ship
    def check_ship(self):
        """Ship and operate: the family, the crew, the templates, the
        tool, and the command wiring."""
        for name in SHIP_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Ship family is missing skill %r" % name)
        for name in SHIP_AGENTS:
            agent_path = os.path.join(CORE_AGENTS, name + ".md")
            if not os.path.isfile(agent_path):
                self.fail("Ship roster is missing agent %r" % name)
        for template in SHIP_TEMPLATES:
            path = os.path.join(CORE_TEMPLATES, template)
            if not os.path.isfile(path):
                self.fail("core/templates/%s is missing" % template)
                continue
            if "When to use:" not in read_text(path):
                self.fail("core/templates/%s: missing when-to-use note"
                          % template)
        if not os.path.isfile(PEAK_SHIP_SCRIPT):
            self.fail("scripts/peak_ship.py is missing")
        # The ship commands chain the new crew and skills.
        expected = {
            "docker": ("agent:docker-engineer", "skill:docker-setup",
                       "skill:health-check"),
            "ci": ("agent:ci-engineer", "skill:ci-setup"),
            "deploy": ("agent:devops-engineer", "skill:deploy",
                       "skill:deploy-verification"),
            "release": ("skill:release-rollout",),
            "rollback": ("agent:devops-engineer", "skill:rollback-plan",
                         "skill:deploy-verification"),
            "health": ("agent:monitoring-engineer", "skill:health-check"),
            "monitor": ("agent:monitoring-engineer",
                        "skill:monitoring-setup", "skill:uptime-slo"),
            "incident": ("agent:incident-engineer",
                         "skill:incident-response", "skill:incident-comms",
                         "skill:postmortem"),
            "backup": ("agent:backup-engineer", "skill:backup-plan",
                       "skill:restore-runbook"),
            "restore": ("skill:restore-runbook",
                        "skill:deploy-verification"),
            "version": ("skill:version-tag",),
            "tag": ("skill:version-tag",),
            "checklist": ("skill:deploy-checklist",),
            "postmortem": ("agent:incident-engineer",
                           "skill:postmortem"),
            "publish": ("skill:release-rollout",),
        }
        for command, refs in sorted(expected.items()):
            path = os.path.join(CORE_COMMANDS, command + ".md")
            if not os.path.isfile(path):
                self.fail("core/commands/%s.md is missing" % command)
                continue
            _fm, body = parse_frontmatter(read_text(path))
            chain = self.chain_section(body)
            for ref in refs:
                if ref not in chain:
                    self.fail("core/commands/%s.md: its Chain must name "
                              "%s" % (command, ref))
        # /docker and /ci no longer front a later phase: their
        # Requires notes are gone.
        for command in ("docker", "ci"):
            path = os.path.join(CORE_COMMANDS, command + ".md")
            if os.path.isfile(path):
                _fm, body = parse_frontmatter(read_text(path))
                if re.search(r"(?m)^## Requires\b", body):
                    self.fail("core/commands/%s.md: still carries a "
                              "Requires note — the system it fronted is "
                              "built now" % command)
        # The release skill prepares; release-rollout moves the version
        # to users. The two must say so, so they are never confused.
        release_path = os.path.join(CORE_SKILLS, "release", "SKILL.md")
        rollout_path = os.path.join(CORE_SKILLS, "release-rollout",
                                    "SKILL.md")
        if os.path.isfile(release_path) \
                and "release-rollout" not in read_text(release_path):
            self.fail("core/skills/release/SKILL.md: must name "
                      "release-rollout, so the line between preparing a "
                      "release and rolling it out stays visible")
        if os.path.isfile(rollout_path) \
                and "release skill prepares" not in read_text(rollout_path):
            self.fail("core/skills/release-rollout/SKILL.md: must say "
                      "the release skill prepares, so the line between "
                      "preparing and rolling out stays visible")

    def check_mobile_ai(self):
        """Mobile + AI depth: the families, the crew, the templates,
        the RAG tool and its eval set, and the command wiring."""
        for name in MOBILE_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Mobile family is missing skill %r" % name)
        for name in AI_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("AI and LLM family is missing skill %r" % name)
        for name in AI_AGENTS:
            agent_path = os.path.join(CORE_AGENTS, name + ".md")
            if not os.path.isfile(agent_path):
                self.fail("AI + product roster is missing agent %r" % name)
        for template in MOBILE_TEMPLATES + AI_TEMPLATES:
            path = os.path.join(CORE_TEMPLATES, template)
            if not os.path.isfile(path):
                self.fail("core/templates/%s is missing" % template)
                continue
            if "When to use:" not in read_text(path):
                self.fail("core/templates/%s: missing when-to-use note"
                          % template)
        if not os.path.isfile(PEAK_RAG_SCRIPT):
            self.fail("scripts/peak_rag.py is missing")
        if not os.path.isfile(RAG_EVAL_SET):
            self.fail("core/ai/rag-eval-set.json is missing")
        # The mobile crew is the stack specialists — no separate
        # mobile-engineer may exist, or the family would have two owners.
        if os.path.isfile(os.path.join(CORE_AGENTS, "mobile-engineer.md")):
            self.fail("core/agents/mobile-engineer.md must not exist — "
                      "the React Native / Flutter specialists are the "
                      "mobile crew")
        # The guardrails / prompt-injection-review line must stay
        # visible in both skills, so the two are never confused.
        guardrails_path = os.path.join(CORE_SKILLS, "guardrails",
                                       "SKILL.md")
        if os.path.isfile(guardrails_path) \
                and "prompt-injection-review" not in read_text(
                    guardrails_path):
            self.fail("core/skills/guardrails/SKILL.md: must name "
                      "prompt-injection-review, so the runtime-bounds "
                      "skill is never confused with the injection scan")
        injection_path = os.path.join(CORE_SKILLS,
                                      "prompt-injection-review", "SKILL.md")
        if os.path.isfile(injection_path) \
                and "guardrails" not in read_text(injection_path):
            self.fail("core/skills/prompt-injection-review/SKILL.md: "
                      "must name guardrails, so the injection scan is "
                      "never confused with the runtime-bounds skill")
        # The commands chain the new crew and skills.
        expected = {
            "mobile": ("agent:react-native-specialist",
                       "skill:react-native-setup",
                       "agent:flutter-specialist", "skill:flutter-setup",
                       "skill:mobile-screen", "skill:mobile-nav",
                       "skill:mobile-state", "skill:mobile-testing"),
            "ai-feature": ("agent:llm-engineer", "skill:llm-feature",
                           "skill:prompt-design", "skill:eval-set",
                           "skill:guardrails", "agent:backend-developer",
                           "skill:llm-endpoint"),
            "golden": ("skill:eval-set",),
            "team-mobile": ("agent:react-native-specialist",
                            "skill:mobile-nav", "skill:offline-sync",
                            "skill:mobile-testing"),
            "team-ai": ("agent:llm-engineer", "skill:prompt-design",
                        "skill:eval-set", "skill:guardrails",
                        "skill:llm-endpoint"),
        }
        for command, refs in sorted(expected.items()):
            path = os.path.join(CORE_COMMANDS, command + ".md")
            if not os.path.isfile(path):
                self.fail("core/commands/%s.md is missing" % command)
                continue
            _fm, body = parse_frontmatter(read_text(path))
            chain = self.chain_section(body)
            for ref in refs:
                if ref not in chain:
                    self.fail("core/commands/%s.md: its Chain must name "
                              "%s" % (command, ref))

    def check_docs_growth_integrations(self):
        """Docs, growth, integrations (Phase 12): the three families,
        the Docs + process roster, the 13 template groups at 180+,
        and the command wiring."""
        for name in DOCS_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Docs and handover family is missing skill %r"
                          % name)
        for name in GROWTH_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Growth and product family is missing skill %r"
                          % name)
        for name in INTEGRATION_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Integrations family is missing skill %r" % name)
        for name in DOCS_AGENTS:
            agent_path = os.path.join(CORE_AGENTS, name + ".md")
            if not os.path.isfile(agent_path):
                self.fail("Docs + process roster is missing agent %r"
                          % name)
        # The distinction lines must stay visible, so near-neighbour
        # skills are never confused.
        distinctions = (
            ("changelog", "changelog-scan",
             "the changelog skill writes this project's changelog; "
             "changelog-scan reads an upstream project's"),
            ("handover-doc", "session-handover",
             "handover-doc is the maintainer handover; session-handover "
             "is the next-session note"),
            ("runbook", "restore-runbook",
             "runbook writes the runbook for any operation; "
             "restore-runbook restores data specifically"),
        )
        for skill, other, _why in distinctions:
            path = os.path.join(CORE_SKILLS, skill, "SKILL.md")
            if os.path.isfile(path) and other not in read_text(path):
                self.fail("core/skills/%s/SKILL.md: must name %r, so the "
                          "two are never confused" % (skill, other))
        # Template groups: every group at its target, every member
        # present with a when-to-use note, no template in two groups,
        # and the total at 180+.
        seen = {}
        total = 0
        for group, (target, members) in sorted(TEMPLATE_GROUPS.items()):
            if len(members) != target:
                self.fail("template group %r lists %d members for a "
                          "target of %d" % (group, len(members), target))
            for member in members:
                if member in seen:
                    self.fail("core/templates/%s is in two groups: %r "
                              "and %r" % (member, seen[member], group))
                seen[member] = group
                total += 1
                path = os.path.join(CORE_TEMPLATES, member)
                if not os.path.isfile(path):
                    self.fail("core/templates/%s is missing" % member)
                    continue
                text = read_text(path)
                if "When to use:" not in text:
                    self.fail("core/templates/%s: missing when-to-use "
                              "note" % member)
                if "When not to use:" not in text:
                    self.fail("core/templates/%s: missing when-not-to-use "
                              "note" % member)
        on_disk = {f for f in os.listdir(CORE_TEMPLATES)
                   if f.endswith(".md")}
        extra = on_disk - set(seen)
        if extra:
            self.fail("core/templates/ has %d file(s) in no group: %s"
                      % (len(extra), ", ".join(sorted(extra))))
        if total < 180:
            self.fail("templates total %d, below the 180 target" % total)
        # The commands chain the new crew and skills.
        expected = {
            "readme": ("agent:technical-writer", "skill:readme",
                       "skill:doc-review"),
            "docs": ("agent:technical-writer", "skill:doc-structure",
                     "skill:doc-sync", "skill:doc-review"),
            "api-docs": ("agent:api-documenter", "skill:api-docs",
                         "skill:doc-review"),
            "handover": ("skill:handover-doc",),
            "adr": ("skill:adr-writer",),
            "onboarding": ("agent:technical-writer",
                           "skill:contribution-guide",
                           "skill:onboarding-flow"),
            "faq": ("agent:technical-writer", "skill:support-docs"),
        }
        for command, refs in sorted(expected.items()):
            path = os.path.join(CORE_COMMANDS, command + ".md")
            if not os.path.isfile(path):
                self.fail("core/commands/%s.md is missing" % command)
                continue
            _fm, body = parse_frontmatter(read_text(path))
            chain = self.chain_section(body)
            for ref in refs:
                if ref not in chain:
                    self.fail("core/commands/%s.md: its Chain must name "
                              "%s" % (command, ref))

    def check_prototype(self):
        """Prototype and explore (Phase 2 remainder, slice 1): the 12
        family skills exist, the prototyper agent exists, and the
        distinction lines between near-neighbour skills stay visible,
        so no two are ever confused."""
        for name in PROTOTYPE_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Prototype and explore family is missing skill "
                          "%r" % name)
        for name in PROTOTYPE_AGENTS:
            agent_path = os.path.join(CORE_AGENTS, name + ".md")
            if not os.path.isfile(agent_path):
                self.fail("Prototype and explore family is missing agent "
                          "%r" % name)
        distinctions = (
            ("prototype", "spike",
             "a prototype is a working thing a user can touch; a spike "
             "investigates and writes an answer"),
            ("experiment", "experiment-design",
             "experiment runs the controlled experiment; "
             "experiment-design designs it"),
            ("cut-scope", "mvp-scope",
             "cut-scope shrinks an existing scope; mvp-scope defines "
             "the floor"),
            ("mvp-scope", "cut-scope",
             "mvp-scope defines the floor; cut-scope shrinks an "
             "existing scope"),
            ("wireframe", "clickable-prototype",
             "a wireframe is static low-fidelity layout; a "
             "clickable-prototype is interactive with fake data"),
            ("clickable-prototype", "wireframe",
             "a clickable-prototype is interactive with fake data; a "
             "wireframe is static low-fidelity layout"),
            ("prototype-review", "code-review",
             "prototype-review judges a prototype against its "
             "question; code-review reviews production code"),
            ("prototype-measure", "experiment",
             "prototype-measure judges the prototype against its "
             "original question; experiment runs a control-vs-variant "
             "test"),
            ("prototype-measure", "context-measure",
             "prototype-measure judges the prototype; context-measure "
             "measures tokens"),
        )
        for skill, other, _why in distinctions:
            path = os.path.join(CORE_SKILLS, skill, "SKILL.md")
            if os.path.isfile(path) and other not in read_text(path):
                self.fail("core/skills/%s/SKILL.md: must name %r, so the "
                          "two are never confused" % (skill, other))

    def check_build_backend(self):
        """Build backend (Phase 2 remainder, slice 2): the 30 family
        skills exist, the 9 plan-named backend agents exist, and the
        distinction lines between near-neighbour skills stay visible,
        so no two are ever confused."""
        for name in BACKEND_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Build backend family is missing skill %r"
                          % name)
        for name in BACKEND_AGENTS:
            agent_path = os.path.join(CORE_AGENTS, name + ".md")
            if not os.path.isfile(agent_path):
                self.fail("Build backend family is missing agent %r"
                          % name)
        distinctions = (
            ("rbac-setup", "auth-setup",
             "rbac-setup decides what a signed-in user may do; "
             "auth-setup proves who the user is"),
            ("email-setup", "email-integrate",
             "email-setup is the project-side sending workflow; "
             "email-integrate integrates one provider"),
            ("cache-setup", "cache-layer",
             "cache-setup provisions the store and policy; cache-layer "
             "is the in-code layer"),
            ("cache-layer", "cache-setup",
             "cache-layer is the in-code layer; cache-setup provisions "
             "the store and policy"),
            ("search-setup", "search-integrate",
             "search-setup builds search over the project's own data; "
             "search-integrate integrates one provider"),
            ("realtime-setup", "websocket-api",
             "realtime-setup is the whole realtime system; "
             "websocket-api is one endpoint"),
            ("websocket-api", "realtime-setup",
             "websocket-api is one endpoint; realtime-setup is the "
             "whole realtime system"),
            ("webhook-setup", "webhook-consume",
             "webhook-setup sends webhooks out; webhook-consume "
             "receives them"),
            ("billing-setup", "payment-integrate",
             "billing-setup is the project's billing domain; "
             "payment-integrate integrates one provider"),
            ("api-versioning", "version-tag",
             "api-versioning versions the API contract; version-tag "
             "tags a release"),
            ("rate-limit", "middleware",
             "rate-limit is the limiting policy; middleware is the "
             "pipeline mechanism"),
            ("pagination", "crud-module",
             "pagination is the list contract; crud-module builds the "
             "whole module"),
            ("error-handling", "middleware",
             "error-handling is the error shape and mapping; "
             "middleware is where the handler lives"),
            ("request-validation", "error-handling",
             "request-validation rejects bad input; error-handling "
             "shapes the response"),
            ("service-layer", "repository-pattern",
             "service-layer holds business rules; repository-pattern "
             "holds data access"),
            ("repository-pattern", "service-layer",
             "repository-pattern holds data access; service-layer holds "
             "business rules"),
            ("middleware", "error-handling",
             "middleware is the pipeline mechanism; error-handling is "
             "the error shape one middleware applies"),
            ("background-worker", "node-queues",
             "background-worker is the worker process; node-queues is "
             "one BullMQ job"),
            ("cron-job", "background-worker",
             "cron-job runs on a schedule; background-worker runs on "
             "demand from a queue"),
            ("event-handler", "webhook-setup",
             "event-handler handles an internal event; webhook-setup "
             "delivers an event outside"),
            ("graphql-api", "build-api",
             "graphql-api is the GraphQL schema and resolvers; "
             "build-api is contract-first REST"),
            ("dto-design", "request-validation",
             "dto-design shapes the objects; request-validation checks "
             "the incoming shape"),
            ("connection-pool", "repository-pattern",
             "connection-pool owns connections; repository-pattern owns "
             "queries"),
            ("api-gateway", "middleware",
             "api-gateway is the edge for all services; middleware is "
             "in-process for one service"),
        )
        for skill, other, _why in distinctions:
            path = os.path.join(CORE_SKILLS, skill, "SKILL.md")
            if os.path.isfile(path) and other not in read_text(path):
                self.fail("core/skills/%s/SKILL.md: must name %r, so the "
                          "two are never confused" % (skill, other))

    def check_build_frontend(self):
        """Build frontend (Phase 2 remainder, slice 3): the 28 family
        skills exist, the 7 plan-named frontend agents exist, and the
        distinction lines between near-neighbour skills stay visible,
        so no two are ever confused."""
        for name in FRONTEND_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Build frontend family is missing skill %r"
                          % name)
        for name in FRONTEND_AGENTS:
            agent_path = os.path.join(CORE_AGENTS, name + ".md")
            if not os.path.isfile(agent_path):
                self.fail("Build frontend family is missing agent %r"
                          % name)
        distinctions = (
            ("a11y-check", "mobile-accessibility",
             "a11y-check audits a web page; mobile-accessibility "
             "builds a native screen"),
            ("a11y-check", "keyboard-navigation",
             "a11y-check audits accessibility; keyboard-navigation "
             "implements the keyboard support"),
            ("keyboard-navigation", "a11y-check",
             "keyboard-navigation implements keyboard support; "
             "a11y-check audits it"),
            ("animation-pass", "build-component",
             "animation-pass checks finished UI; build-component "
             "builds one component"),
            ("animation-pass", "design-system",
             "animation-pass checks motion against the tokens; "
             "design-system defines them"),
            ("design-system", "component-library",
             "design-system defines tokens and rules; "
             "component-library is the built library"),
            ("component-library", "design-system",
             "component-library is the built library; design-system "
             "defines tokens and rules"),
            ("design-system", "theme-setup",
             "design-system is the whole system; theme-setup is the "
             "theme tokens alone"),
            ("theme-setup", "design-system",
             "theme-setup is the theme tokens alone; design-system is "
             "the whole system"),
            ("design-to-code", "build-page",
             "design-to-code translates a design into code; "
             "build-page builds a page from the spec"),
            ("design-to-code", "build-component",
             "design-to-code maps elements to components; "
             "build-component builds one component"),
            ("i18n-ready", "build-page",
             "i18n-ready restructures a page for translation; "
             "build-page builds the page"),
            ("i18n-ready", "seo-page",
             "i18n-ready is translation structure; seo-page is "
             "one page's search tags"),
            ("seo-page", "seo-audit",
             "seo-page implements one page's SEO; seo-audit audits "
             "the whole site"),
            ("seo-page", "landing-optimise",
             "seo-page is one page's search tags; landing-optimise "
             "is conversion"),
            ("theme-setup", "dark-mode",
             "theme-setup defines the tokens and light base; "
             "dark-mode adds the switch"),
            ("dark-mode", "theme-setup",
             "dark-mode adds the switch on top of theme-setup's "
             "tokens"),
            ("theme-setup", "mobile-theming",
             "theme-setup is the web theme; mobile-theming is the "
             "native theme"),
            ("dark-mode", "mobile-theming",
             "dark-mode is the web switch; mobile-theming is the "
             "native theme"),
            ("form-validation", "build-form",
             "form-validation decides what counts as valid; "
             "build-form builds the form"),
            ("form-validation", "input-validation-audit",
             "form-validation is client UX validation; "
             "input-validation-audit is the security audit"),
            ("client-routing", "deep-links",
             "client-routing is web routes; deep-links open native "
             "screens from outside"),
            ("client-routing", "navigation",
             "client-routing is the route map; navigation is the UI "
             "on top of it"),
            ("navigation", "client-routing",
             "navigation is the UI on top of the route map; "
             "client-routing is the map"),
            ("data-fetching", "api-client-gen",
             "data-fetching is the runtime pattern; api-client-gen "
             "generates the typed client"),
            ("data-fetching", "mobile-api-client",
             "data-fetching is the web pattern; mobile-api-client is "
             "the native client"),
            ("loading-states", "error-states",
             "loading-states is what shows while loading may succeed; "
             "error-states is what shows once it has failed"),
            ("error-states", "loading-states",
             "error-states is what shows once loading has failed; "
             "loading-states is what shows while it may succeed"),
            ("error-states", "mobile-error-states",
             "error-states is the web version; mobile-error-states "
             "is the native version"),
            ("navigation", "mobile-nav",
             "navigation is web navigation; mobile-nav is native "
             "navigation"),
            ("data-table", "build-component",
             "data-table is one complex component built end to end; "
             "build-component builds one component"),
            ("data-table", "pagination",
             "data-table is the table consuming the contract; "
             "pagination is the contract itself"),
            ("modal-dialog", "build-component",
             "modal-dialog is one dialog built end to end; "
             "build-component builds one component"),
            ("modal-dialog", "toast-notifications",
             "modal-dialog stops the user and waits; "
             "toast-notifications informs and leaves"),
            ("toast-notifications", "modal-dialog",
             "toast-notifications informs and leaves; modal-dialog "
             "stops the user and waits"),
            ("toast-notifications", "mobile-notifications",
             "toast-notifications is web in-app feedback; "
             "mobile-notifications is native notifications"),
            ("image-optimise", "build-page",
             "image-optimise works on the images inside a page; "
             "build-page builds the page"),
            ("image-optimise", "seo-page",
             "image-optimise owns image performance; seo-page owns "
             "the search-facing decisions"),
            ("font-setup", "theme-setup",
             "font-setup loads the named fonts; theme-setup names "
             "them in the type scale"),
            ("font-setup", "design-system",
             "font-setup is the loading side of the type scale; "
             "design-system defines the scale"),
            ("css-architecture", "design-system",
             "css-architecture organises where rules live; "
             "design-system defines the tokens"),
            ("css-architecture", "theme-setup",
             "css-architecture decides file layout and cascade; "
             "theme-setup defines token values"),
            ("charts-ui", "data-table",
             "charts-ui is the picture of the data; data-table is "
             "the exact read"),
            ("charts-ui", "build-component",
             "charts-ui decides what the chart honestly shows; "
             "build-component decides how the component is shaped"),
        )
        for skill, other, _why in distinctions:
            path = os.path.join(CORE_SKILLS, skill, "SKILL.md")
            if os.path.isfile(path) and other not in read_text(path):
                self.fail("core/skills/%s/SKILL.md: must name %r, so the "
                          "two are never confused" % (skill, other))

    def check_start_plan(self):
        """Start and plan (Phase 2 remainder, slice 4): the 22 family
        skills exist, the 3 serving agents exist, and the distinction
        lines between near-neighbour skills stay visible, so no two
        are ever confused."""
        for name in START_PLAN_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Start and plan family is missing skill %r"
                          % name)
        for name in START_PLAN_AGENTS:
            agent_path = os.path.join(CORE_AGENTS, name + ".md")
            if not os.path.isfile(agent_path):
                self.fail("Start and plan family is missing agent %r"
                          % name)
        distinctions = (
            ("brainstorm", "discovery",
             "brainstorm explores solution approaches once the goal is "
             "fixed; discovery explores the problem before the goal is "
             "fixed"),
            ("brainstorm", "compare-options",
             "brainstorm generates the approaches and recommends one; "
             "compare-options scores options on agreed criteria"),
            ("discovery", "feasibility",
             "discovery learns the problem from people; feasibility "
             "tests a proposed solution against reality"),
            ("discovery", "research-first",
             "discovery learns the problem from people; research-first "
             "checks versions and official docs"),
            ("estimate", "task-breakdown",
             "estimate sizes the work; task-breakdown splits it into "
             "tasks"),
            ("estimate", "feasibility",
             "estimate sizes a goal assumed buildable; feasibility "
             "decides whether that assumption holds"),
            ("estimate", "capacity-plan",
             "estimate sizes the work; capacity-plan sizes the team's "
             "available time"),
            ("feasibility", "discovery",
             "feasibility tests a proposed solution; discovery learns "
             "the problem"),
            ("feasibility", "estimate",
             "feasibility decides whether the goal can be built; "
             "estimate says how big it is"),
            ("risk-register", "assumption-log",
             "risk-register tracks what may go wrong; assumption-log "
             "records what the plan takes as true"),
            ("risk-register", "sprint-status",
             "risk-register tracks what may go wrong later; "
             "sprint-status reports what is blocked now"),
            ("roadmap", "milestone-plan",
             "roadmap orders the milestones; milestone-plan defines "
             "one of them"),
            ("roadmap", "backlog-groom",
             "roadmap is the themes the items serve; backlog-groom "
             "orders the items themselves"),
            ("milestone-plan", "roadmap",
             "milestone-plan defines one milestone; roadmap orders "
             "them"),
            ("milestone-plan", "sprint-plan",
             "milestone-plan is the checkpoint the sprints serve; "
             "sprint-plan fills one sprint"),
            ("sprint-plan", "task-breakdown",
             "sprint-plan selects which tasks fit this sprint; "
             "task-breakdown splits the milestone into tasks"),
            ("sprint-plan", "capacity-plan",
             "sprint-plan fills the sprint; capacity-plan is the "
             "supply it fills against"),
            ("sprint-status", "sprint-retro",
             "sprint-status reports where the work stands while it "
             "happens; sprint-retro judges how the sprint went"),
            ("sprint-status", "risk-register",
             "sprint-status measures the work against the plan; "
             "risk-register tracks what may go wrong later"),
            ("stakeholder-map", "kickoff",
             "stakeholder-map names the people; kickoff meets them"),
            ("stakeholder-map", "discovery",
             "stakeholder-map names the decision-makers; discovery "
             "learns the problem from the people in pain"),
            ("task-breakdown", "dependency-map",
             "task-breakdown produces the task list; dependency-map "
             "records the edges between its tasks"),
            ("task-breakdown", "sprint-plan",
             "task-breakdown splits the milestone into tasks; "
             "sprint-plan selects which fit one sprint"),
            ("dependency-map", "task-breakdown",
             "dependency-map records the edges; task-breakdown "
             "produces the list"),
            ("dependency-map", "roadmap",
             "dependency-map records the actual edges; roadmap "
             "orders the themes"),
            ("assumption-log", "risk-register",
             "assumption-log records what the plan takes as true; "
             "risk-register tracks what may go wrong"),
            ("assumption-log", "discovery",
             "assumption-log gives each relied-on question a test; "
             "discovery writes unknowns as open questions"),
            ("capacity-plan", "estimate",
             "capacity-plan sizes the team's available time; "
             "estimate sizes the work"),
            ("capacity-plan", "sprint-plan",
             "capacity-plan measures the supply; sprint-plan "
             "consumes it"),
            ("backlog-groom", "roadmap",
             "backlog-groom orders the items; roadmap is the themes "
             "they serve"),
            ("backlog-groom", "sprint-plan",
             "backlog-groom keeps the list ready; sprint-plan "
             "consumes the groomed backlog"),
            ("sprint-retro", "sprint-status",
             "sprint-retro judges how the sprint went after it ends; "
             "sprint-status reports where the work stands"),
            ("sprint-retro", "sprint-plan",
             "sprint-retro's improvements are inputs to the next "
             "sprint-plan, not a second plan"),
            ("success-criteria", "spec-writer",
             "success-criteria are for the whole goal; spec-writer's "
             "acceptance criteria are per feature"),
            ("success-criteria", "feasibility",
             "success-criteria say what counts as built well; "
             "feasibility asks whether the goal can be built"),
            ("kickoff", "start",
             "kickoff aligns the people after the goal is approved; "
             "start is the onboarding loop that fixes the goal"),
            ("kickoff", "stakeholder-map",
             "kickoff meets the people; stakeholder-map names them"),
        )
        for skill, other, _why in distinctions:
            path = os.path.join(CORE_SKILLS, skill, "SKILL.md")
            if os.path.isfile(path) and other not in read_text(path):
                self.fail("core/skills/%s/SKILL.md: must name %r, so the "
                          "two are never confused" % (skill, other))

    def check_data(self):
        """Data (Phase 2 remainder, slice 5): the 20 family skills
        exist, the 6 Data agents exist, and the distinction lines
        between near-neighbour skills stay visible, so no two are
        ever confused. backup-plan belongs to Data and load-test to
        Quality testing per the plan — neither is re-counted here."""
        for name in DATA_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Data family is missing skill %r" % name)
        for name in DATA_AGENTS:
            agent_path = os.path.join(CORE_AGENTS, name + ".md")
            if not os.path.isfile(agent_path):
                self.fail("Data family is missing agent %r" % name)
        distinctions = (
            ("seed-data", "migration",
             "seed-data fills rows; migration changes the schema"),
            ("seed-data", "data-import",
             "seed-data is fixed demo rows; data-import loads real "
             "external data"),
            ("seed-data", "data-quality",
             "seed-data fills rows; data-quality checks the values"),
            ("query-optimise", "query-plan",
             "query-optimise fixes what the plan finds; query-plan "
             "reads the plan"),
            ("query-optimise", "index-audit",
             "query-optimise fixes one measured query; index-audit "
             "reviews every index"),
            ("query-optimise", "schema-design",
             "query-optimise works with the schema as it is; "
             "schema-design shapes the model"),
            ("data-import", "data-export",
             "data-import brings data in; data-export takes it out"),
            ("data-import", "etl-pipeline",
             "data-import is one load; etl-pipeline is the repeatable "
             "pipeline"),
            ("data-import", "seed-data",
             "data-import loads real data; seed-data is fixed demo "
             "rows"),
            ("data-export", "data-import",
             "data-export takes data out; data-import brings it in"),
            ("data-export", "backup-plan",
             "data-export is data for use; backup-plan is a copy for "
             "restore"),
            ("data-export", "data-anonymise",
             "data-export moves data out; data-anonymise makes "
             "personal data safe to share"),
            ("index-audit", "query-optimise",
             "index-audit reviews every index; query-optimise fixes "
             "one measured query"),
            ("index-audit", "schema-design",
             "index-audit reviews indexes against real queries; "
             "schema-design chooses the initial ones"),
            ("index-audit", "data-partition",
             "index-audit reviews indexes; data-partition changes "
             "which indexes are needed"),
            ("etl-pipeline", "data-import",
             "etl-pipeline is the repeatable pipeline; data-import "
             "is one load"),
            ("etl-pipeline", "data-quality",
             "etl-pipeline moves the data; data-quality checks it"),
            ("etl-pipeline", "data-export",
             "etl-pipeline is the whole pipeline; data-export is "
             "one extract"),
            ("data-quality", "etl-pipeline",
             "data-quality checks the data; etl-pipeline moves it"),
            ("data-quality", "audit-log",
             "data-quality checks values; audit-log records who "
             "changed them"),
            ("data-quality", "seed-data",
             "data-quality checks values; seed-data fills rows that "
             "must pass the checks"),
            ("schema-review", "schema-design",
             "schema-review judges a proposed change; schema-design "
             "proposes it"),
            ("schema-review", "migration",
             "schema-review judges the change; migration applies it"),
            ("schema-review", "index-audit",
             "schema-review checks the index impact of a change; "
             "index-audit checks indexes in production"),
            ("query-plan", "query-optimise",
             "query-plan reads the plan; query-optimise fixes what "
             "it finds"),
            ("query-plan", "index-audit",
             "query-plan shows which index was used; index-audit "
             "decides which should exist"),
            ("data-dictionary", "schema-design",
             "data-dictionary documents what fields mean; "
             "schema-design writes the tables"),
            ("data-dictionary", "data-quality",
             "data-dictionary defines the rules; data-quality "
             "checks them"),
            ("audit-log", "logging-setup",
             "audit-log records who changed which row; "
             "logging-setup records service events"),
            ("audit-log", "data-quality",
             "audit-log records changes; data-quality checks values"),
            ("audit-log", "soft-delete",
             "audit-log records the delete; soft-delete keeps the "
             "row"),
            ("soft-delete", "migration",
             "soft-delete is the pattern; migration adds the column"),
            ("soft-delete", "data-retention",
             "soft-delete keeps the row for the undo window; "
             "data-retention decides when it is really deleted"),
            ("soft-delete", "audit-log",
             "soft-delete keeps the row; audit-log records the "
             "delete"),
            ("multi-tenant-data", "rbac-setup",
             "multi-tenant-data isolates whose data it is; "
             "rbac-setup controls who may do what"),
            ("multi-tenant-data", "data-partition",
             "multi-tenant-data is logical isolation; "
             "data-partition is physical layout"),
            ("multi-tenant-data", "schema-design",
             "multi-tenant-data decides how tenants share tables; "
             "schema-design writes the tables"),
            ("data-retention", "backup-plan",
             "data-retention deletes originals; backup-plan keeps "
             "copies"),
            ("data-retention", "soft-delete",
             "data-retention decides when a row is really deleted; "
             "soft-delete keeps it for the undo window"),
            ("data-retention", "data-anonymise",
             "data-retention deletes the row; data-anonymise keeps "
             "the shape without the person"),
            ("replication-setup", "backup-plan",
             "replication-setup is a live copy for reads; "
             "backup-plan is a point-in-time copy for restore"),
            ("replication-setup", "connection-pool",
             "replication-setup adds read endpoints; "
             "connection-pool reuses connections"),
            ("replication-setup", "disaster-recovery",
             "replication-setup keeps the service up; "
             "disaster-recovery brings it back"),
            ("data-partition", "index-audit",
             "data-partition changes which indexes are needed; "
             "index-audit reviews the indexes"),
            ("data-partition", "schema-design",
             "data-partition changes the physical layout; "
             "schema-design chooses the shape"),
            ("data-partition", "query-optimise",
             "data-partition prunes rows before the query sees "
             "them; query-optimise rewrites the query"),
            ("data-anonymise", "data-export",
             "data-anonymise makes personal data safe to share; "
             "data-export moves data out"),
            ("data-anonymise", "ai-privacy",
             "data-anonymise scrubs data for non-production use; "
             "ai-privacy keeps personal data out of AI calls"),
            ("data-anonymise", "data-retention",
             "data-anonymise keeps the shape without the person; "
             "data-retention deletes the row"),
        )
        for skill, other, _why in distinctions:
            path = os.path.join(CORE_SKILLS, skill, "SKILL.md")
            if os.path.isfile(path) and other not in read_text(path):
                self.fail("core/skills/%s/SKILL.md: must name %r, so the "
                          "two are never confused" % (skill, other))

    def check_quality_testing(self):
        """Quality testing (Phase 2 remainder, slice 6): the 24
        family skills exist, the 9 Quality agents exist, and the
        distinction lines between near-neighbour skills stay visible,
        so no two are ever confused. load-test belongs to Quality
        testing per the plan — it is not re-counted in Ship. The
        /flaky command chains flaky-fix and /regression chains
        regression-test; both skills exist now, so the chains name
        them instead of the generic e2e-test step."""
        for name in QUALITY_TESTING_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Quality testing family is missing skill %r"
                          % name)
        for name in QUALITY_TESTING_AGENTS:
            agent_path = os.path.join(CORE_AGENTS, name + ".md")
            if not os.path.isfile(agent_path):
                self.fail("Quality testing family is missing agent %r"
                          % name)
        distinctions = (
            ("visual-regression", "e2e-test",
             "visual-regression proves the journey looks right; "
             "e2e-test proves it works"),
            ("visual-regression", "a11y-check",
             "visual-regression checks rendered pixels; a11y-check "
             "audits usability"),
            ("visual-regression", "snapshot-test",
             "visual-regression compares rendered pixels; "
             "snapshot-test compares serialised output"),
            ("mutation-test", "unit-test",
             "mutation-test proves the test can fail; unit-test "
             "proves it passes"),
            ("mutation-test", "coverage-gate",
             "mutation-test counts mutants killed; coverage-gate "
             "counts lines run"),
            ("flaky-fix", "test-isolation",
             "flaky-fix triages any flaky test; test-isolation "
             "prevents shared-state causes"),
            ("flaky-fix", "e2e-test",
             "flaky-fix fixes journeys that flicker; e2e-test "
             "writes them"),
            ("coverage-gate", "mutation-test",
             "coverage-gate counts lines run; mutation-test counts "
             "mutants killed"),
            ("test-data", "seed-data",
             "test-data designs per-test data; seed-data fills "
             "fixed demo rows"),
            ("test-data", "data-quality",
             "test-data builds the data tests use; data-quality "
             "checks dataset values"),
            ("snapshot-test", "visual-regression",
             "snapshot-test compares serialised output; "
             "visual-regression compares rendered pixels"),
            ("snapshot-test", "unit-test",
             "snapshot-test asserts output shape has not drifted; "
             "unit-test asserts behaviour"),
            ("property-test", "unit-test",
             "property-test checks invariants over generated "
             "inputs; unit-test checks examples"),
            ("property-test", "integration-test",
             "property-test checks generated-input properties; "
             "integration-test checks cross-module behaviour"),
            ("api-test", "contract-test",
             "api-test checks API behaviour; contract-test checks "
             "shape against the written contract"),
            ("api-test", "e2e-test",
             "api-test works at the HTTP level; e2e-test works "
             "through the UI"),
            ("performance-test", "load-test",
             "performance-test asserts single-request budgets; "
             "load-test sustains concurrent load"),
            ("performance-test", "performance-review",
             "performance-test proves budgets in CI; "
             "performance-review judges slowness"),
            ("accessibility-test", "a11y-check",
             "accessibility-test writes automated checks into the "
             "suite; a11y-check audits a finished page"),
            ("accessibility-test", "mobile-accessibility",
             "accessibility-test covers the web suite; "
             "mobile-accessibility covers mobile screens"),
            ("regression-test", "bug-fix",
             "regression-test owns the guard suite; bug-fix fixes "
             "one bug and adds its test"),
            ("regression-test", "e2e-test",
             "regression-test guards fixed bugs; e2e-test covers "
             "journeys"),
            ("test-isolation", "flaky-fix",
             "test-isolation prevents shared-state flakes at the "
             "source; flaky-fix triages a test already flaky"),
            ("test-isolation", "integration-test",
             "test-isolation keeps each test's state separate; "
             "integration-test crosses module boundaries"),
            ("test-review", "code-review",
             "test-review reviews the tests; code-review reviews "
             "the change"),
            ("test-review", "eval-set",
             "test-review judges test code; eval-set judges AI "
             "features"),
            ("chaos-test", "load-test",
             "chaos-test injects failures; load-test measures "
             "under expected traffic"),
            ("chaos-test", "disaster-recovery",
             "chaos-test proves survival; disaster-recovery is "
             "the plan for coming back"),
            ("chaos-test", "incident-plan",
             "chaos-test rehearses the failure; incident-plan "
             "writes what to do when it happens"),
            ("database-test", "integration-test",
             "database-test targets the data layer; "
             "integration-test crosses modules"),
            ("database-test", "migration",
             "database-test proves the schema change; migration "
             "applies it"),
            ("database-test", "data-quality",
             "database-test checks data-layer behaviour; "
             "data-quality checks dataset values"),
            ("mock-strategy", "stub-api",
             "mock-strategy decides test doubles inside tests; "
             "stub-api is a fake API for prototypes"),
            ("mock-strategy", "unit-test",
             "mock-strategy decides which double and where; "
             "unit-test uses the doubles"),
            ("acceptance-test", "e2e-test",
             "acceptance-test proves criteria pass; e2e-test "
             "proves a journey works"),
            ("acceptance-test", "spec-writer",
             "acceptance-test executes the criteria; spec-writer "
             "writes them"),
        )
        for skill, other, _why in distinctions:
            path = os.path.join(CORE_SKILLS, skill, "SKILL.md")
            if os.path.isfile(path) and other not in read_text(path):
                self.fail("core/skills/%s/SKILL.md: must name %r, so the "
                          "two are never confused" % (skill, other))
        for command, skill in (("flaky", "flaky-fix"),
                               ("regression", "regression-test")):
            path = os.path.join(CORE_COMMANDS, command + ".md")
            if not os.path.isfile(path):
                self.fail("Quality testing family is missing command "
                          "/%s" % command)
                continue
            chain = self.chain_section(read_text(path))
            if "skill:%s" % skill not in chain:
                self.fail("core/commands/%s.md: chain must name "
                          "skill:%s" % (command, skill))

    def check_quality_review(self):
        """Quality review (Phase 2 remainder, slice 7): the 18
        family skills exist, the 9 Quality agents exist, and the
        distinction lines between near-neighbour skills stay visible,
        so no two are ever confused. tech-debt is the plan-named
        skill that was still missing; the other 10 slots were
        unnamed in the plan and named in slice 7. No command chains
        a slice-7 skill — /review stays per-change (code-review)
        and tech-debt is a register, not a per-change step."""
        for name in QUALITY_REVIEW_SKILLS:
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Quality review family is missing skill %r"
                          % name)
        for name in QUALITY_REVIEW_AGENTS:
            agent_path = os.path.join(CORE_AGENTS, name + ".md")
            if not os.path.isfile(agent_path):
                self.fail("Quality review family is missing agent %r"
                          % name)
        distinctions = (
            ("tech-debt", "refactor",
             "tech-debt decides what to pay down; refactor does the "
             "restructuring"),
            ("tech-debt", "root-cause",
             "tech-debt tracks known shortcuts; root-cause finds why "
             "a failure recurred"),
            ("tech-debt", "code-review",
             "tech-debt is the register across the codebase; "
             "code-review flags debt in one change"),
            ("api-review", "contract-test",
             "api-review judges the contract itself; contract-test "
             "tests the API against it"),
            ("api-review", "api-test",
             "api-review judges the design of API behaviour; "
             "api-test checks behaviour at the wire"),
            ("api-review", "code-review",
             "api-review reviews the API as a promise to callers; "
             "code-review reviews the change as code"),
            ("ui-review", "a11y-check",
             "ui-review judges the screen against its design and "
             "states; a11y-check audits accessibility"),
            ("ui-review", "design-to-code",
             "ui-review checks the translation after it is built; "
             "design-to-code translates the design"),
            ("ui-review", "animation-pass",
             "ui-review checks the still screen first; "
             "animation-pass judges motion"),
            ("dependency-review", "dependency-audit",
             "dependency-review judges one change's dependency diff; "
             "dependency-audit audits the whole project"),
            ("dependency-review", "dependency-scan",
             "dependency-review checks the change that adopts a "
             "dependency; dependency-scan evaluates the candidate"),
            ("dependency-review", "licence-audit",
             "dependency-review flags a licence change in the diff; "
             "licence-audit checks licences across the project"),
            ("migration-review", "migration",
             "migration-review judges whether a migration is safe to "
             "apply; migration applies it"),
            ("migration-review", "schema-review",
             "migration-review judges the run itself; schema-review "
             "reviews the schema change"),
            ("migration-review", "database-test",
             "migration-review is the judgement before the test; "
             "database-test tests the data layer"),
            ("config-review", "env-audit",
             "config-review judges one change's config diff; "
             "env-audit audits all environment values"),
            ("config-review", "secrets-audit",
             "config-review flags a secret in the diff; "
             "secrets-audit sweeps for secrets"),
            ("config-review", "deploy-checklist",
             "config-review checks the config the deploy steps "
             "depend on; deploy-checklist writes the steps"),
            ("logging-review", "logging-setup",
             "logging-review judges the log lines one change adds; "
             "logging-setup sets up logging"),
            ("logging-review", "audit-log",
             "logging-review checks operational logs; audit-log "
             "records who changed which row"),
            ("logging-review", "ai-telemetry",
             "logging-review applies the never-user-data rule to "
             "every log line; ai-telemetry logs AI calls"),
            ("error-handling-review", "error-handling",
             "error-handling-review judges whether error paths "
             "follow the shape; error-handling defines the shape"),
            ("error-handling-review", "error-states",
             "error-handling-review checks the paths behind the UI; "
             "error-states builds the failure UI"),
            ("error-handling-review", "bug-fix",
             "error-handling-review checks paths before a failure is "
             "reported; bug-fix fixes one reported failure"),
            ("dead-code-review", "refactor",
             "dead-code-review removes code that is not alive; "
             "refactor restructures code that is alive"),
            ("dead-code-review", "code-review",
             "dead-code-review sweeps a module on a schedule; "
             "code-review reviews a change as it arrives"),
            ("dead-code-review", "test-review",
             "dead-code-review checks whether dead code is kept "
             "alive only by a test; test-review reviews the tests"),
            ("design-review", "design-to-code",
             "design-review judges the design before it is approved "
             "for translation; design-to-code translates it"),
            ("design-review", "prototype-review",
             "design-review reviews the design itself; "
             "prototype-review reviews a prototype"),
            ("design-review", "doc-review",
             "design-review reviews a design for buildability; "
             "doc-review reviews a document for accuracy"),
            ("review-response", "code-review",
             "review-response answers the findings; code-review "
             "writes them"),
            ("review-response", "bug-fix",
             "review-response fixes findings, which are not all "
             "bugs; bug-fix fixes one reported failure"),
            ("review-response", "build-fix",
             "review-response fixes what a reviewer found; "
             "build-fix fixes a broken build"),
        )
        for skill, other, _why in distinctions:
            path = os.path.join(CORE_SKILLS, skill, "SKILL.md")
            if os.path.isfile(path) and other not in read_text(path):
                self.fail("core/skills/%s/SKILL.md: must name %r, so the "
                          "two are never confused" % (skill, other))

    def check_ship_remainder(self):
        """Phase 2 remainder, slice 8 (the final slice): the Ship
        family's last 2 unnamed slots, named in the slice, plus the
        plan-named nextjs-upgrade — and the seat it takes. The plan
        names 4 Stack deep-dives + 12 unnamed slots = 16; the family
        held 3 named + 13 unnamed fills = 16 while nextjs-upgrade
        was still missing, so exactly one unnamed fill was surplus.
        The recorded call (validate_data.py, CHANGELOG): go-cli is
        the extra — it stays on disk, evaluated and synced, in the
        "Stack deep-dives (extra)" family, and no longer counts
        toward the 320. This check pins that call: go-cli must be
        in the extra family and nowhere else, and nextjs-upgrade
        must be in the plan family. The distinction lines between
        the 3 new skills and their near neighbours stay visible,
        so no two are ever confused."""
        for name in ("canary-deploy", "feature-flag", "nextjs-upgrade"):
            skill_path = os.path.join(CORE_SKILLS, name, "SKILL.md")
            if not os.path.isfile(skill_path):
                self.fail("Ship remainder is missing skill %r" % name)
        deep_dives = FAMILY_MEMBERS.get("Stack deep-dives", ())
        deep_dives_extra = FAMILY_MEMBERS.get(
            "Stack deep-dives (extra)", ())
        if "nextjs-upgrade" not in deep_dives:
            self.fail("nextjs-upgrade must be in the Stack deep-dives "
                      "plan family")
        if "go-cli" in deep_dives:
            self.fail("go-cli must not be in the Stack deep-dives plan "
                      "family — it is the recorded extra (slice 8)")
        if deep_dives_extra != ("go-cli",):
            self.fail("the Stack deep-dives (extra) family must hold "
                      "exactly go-cli, the recorded extra (slice 8)")
        if len(deep_dives) != 16:
            self.fail("Stack deep-dives plan family lists %d skills, "
                      "not its target of 16" % len(deep_dives))
        distinctions = (
            ("canary-deploy", "release-rollout",
             "canary-deploy runs one stage as a live traffic slice; "
             "release-rollout plans the stages"),
            ("canary-deploy", "deploy-verification",
             "canary-deploy judges a slice while it lands; "
             "deploy-verification proves a deploy after it lands"),
            ("canary-deploy", "rollback-plan",
             "canary-deploy decides to stop; rollback-plan decides "
             "how to get back"),
            ("canary-deploy", "feature-flag",
             "canary-deploy shifts traffic between two deployed "
             "versions; feature-flag switches behaviour inside one "
             "version"),
            ("feature-flag", "release-rollout",
             "feature-flag exposes behaviour inside a deployed "
             "version; release-rollout moves a version to users"),
            ("feature-flag", "release",
             "feature-flag decides who sees behaviour; release ships "
             "a version"),
            ("feature-flag", "canary-deploy",
             "feature-flag switches behaviour within one version; "
             "canary-deploy shifts traffic between two versions"),
            ("feature-flag", "deploy",
             "feature-flag decides whether live code runs; deploy "
             "puts code live"),
            ("nextjs-upgrade", "nextjs-app-router",
             "nextjs-upgrade changes the framework version under "
             "every route; nextjs-app-router builds one route on the "
             "version the app already has"),
            ("nextjs-upgrade", "upgrade-scan",
             "nextjs-upgrade executes the upgrade; upgrade-scan "
             "researches the path between two versions"),
            ("nextjs-upgrade", "nextjs-testing",
             "nextjs-upgrade runs the whole suite to prove the "
             "upgrade changed nothing; nextjs-testing adds tests for "
             "a page"),
            ("nextjs-upgrade", "compatibility-scan",
             "nextjs-upgrade moves the app to the version that "
             "passed; compatibility-scan vets one candidate version"),
        )
        for skill, other, _why in distinctions:
            path = os.path.join(CORE_SKILLS, skill, "SKILL.md")
            if os.path.isfile(path) and other not in read_text(path):
                self.fail("core/skills/%s/SKILL.md: must name %r, so the "
                          "two are never confused" % (skill, other))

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
        # Compiled bytecode is a build artifact, not source: importing
        # the studio_check package writes core/hooks/studio_check/
        # __pycache__/*.pyc, and CPython constant-folds the hook's
        # obfuscated ".clau" + "de" into ".claude" there — flagging it
        # would fail every validate run that follows any hook import.
        # (check_names below already prunes __pycache__ the same way.)
        for dirpath, dirnames, filenames in os.walk(CORE):
            dirnames[:] = [d for d in dirnames if d != "__pycache__"]
            for filename in sorted(filenames):
                if filename.endswith(".pyc"):
                    continue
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

    # ------------------------------------------- coverage audit (Phase 13)
    def check_coverage(self):
        """The coverage audit is generated and true: the three files
        scripts/coverage.py writes match a fresh generation, and the
        budget-exceptions file is valid (every entry has skill, reason
        and token count; no duplicates). The budget GATE itself (an
        over-budget skill fails the eval) lives in run_evals.py —
        this check is only the file's shape."""
        try:
            sys.path.insert(0, os.path.join(ROOT, "scripts"))
            import coverage as coverage_gen
            outputs = [
                (os.path.join(CORE_SKILLS, "INDEX.md"),
                 coverage_gen.build_skills_index()),
                (os.path.join(CORE_AGENTS, "INDEX.md"),
                 coverage_gen.build_agents_index()),
                (os.path.join(ROOT, "docs", "COVERAGE.md"),
                 coverage_gen.build_coverage_doc()),
            ]
            for path, content in outputs:
                rel = os.path.relpath(path, ROOT)
                if not os.path.isfile(path):
                    self.fail("%s is missing — run scripts/coverage.py"
                              % rel)
                elif read_text(path) != content:
                    self.fail("%s is stale — run scripts/coverage.py"
                              % rel)
        except Exception as exc:  # noqa: BLE001 — a broken import is a fail
            self.fail("coverage audit could not be generated: %s" % exc)
        exceptions_path = os.path.join(ROOT, "scripts",
                                       "context-budget-exceptions.json")
        if not os.path.isfile(exceptions_path):
            self.fail("scripts/context-budget-exceptions.json is missing")
            return
        try:
            data = json.loads(read_text(exceptions_path))
        except ValueError as exc:
            self.fail("scripts/context-budget-exceptions.json is not "
                      "valid JSON: %s" % exc)
            return
        seen = set()
        for entry in data.get("exceptions", []):
            skill = entry.get("skill")
            if not skill or not entry.get("reason") \
                    or not isinstance(entry.get("tokens"), int):
                self.fail("budget exception entry %r is missing skill, "
                          "reason or token count" % (entry,))
            elif skill in seen:
                self.fail("duplicate budget exception for %s" % skill)
            seen.add(skill)

    # ------------------------------------------- eval report (Phase 13)
    def check_eval_report(self):
        """The published eval report matches the latest runs: it
        exists, and a fresh render from the current matrix +
        studio-tests run is identical except for the timestamp line.
        A render refusal (missing inputs, or matrix and studio tests
        from different commits) fails here with the refusal's
        reason — run both on the same commit first."""
        report_path = os.path.join(ROOT, "docs", "EVAL-REPORT.md")
        if not os.path.isfile(report_path):
            self.fail("docs/EVAL-REPORT.md is missing — run "
                      "scripts/eval_report.py")
            return
        try:
            sys.path.insert(0, os.path.join(ROOT, "scripts"))
            import eval_report
            fresh = eval_report.render()
        except SystemExit as exc:
            self.fail("docs/EVAL-REPORT.md cannot be rendered: %s" % exc)
            return
        except Exception as exc:  # noqa: BLE001 — a broken import is a fail
            self.fail("docs/EVAL-REPORT.md cannot be rendered: %s" % exc)
            return
        if eval_report.normalize(read_text(report_path)) != \
                eval_report.normalize(fresh):
            self.fail("docs/EVAL-REPORT.md is stale — run "
                      "scripts/eval_report.py")

    # -------------------------------------- fresh install (Phase 14)
    def check_fresh_install(self):
        """The fresh-install record is present, true and fresh: the
        results JSON exists and its run passed, and the published doc
        matches a fresh render from that JSON except for the timestamp
        line. The record names the commit it was run on; a later
        commit does not fail this check (the record is the last
        release run, re-run by the CI fresh-install step), but the
        doc must never claim a commit it was not run on."""
        results_path = os.path.join(ROOT, "scripts",
                                    "fresh-install-results.json")
        doc_path = os.path.join(ROOT, "docs", "FRESH-INSTALL.md")
        if not os.path.isfile(results_path):
            self.fail("scripts/fresh-install-results.json is missing — "
                      "run scripts/fresh_install_test.py")
            return
        if not os.path.isfile(doc_path):
            self.fail("docs/FRESH-INSTALL.md is missing — run "
                      "scripts/fresh_install_test.py")
            return
        try:
            data = json.loads(read_text(results_path))
        except ValueError as exc:
            self.fail("scripts/fresh-install-results.json is not valid "
                      "JSON: %s" % exc)
            return
        if not data.get("commit"):
            self.fail("fresh-install results name no commit")
        if not data.get("pass"):
            self.fail("fresh-install results record a failed run")
        try:
            sys.path.insert(0, os.path.join(ROOT, "scripts"))
            import fresh_install_test
            fresh = fresh_install_test.render_doc(data)
        except Exception as exc:  # noqa: BLE001 — a broken import is a fail
            self.fail("docs/FRESH-INSTALL.md cannot be rendered: %s" % exc)
            return
        if fresh_install_test.normalize(read_text(doc_path)) != \
                fresh_install_test.normalize(fresh):
            self.fail("docs/FRESH-INSTALL.md is stale — run "
                      "scripts/fresh_install_test.py")

    # ------------------------------------------------------------ run
    def run(self):
        print("validate_core: checking core/ ...")
        self.check_agents()
        self.check_skills()
        self.check_rules()
        self.check_commands()
        self.check_shield()
        self.check_security_depth()
        self.check_memory()
        self.check_research()
        self.check_ship()
        self.check_mobile_ai()
        self.check_docs_growth_integrations()
        self.check_prototype()
        self.check_build_backend()
        self.check_build_frontend()
        self.check_start_plan()
        self.check_data()
        self.check_quality_testing()
        self.check_quality_review()
        self.check_ship_remainder()
        self.check_no_model_names()
        self.check_names()
        self.check_links()
        self.check_coverage()
        if not self.skip_fresh_install_check:
            self.check_fresh_install()
        if not self.skip_report_check:
            self.check_eval_report()
        if self.errors:
            print("validate_core: FAILED — %d error(s) "
                  "(%d agents, %d skills, %d rules, %d commands checked)"
                  % (len(self.errors), self.counts["agents"],
                     self.counts["skills"], self.counts["rules"],
                     self.counts["commands"]))
            return 1
        print("validate_core: OK — %d agents, %d skills, %d rules, "
              "%d commands, 0 errors" % (self.counts["agents"],
                                         self.counts["skills"],
                                         self.counts["rules"],
                                         self.counts["commands"]))
        return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Validate the DevPeak core.")
    parser.add_argument("--skip-report-check", action="store_true",
                        help="Skip the eval-report freshness check "
                             "(for the eval harness, which regenerates "
                             "the report at the end of its own run).")
    parser.add_argument("--skip-fresh-install-check", action="store_true",
                        help="Skip the fresh-install record check "
                             "(for the fresh-install test, which "
                             "produces the record it would check).")
    args = parser.parse_args()
    sys.exit(Checker(skip_report_check=args.skip_report_check,
                     skip_fresh_install_check=args.skip_fresh_install_check
                     ).run())
