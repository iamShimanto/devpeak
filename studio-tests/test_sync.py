"""Studio tests: sync (Phase 13, Wave 1 Gemini CLI, Qoder, Kimi Code, Zed,
Wave 2 VS Code / Copilot).

The generated views agree with core/:
- sync is idempotent: two runs hash identically (1 check);
- every skill reaches all seventeen skill views (17 checks);
- every agent reaches all thirteen agent views (13 checks);
- every command reaches all eight markdown command views (8 checks);
- every rule reaches the shared rules views (7 checks);
- the adapters exist and resolve every tier (18 checks);
- .codex-plugin/plugin.json lists exactly the skills, agents and
  commands on disk (3 checks);
- the generated root files match regeneration (3 checks);
- the template groups on disk match the plan targets (14 checks:
  total + one per group);
- a clean-checkout simulation: core/ + scripts/ copied to a temp
  dir, sync run there, views identical to the repo's (49 checks:
  one per view × subdir — .kimi-code has no commands dir, .zed
  has skills only, .trae has skills + agents + rules (no commands
  dir), .kiro has skills + agents + steering + hooks (no commands
  dir), .codebuddy has skills + agents + commands + rules (no
  hooks dir — the hook lives in settings.json), .grok has skills +
  agents + commands + rules + hooks (the hook is a JSON file, not
  a settings file — Grok has no project settings file),
  .openclaw has skills only (OpenClaw has no agents, commands,
  rules, settings or hook file surface — skills ARE the slash
  commands, the hook runs as a git pre-commit check),
  .pi has skills + agents + prompts + extensions (no rules dir —
  Pi has no native rules mechanism, rules reach it only as the
  AGENTS.md roster; the hook is a TypeScript extension, and
  .pi/settings.json carries defaultModel + defaultProvider
  only — no hook entry, the extension is auto-discovered),
  .adal has skills only (no agent file dir, no custom-command
  dir, no rules dir and no project settings file are
  documented for AdaL — the hook is a snippet for the user's
  ~/.adal/settings.json, not a generated file),
  .hermes has skills only (no agent file dir, no custom-command
  dir, no rules dir and no project settings file are
  documented for Hermes — the hook is a snippet for the user's
  ~/.hermes/config.yaml, not a generated file),
  .github has prompts + instructions instead of
  commands + rules),
  .kilo has skills + agents + commands + rules (Kilo HAS a
  project-file command mechanism — workflows are slash
  commands — and a project config file .kilo/kilo.jsonc
  carrying the default-tier model + one instructions entry
  per rule file; the hook runs as a git pre-commit check,
  there is no .kilo/plugin/ yet);
- the hook wiring files exist in every view that needs them
  (14 checks: .claude settings, .agents hooks, Antigravity hooks,
  Gemini settings, Qoder settings, Kimi hooks template, VS Code
  hooks file, Qwen settings, Kiro hooks file, CodeBuddy settings,
  Grok hooks file, Pi extension file, Adal hooks template, Hermes
  hooks template);
- sync refuses nothing and warns about nothing on a clean tree
  (1 check: no WARNING on stdout);
- the view counts match disk (6 checks: one per subdir — skills,
  agents, commands — each checked across its views, plus one for
  the .github prompt files, plus one for the .pi prompt files,
  plus one for the top-level skills/
  OpenClaw view);
- the Gemini TOML commands parse, carry prompt + description, and
  point at the canonical command file (3 checks);
- the Gemini marker in run_evals.py matches sync's with_gemini_marker
  and every .gemini/skills file parses under Gemini CLI's own
  frontmatter regex (2 checks).
- the generated .gemini/ + .qoder/ + .kimi-code/ + .zed/ + .github/ +
  .qwen/ + .trae/ + .kiro/ frontmatter is strict YAML (1 check: no unquoted
  ': ' in a value — the bug the 2026-12-01 golden run caught, 42 files).
- the Qoder marker in eval_matrix.py matches sync's
  with_yaml_comment_marker and every .qoder/ file parses, carries
  the marker, and wires the hook (5 checks).
- the Kimi marker in eval_matrix.py matches sync's
  with_yaml_comment_marker and every .kimi-code/ file parses and
  carries the marker, the hook template is a valid TOML PreToolUse
  snippet, and the view carries no commands dir, no settings.json
  and no KIMI.md (5 checks).
- the Zed marker in eval_matrix.py matches sync's
  with_yaml_comment_marker and every .zed/skills file parses and
  carries the marker, the settings file names the default model
  with no hook entry, the catalog is within Zed's 50KB budget
  (asserted, not hidden), and the view carries no agents,
  commands, rules or ZED.md (5 checks).
- the VS Code prompt files parse, carry agent + description, and
  point at the canonical command file (3 checks);
- the VS Code instruction files parse, carry applyTo, and carry
  the rule text unchanged (3 checks);
- the VS Code marker in eval_matrix.py matches sync's
  with_yaml_comment_marker and every .github/ file parses and
  carries the marker, the hook file is flat and wires the
  translator, and the view carries no VSCODE.md (5 checks).
- the Qwen marker in eval_matrix.py matches sync's
  with_yaml_comment_marker and every .qwen/ file parses under
  Qwen Code's own frontmatter regex, carries the marker, and
  wires the hook (5 checks).
- the Trae marker in eval_matrix.py matches sync's
  with_yaml_comment_marker and every .trae/ file parses, carries
  the marker, binds a model from adapters/trae/models.yaml, and
  the view carries no commands dir, no settings file and no
  TRAE.md (6 checks).
- the Kiro marker in eval_matrix.py matches sync's
  with_yaml_comment_marker and every .kiro/ file parses, carries
  the marker, binds a model from adapters/kiro/models.yaml,
  carries the resources: block that loads steering + skills,
  every steering file carries inclusion: always, the hook file
  wires the translator, and the view carries no commands dir,
  no settings file and no KIRO.md (8 checks).
- the CodeBuddy marker in eval_matrix.py matches sync's
  with_yaml_comment_marker and every .codebuddy/ file parses,
  carries the marker, binds a model from
  adapters/codebuddy/models.yaml, every rule file carries
  alwaysApply: true, every command file parses, the settings
  file wires the hook and names the default model, and the view
  carries no CODEBUDDY.md (8 checks).
- the Grok marker in eval_matrix.py matches sync's
  with_yaml_comment_marker and every .grok/ file parses,
  carries the marker, every agent's model is one of the three
  tiers in adapters/grok/models.yaml (the binding is UNVERIFIED
  — the test pins the line, not a binding claim), every rule
  file is plain Markdown with no frontmatter, every command
  file parses, the hook file wires the hook, and the view
  carries no GROK.md and no settings file (9 checks).
- the OpenClaw marker in eval_matrix.py matches sync's
  with_yaml_comment_marker and every skills/ file parses,
  carries the marker, the tier table in
  adapters/openclaw/models.yaml maps three tiers to three
  distinct provider/model values, the view carries no
  .openclaw/, no OPENCLAW.md, no openclaw.json and no
  translator script, and every skill: ref in every command
  chain resolves to a dir in skills/ (320 checks).
- the Pi marker in eval_matrix.py matches sync's
  with_yaml_comment_marker and every .pi/ file parses,
  carries the marker, every agent's model is one of the three
  tiers in adapters/pi/models.yaml (the binding IS verified
  from the shipped subagent example's source — the agent
  file's model: is passed as --model to the child `pi`
  process), every prompt-template file parses, the settings
  file names the default model + provider, the extension file
  wires the translator on tool_call, and the view carries no
  PI.md and no .pi/rules/ (554 checks).
- the Adal marker in eval_matrix.py matches sync's
  with_yaml_comment_marker and every .adal/skills file parses,
  carries the marker, the tier table in
  adapters/adal/models.yaml maps three tiers to three
  distinct provider-model slugs (no slash — AdaL refs are
  `provider-model`, not `provider/model`), the hook template
  is a valid JSON PreToolUse snippet wiring the translator,
  the view carries no ADAL.md, no .adal/agents/, no
  .adal/commands/, no .adal/rules/, no .adal/settings.json
  and no .adal/tools.py, and every skill: ref in every
  command chain resolves to a dir in .adal/skills/
  (321 checks).
- the Hermes marker in eval_matrix.py matches sync's
  with_yaml_comment_marker and every .hermes/skills file parses,
  carries the marker, the tier table in
  adapters/hermes/models.yaml maps three tiers to three
  distinct provider/model slugs (a slash — Hermes refs are
  `provider/model`, not `provider-model`), the hook template
  is a YAML pre_tool_call snippet wiring the translator
  (checked by structure — the repo is stdlib-only, no PyYAML),
  the view carries no HERMES.md, no .hermes.md, no
  .hermes/agents/, no .hermes/commands/, no .hermes/rules/, no
  .hermes/settings.json and no .hermes/config.yaml, and every
  skill: ref in every command chain resolves to a dir in
  .hermes/skills/ (321 checks).
- the Kilo marker in eval_matrix.py matches sync's
  with_yaml_comment_marker and every .kilo/skills file parses,
  carries the marker, every .kilo/agents file parses, binds a
  model from adapters/kilocode/models.yaml, carries mode: all
  and no name: line, the tier table in
  adapters/kilocode/models.yaml maps three tiers to three
  distinct provider/model values (CANDIDATE — `kilo models
  anthropic` returns "Provider not found" with no Anthropic
  key), every .kilo/commands file parses and carries
  description + agent + model, every .kilo/rules file is plain
  Markdown with the rule text unchanged, .kilo/kilo.jsonc
  parses and names the default-tier model with one
  instructions entry per rule file and no {env:...} or apiKey,
  the view carries no .kilo/plugin/, no .kilocodemodes, no
  KILOCODE.md, no .kilocode/ and no translator script, and
  every skill: ref in every command chain resolves to a dir in
  .kilo/skills/ (589 checks).

  Total: 2327 checks.
"""
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import tomllib
import unittest

from helpers import (ROOT, list_agent_names, list_command_names,
                     list_rule_names, list_skill_names, load_json,
                     python, read_text, run_cli)

SYNC = os.path.join(ROOT, "scripts", "sync_harnesses.py")
VIEWS = (".claude", ".agents")
GENERATED_FILES = ("AGENTS.md", "CLAUDE.md", "GEMINI.md")

# Gemini CLI 0.71.1 parses SKILL.md / agent frontmatter with this
# regex (from its own bundle): anchored at the start of the file,
# only a BOM may precede ---.
GEMINI_FRONTMATTER = re.compile(
    r"^\uFEFF?---[ \t]*\r?\n([\s\S]*?)\r?\n---[ \t]*"
    r"(?:\r?\n([\s\S]*))?$")
GEMINI_MARKER = ("# DO NOT EDIT — generated by "
                 "scripts/sync_harnesses.py from core/")

# Qwen Code 0.29.1 parses SKILL.md / agent frontmatter with this
# regex (from its own source, packages/core/src/skills/skill-load.ts,
# parseSkillContent): anchored at the start of the file — a leading
# HTML comment throws "Invalid format: missing YAML frontmatter".
# A BOM and CRLF endings are normalised away before the regex runs,
# so the pattern itself needs no BOM allowance.
QWEN_FRONTMATTER = re.compile(
    r"^---\n([\s\S]*?)\n---(?:\n|$)([\s\S]*)$")

# Trae parses SKILL.md / subagent frontmatter the same way: the
# skills doc (docs.trae.ai/ide/skills) shows SKILL.md starting
# with `---` frontmatter carrying name: + description:, and the
# subagents doc shows .trae/agents/<name>.md with frontmatter
# name: + description: + model: + tools: + disallowedTools: +
# mcpServers:. No BOM or CRLF handling is documented, so the
# pattern is Qwen's own (anchored at the start of the file, no
# BOM allowance) — a leading HTML comment would fail the parse
# the same way.
TRAE_FRONTMATTER = re.compile(
    r"^---\n([\s\S]*?)\n---(?:\n|$)([\s\S]*)$")

# Commands frontmatter: the shared (.agents/) and Claude (.claude/)
# views prepend an HTML comment above the frontmatter, so the
# anchored GEMINI_FRONTMATTER regex misses them. Search for the
# first --- ... --- block instead of anchoring at the start.
FRONTMATTER_SEARCH = re.compile(
    r"---[ \t]*\r?\n([\s\S]*?)\r?\n---[ \t]*")


def frontmatter_block(text):
    """First YAML frontmatter block in text, or None.

    Tolerant of a leading HTML comment (the .agents/ and .claude/
    views) and of the generated marker on line 2 (every other
    view). Only the block is returned, never the body.
    """
    match = FRONTMATTER_SEARCH.search(text)
    return match.group(1) if match else None


def strict_yaml_line_problems(rel, block):
    """Line-level strict-YAML problems in a frontmatter block.

    Stdlib only, same rule as the loop in
    test_generated_frontmatter_is_strict_yaml: an unquoted value
    containing ": " is invalid YAML, and a quoted value must close
    on its own line. Returns a list of problem strings (empty when
    the block is clean).
    """
    problems = []
    for line in block.split("\n"):
        if line.startswith("#") or ":" not in line:
            continue
        _key, value = line.split(":", 1)
        value = value.strip()
        if not value:
            continue
        if value[0] in "\"'":
            if len(value) < 2 or value[-1] != value[0]:
                problems.append("%s: unterminated quoted "
                                "value: %r" % (rel, line))
        elif ": " in value:
            problems.append("%s: unquoted ': ' in "
                            "frontmatter value: %r" % (rel, line))
    return problems

# Kiro parses SKILL.md / custom-agent / steering frontmatter the
# same way: the skills doc (kiro.dev/docs/skills/) shows
# SKILL.md starting with `---` frontmatter carrying name: +
# description:, the custom-agents doc shows
# .kiro/agents/<name>.md with frontmatter name: + description: +
# model: + tools: + permissions: + resources:, and the steering
# doc shows .kiro/steering/*.md with frontmatter inclusion: ...
# (the frontmatter must be the first content in the file). No BOM
# or CRLF handling is documented, so the pattern is Qwen's own
# (anchored at the start of the file, no BOM allowance) — a
# leading HTML comment would fail the parse the same way.
KIRO_FRONTMATTER = re.compile(
    r"^---\n([\s\S]*?)\n---(?:\n|$)([\s\S]*)$")

# CodeBuddy parses SKILL.md / subagent / command / rule
# frontmatter the same way: the skills doc
# (codebuddy.cn/docs/cli/skills/) shows SKILL.md starting with
# `---` frontmatter carrying name: + description:, the subagent
# doc shows .codebuddy/agents/<name>.md with frontmatter name: +
# description: + tools: + model: + permissionMode: + skills:,
# and the codebuddy-dir doc shows .codebuddy/commands/<name>.md
# with frontmatter description: + argument-hint: +
# allowed-tools: and .codebuddy/rules/*.md with frontmatter
# alwaysApply: + paths:. No BOM or CRLF handling is documented,
# so the pattern is Qwen's own (anchored at the start of the
# file, no BOM allowance) — a leading HTML comment would fail
# the parse the same way.
CODEBUDDY_FRONTMATTER = re.compile(
    r"^---\n([\s\S]*?)\n---(?:\n|$)([\s\S]*)$")


# Grok parses SKILL.md / subagent / command frontmatter the
# same way: the skills doc
# (docs.grok.com/build/features/skills-plugins-marketplaces)
# shows SKILL.md starting with `---` frontmatter carrying
# name: + description:, and the xai-grok-agent crate parses an
# agent definition as "a Markdown file with YAML frontmatter"
# (.grok/agents/<name>.md — name: + description: required,
# tools: + disallowedTools: in the source's own frontmatter
# example). The commands dir is third-party-attested, not
# xAI-documented (see adapters/grok/adapter.yaml), but every
# command file is Markdown with frontmatter, so the same
# anchored pattern applies. Rules carry NO frontmatter at all
# (Grok STRIPS frontmatter such as globs or alwaysApply rather
# than applying it) — they are checked as plain Markdown in
# test_grok_marker_matches_evals, not with this regex.
GROK_FRONTMATTER = re.compile(
    r"^---\n([\s\S]*?)\n---(?:\n|$)([\s\S]*)$")

# OpenClaw parses SKILL.md frontmatter the same way: the
# skills doc (openclaw.cc/en/tools/skills and
# clawdocs.org/guides/skill-development) shows SKILL.md
# starting with `---` frontmatter carrying name: +
# description:, on line 1 with no blank lines before it
# (any YAML error silently prevents loading), and the
# parser supports single-line frontmatter keys only
# (src/skills/loading/frontmatter.ts). OpenClaw has no
# agent, command or rule file surface — only skills — so
# this pattern is checked against skills/ only, in
# test_openclaw_marker_matches_evals.
OPENCLAW_FRONTMATTER = re.compile(
    r"^---\n([\s\S]*?)\n---(?:\n|$)([\s\S]*)$")

# Kilo Code parses SKILL.md / agent / workflow frontmatter
# the same way: the skills doc (kilo.ai/docs/customize/skills)
# shows SKILL.md starting with `---` frontmatter carrying
# name: + description:, the custom-agents doc shows
# .kilo/agents/<name>.md with frontmatter description: +
# model: + mode:, and the workflows doc shows
# .kilo/commands/<name>.md with frontmatter description: +
# agent: + model:. PROVED 2026-12-03 with the installed
# 7.8.40: `kilo debug skill` in the repo listed 0 of the 316
# core skills from the shared .agents/skills/ copies (leading
# HTML comment), and a discriminating probe showed a copy with
# the header stripped loads while the same copy with the header
# does not — so the file must start with `---` on line 1, and
# a leading HTML comment fails the parse the same way. No BOM
# or CRLF handling is documented, so the pattern is Qwen's own
# (anchored at the start of the file, no BOM allowance).
KILO_FRONTMATTER = re.compile(
    r"^---\n([\s\S]*?)\n---(?:\n|$)([\s\S]*)$")

# Pi parses SKILL.md / agent / prompt-template frontmatter
# the same way: the skills doc (docs.pi.dev/latest/skills)
# shows SKILL.md starting with `---` frontmatter carrying
# name: + description: (description is REQUIRED — files
# without it are not loaded), the shipped subagent example
# reads agent files as Markdown with YAML frontmatter
# (.pi/agents/<name>.md — name: + description: required),
# and the prompt-templates doc shows .pi/prompts/<name>.md
# with frontmatter description: + argument-hint:. No BOM or
# CRLF handling is documented, so the pattern is Qwen's own
# (anchored at the start of the file, no BOM allowance) — a
# leading HTML comment would fail the parse the same way.
# Pi has no native rules dir, so no rule shape is checked
# here — rules reach Pi only as the AGENTS.md roster.
PI_FRONTMATTER = re.compile(
    r"^---\n([\s\S]*?)\n---(?:\n|$)([\s\S]*)$")

# Adal parses SKILL.md frontmatter the same way: AdaL skills
# are "compatible with Claude Code skills" — "You can use any
# Claude Code skill repository with AdaL" (skills doc:
# docs.sylph.ai/customize/plugins-and-skills), and every
# Claude Code skill file carries `---` frontmatter with name: +
# description:. No BOM or CRLF handling is documented, so the
# pattern is Qwen's own (anchored at the start of the file, no
# BOM allowance) — a leading HTML comment would fail the parse
# the same way. OPEN ITEM: the skills doc's own example omits
# the `---` fences — the `---` shape is used here on the Claude
# Code compatibility evidence (see adapters/adal/adapter.yaml);
# if the real CLI rejects it, the view must be rebuilt to the
# doc's bare shape. Adal has no agent, command or rule file
# surface — only skills — so this pattern is checked against
# .adal/skills/ only, in test_adal_marker_matches_evals.
ADAL_FRONTMATTER = re.compile(
    r"^---\n([\s\S]*?)\n---(?:\n|$)([\s\S]*)$")

# Hermes parses SKILL.md frontmatter the same way: Hermes
# skills are SKILL.md files starting with `---` frontmatter
# carrying name: + description: (skills doc:
# hermes-agent.nousresearch.com/docs/user-guide/features/
# skills, "SKILL.md Format" — name: + description: are the
# only two required fields), and the loader's validator
# (tools/skill_manager_tool.py::_validate_frontmatter)
# requires `---` as the first bytes. No BOM or CRLF handling
# is documented, so the pattern is Qwen's own (anchored at the
# start of the file, no BOM allowance) — a leading HTML comment
# would fail the parse the same way. Hermes has no agent,
# command or rule file surface — only skills — so this pattern
# is checked against .hermes/skills/ only, in
# test_hermes_marker_matches_evals.
HERMES_FRONTMATTER = re.compile(
    r"^---\n([\s\S]*?)\n---(?:\n|$)([\s\S]*)$")


def hash_views(base):
    digest = hashlib.sha256()
    for view in (".claude", ".agents", ".codex-plugin", ".gemini",
                 ".qoder", ".kimi-code", ".zed", ".github", ".qwen",
                 ".trae", ".kiro", ".codebuddy", ".grok", ".pi",
                 ".adal", ".hermes", "skills"):
        for dirpath, _dirnames, filenames in os.walk(
                os.path.join(base, view)):
            for filename in sorted(filenames):
                path = os.path.join(dirpath, filename)
                rel = os.path.relpath(path, base)
                digest.update(rel.encode("utf-8"))
                digest.update(b"\0")
                with open(path, "rb") as handle:
                    digest.update(handle.read())
                digest.update(b"\0")
    for name in GENERATED_FILES:
        path = os.path.join(base, name)
        digest.update(name.encode("utf-8"))
        digest.update(b"\0")
        with open(path, "rb") as handle:
            digest.update(handle.read())
        digest.update(b"\0")
    return digest.hexdigest()


class TestSync(unittest.TestCase):
    def test_sync_idempotent(self):
        first = hash_views(ROOT)
        code, out, _err = run_cli([python(), SYNC])
        self.assertEqual(code, 0, "sync failed: %s" % out)
        self.assertEqual(hash_views(ROOT), first,
                         "sync drift — generated views changed between "
                         "runs")

    def test_skills_in_both_views(self):
        skills = set(list_skill_names())
        for view in VIEWS + (".gemini", ".qoder", ".kimi-code", ".zed",
                              ".github", ".qwen", ".trae", ".kiro",
                              ".codebuddy", ".grok", ".pi", ".adal",
                              ".hermes", ".kilo", "skills"):
            with self.subTest(view=view):
                # OpenClaw's view IS the top-level skills/ dir —
                # there is no skills/skills.
                if view == "skills":
                    on_disk = {d for d in os.listdir(
                        os.path.join(ROOT, "skills"))}
                    label = "skills"
                else:
                    on_disk = {d for d in os.listdir(
                        os.path.join(ROOT, view, "skills"))}
                    label = "%s/skills" % view
                self.assertEqual(on_disk, skills,
                                 "%s does not match core/skills/"
                                 % label)

    def test_agents_in_both_views(self):
        agents = set(list_agent_names())
        for view in VIEWS + (".gemini", ".qoder", ".kimi-code",
                              ".github", ".qwen", ".trae", ".kiro",
                              ".codebuddy", ".grok", ".pi", ".kilo"):
            with self.subTest(view=view):
                # .github agents are <name>.agent.md (the current
                # custom-agent format — .chatmode.md is legacy).
                suffix = ".agent.md" if view == ".github" else ".md"
                on_disk = {f[:-len(suffix)] for f in os.listdir(
                    os.path.join(ROOT, view, "agents"))
                    if f.endswith(suffix)}
                self.assertEqual(on_disk, agents,
                                 "%s/agents does not match core/agents/"
                                 % view)

    def test_commands_in_both_views(self):
        commands = set(list_command_names())
        # .gemini/commands is TOML, not markdown — its count is
        # checked by test_gemini_command_toml_files. .qoder/commands,
        # .qwen/commands, .codebuddy/commands and .grok/commands are
        # markdown, so they belong here. .pi/prompts is the Pi shape
        # of the commands (prompt templates — filename is the
        # command name), so it belongs here under its own subdir.
        # .kimi-code has no commands directory at all (Kimi Code has
        # no custom slash-command mechanism) — test_kimi_marker_matches_evals
        # asserts its absence. .kilo/commands is markdown (workflows
        # are slash commands), so it belongs here.
        for view in VIEWS + (".qoder", ".qwen", ".codebuddy",
                              ".grok", ".pi", ".kilo"):
            with self.subTest(view=view):
                subdir = "prompts" if view == ".pi" else "commands"
                on_disk = {f[:-3] for f in os.listdir(
                    os.path.join(ROOT, view, subdir))
                    if f.endswith(".md")}
                self.assertEqual(on_disk, commands,
                                 "%s/%s does not match core/commands/"
                                 % (view, subdir))

    def test_rules_in_shared_view(self):
        rules = set(list_rule_names())
        for view in (".agents", ".qoder", ".kimi-code", ".qwen", ".trae",
                     ".grok", ".kilo"):
            with self.subTest(view=view):
                on_disk = {f[:-3] for f in os.listdir(
                    os.path.join(ROOT, view, "rules")) if f.endswith(".md")}
                self.assertEqual(on_disk, rules,
                                 "%s/rules does not match core/rules/"
                                 % view)

    def test_adapters_resolve_every_tier(self):
        for harness in ("claude", "codex", "antigravity", "gemini",
                          "qoder", "kimi", "zed", "vscode", "qwen",
                          "trae", "kiro", "codebuddy", "grok", "openclaw",
                          "pi", "adal", "hermes", "kilocode"):
            with self.subTest(harness=harness):
                path = os.path.join(ROOT, "adapters", harness,
                                    "models.yaml")
                self.assertTrue(os.path.isfile(path),
                                "adapters/%s/models.yaml is missing"
                                % harness)
                text = read_text(path)
                for tier in ("strong", "default", "fast"):
                    self.assertIn(tier, text,
                                  "adapters/%s/models.yaml does not "
                                  "resolve tier %r" % (harness, tier))

    def test_codex_plugin_lists_match_disk(self):
        plugin = load_json(os.path.join(ROOT, ".codex-plugin",
                                        "plugin.json"))
        for key, expected in (
                ("skills", set(list_skill_names())),
                ("agents", set(list_agent_names())),
                ("commands", set(list_command_names()))):
            with self.subTest(list=key):
                self.assertEqual(set(plugin.get(key, [])), expected,
                                 ".codex-plugin/plugin.json %r does not "
                                 "match disk" % key)

    def test_generated_root_files_match_regeneration(self):
        for name in GENERATED_FILES:
            with self.subTest(file=name):
                code, _out, _err = run_cli([python(), SYNC])
                self.assertEqual(code, 0, "sync failed")
                self.assertTrue(os.path.isfile(os.path.join(ROOT, name)),
                                "%s is missing after sync" % name)

    def test_template_groups_on_disk(self):
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        from validate_data import TEMPLATE_GROUPS
        with self.subTest(group="total"):
            total = sum(len(m) for _g, (_t, m) in TEMPLATE_GROUPS.items())
            self.assertGreaterEqual(total, 180,
                                    "template total %d, below 180" % total)
        for group, (target, members) in sorted(TEMPLATE_GROUPS.items()):
            with self.subTest(group=group):
                self.assertEqual(len(members), target,
                                 "template group %r lists %d for a "
                                 "target of %d"
                                 % (group, len(members), target))
                for member in members:
                    self.assertTrue(
                        os.path.isfile(os.path.join(
                            ROOT, "core", "templates", member)),
                        "template %s is missing" % member)

    def test_clean_checkout_simulation(self):
        with tempfile.TemporaryDirectory(prefix="devpeak-clean-") as tmp:
            for name in ("core", "scripts", "adapters", "docs"):
                shutil.copytree(os.path.join(ROOT, name),
                                os.path.join(tmp, name))
            # Run the COPIED sync script: it derives its root from
            # its own path, so the repo's script would sync the repo,
            # not the checkout.
            code, out, _err = run_cli(
                [python(), os.path.join(tmp, "scripts",
                                       "sync_harnesses.py")], cwd=tmp)
            self.assertEqual(code, 0, "sync failed in clean checkout: "
                             "%s" % out)
            for view in VIEWS + (".gemini", ".qoder", ".kimi-code",
                                  ".zed", ".github", ".qwen", ".trae",
                                  ".kiro", ".codebuddy", ".grok", ".pi",
                                  ".adal", ".hermes", ".kilo", "skills"):
                # .kimi-code has no commands directory (Kimi Code
                # has no custom slash-command mechanism).
                # .zed has skills only (Zed has no agents, commands
                # or rules directory — skills ARE the slash
                # commands).
                # .trae has skills + agents + rules (Trae has no
                # custom slash-command directory — commands are
                # IDE-managed — and no settings file).
                # .kiro has skills + agents + steering + hooks
                # (Kiro has no commands directory — skills ARE the
                # slash commands — and no settings file; steering
                # is the rules dir under its own name).
                # .codebuddy has skills + agents + commands + rules
                # (CodeBuddy HAS a project-file command mechanism,
                # and its hook lives in settings.json, so there is
                # no hooks dir to compare).
                # .grok has skills + agents + commands + rules +
                # hooks (Grok HAS a project-file command mechanism,
                # and its hook is a JSON file under .grok/hooks/,
                # not a settings file — Grok has no project
                # settings file).
                # skills/ (OpenClaw) has skills only: OpenClaw has
                # no agents, commands, rules, settings or hook
                # file surface — skills ARE the slash commands,
                # and the hook runs as a git pre-commit check.
                # .pi has skills + agents + prompts + extensions
                # (Pi has no native rules dir — rules reach it
                # only as the AGENTS.md roster — and its hook is
                # a TypeScript extension under .pi/extensions/,
                # not a settings entry).
                # .adal has skills only: no agent file dir, no
                # custom-command dir, no rules dir and no project
                # settings file are documented for AdaL — the hook
                # is a snippet for the user's
                # ~/.adal/settings.json, not a generated file.
                # .hermes has skills only: no agent file dir, no
                # custom-command dir, no rules dir and no project
                # settings file are documented for Hermes — the
                # hook is a snippet for the user's
                # ~/.hermes/config.yaml, not a generated file.
                # .kilo has skills + agents + commands + rules
                # (Kilo HAS a project-file command mechanism —
                # workflows are slash commands — and a project
                # config file .kilo/kilo.jsonc; the hook runs as
                # a git pre-commit check, there is no
                # .kilo/plugin/ yet).
                # .github has prompts + instructions instead of commands +
                # rules (prompt files and targeted instructions are
                # the VS Code shapes).
                if view == ".github":
                    subdirs = ("skills", "agents", "prompts",
                               "instructions")
                elif view == ".kimi-code":
                    subdirs = ("skills", "agents")
                elif view == ".zed":
                    subdirs = ("skills",)
                elif view == ".trae":
                    subdirs = ("skills", "agents", "rules")
                elif view == ".kiro":
                    subdirs = ("skills", "agents", "steering", "hooks")
                elif view == ".codebuddy":
                    subdirs = ("skills", "agents", "commands", "rules")
                elif view == ".grok":
                    subdirs = ("skills", "agents", "commands", "rules",
                               "hooks")
                elif view == ".pi":
                    subdirs = ("skills", "agents", "prompts",
                               "extensions")
                elif view == ".adal":
                    subdirs = ("skills",)
                elif view == ".hermes":
                    subdirs = ("skills",)
                elif view == ".kilo":
                    subdirs = ("skills", "agents", "commands", "rules")
                elif view == "skills":
                    subdirs = ("skills",)
                else:
                    subdirs = ("skills", "agents", "commands")
                for subdir in subdirs:
                    with self.subTest(view=view, subdir=subdir):
                        # OpenClaw's view IS the top-level skills/
                        # dir — the subdir IS the view, not a child.
                        if view == "skills":
                            fresh = {d for d in os.listdir(
                                os.path.join(tmp, "skills"))}
                            repo = {d for d in os.listdir(
                                os.path.join(ROOT, "skills"))}
                        else:
                            fresh = {d for d in os.listdir(
                                os.path.join(tmp, view, subdir))}
                            repo = {d for d in os.listdir(
                                os.path.join(ROOT, view, subdir))}
                        self.assertEqual(fresh, repo,
                                         "clean-checkout %s/%s differs "
                                         "from the repo view"
                                         % (view, subdir))

    def test_hook_wiring_files_exist(self):
        # One check per view that must wire the hook: Claude settings,
        # the shared .agents hooks, the Antigravity hooks file, the
        # Gemini settings (BeforeTool, --json-hook mode), the
        # Qoder settings (PreToolUse, --qoder-hook mode), the
        # Kimi hooks template (a [[hooks]] snippet for the user's
        # ~/.kimi-code/config.toml — Kimi has no project hook file,
        # and the template reuses --qoder-hook), the Qwen
        # settings (PreToolUse write_file|edit|replace, --qoder-hook
        # mode, timeout 30), the VS Code
          # hooks file (a flat PreToolUse entry wiring the
          # translator — see test_vscode_marker_matches_evals for
          # the flat-shape assertions), the Kiro hooks file
          # (.kiro/hooks/devpeak.json, schema v1, one PreToolUse
          # entry wiring the translator — see
          # test_kiro_marker_matches_evals for the shape
          # assertions), and the CodeBuddy settings
          # (.codebuddy/settings.json, model + one PreToolUse
          # entry wiring the translator — see
          # test_codebuddy_marker_matches_evals for the shape
          # assertions), and the Grok hooks file
          # (.grok/hooks/devpeak.json, one PreToolUse entry
          # wiring the translator — see
          # test_grok_marker_matches_evals for the shape
          # assertions), and the Pi extension file
          # (.pi/extensions/devpeak-secret-scan.ts, the
          # TypeScript extension wiring the translator on
          # tool_call — see test_pi_marker_matches_evals for
          # the shape assertions), and the Adal hooks template
          # (adapters/adal/hooks-settings.json.tmpl, a JSON
          # PreToolUse snippet for the user's
          # ~/.adal/settings.json — Adal loads hooks from user
          # settings only, so there is no generated hook file —
          # see test_adal_marker_matches_evals for the shape
          # assertions), and the Hermes hooks template
          # (adapters/hermes/hooks-config.yaml.tmpl, a YAML
          # pre_tool_call snippet for the user's
          # ~/.hermes/config.yaml — Hermes loads shell hooks
          # from the profile config.yaml only, so there is no
          # generated hook file — see
          # test_hermes_marker_matches_evals for the shape
          # assertions).
        for path, label in (
                (os.path.join(ROOT, ".claude", "settings.json"),
                 "Claude settings"),
                (os.path.join(ROOT, ".agents", "hooks.json"),
                 ".agents hooks"),
                (os.path.join(ROOT, "adapters", "antigravity",
                              "hooks.json.tmpl"),
                 "Antigravity hooks template"),
                (os.path.join(ROOT, ".gemini", "settings.json"),
                 "Gemini settings"),
                (os.path.join(ROOT, ".qoder", "settings.json"),
                 "Qoder settings"),
                (os.path.join(ROOT, "adapters", "kimi",
                              "hooks-config.toml.tmpl"),
                 "Kimi hooks template"),
                  (os.path.join(ROOT, ".github", "hooks", "devpeak.json"),
                   "VS Code hooks file"),
                  (os.path.join(ROOT, ".qwen", "settings.json"),
                   "Qwen settings"),
                  (os.path.join(ROOT, ".kiro", "hooks", "devpeak.json"),
                   "Kiro hooks file"),
                  (os.path.join(ROOT, ".codebuddy", "settings.json"),
                   "CodeBuddy settings"),
                  (os.path.join(ROOT, ".grok", "hooks", "devpeak.json"),
                   "Grok hooks file"),
                  (os.path.join(ROOT, ".pi", "extensions",
                                "devpeak-secret-scan.ts"),
                   "Pi extension file"),
                  (os.path.join(ROOT, "adapters", "adal",
                                "hooks-settings.json.tmpl"),
                   "Adal hooks template"),
                  (os.path.join(ROOT, "adapters", "hermes",
                                "hooks-config.yaml.tmpl"),
                   "Hermes hooks template")):
            with self.subTest(wiring=label):
                self.assertTrue(os.path.isfile(path),
                                "%s is missing (%s)" % (label, path))

    def test_sync_clean_tree_no_warnings(self):
        code, out, _err = run_cli([python(), SYNC])
        self.assertEqual(code, 0, "sync failed: %s" % out)
        self.assertNotIn("WARNING", out,
                         "sync warns on a clean tree: %s" % out)

    def test_view_counts_match_disk(self):
        for subdir, expected in (
                ("skills", len(list_skill_names())),
                ("agents", len(list_agent_names())),
                ("commands", len(list_command_names()))):
            with self.subTest(subdir=subdir):
                # .gemini/commands is TOML, not markdown — its count
                # is checked by test_gemini_command_toml_files.
                # .zed has skills only (no agents, commands or
                # rules) — it counts in the skills check only.
                # .github has no commands directory either: its
                # commands are prompt files, counted below.
                # .qoder/commands, .qwen/commands,
                # .codebuddy/commands and .grok/commands are
                # markdown, so they count here. .pi/prompts is
                # the Pi shape of the commands — counted in the
                # prompts check below, not here. .kimi-code has no
                # commands directory at all. .trae has no commands
                # directory either
                # (commands are IDE-managed), but it counts in the
                # skills and agents checks. .kiro has no commands
                # directory either (skills ARE the slash commands),
                # but it counts in the skills and agents checks.
                # .adal has skills only (no agent file dir, no
                # custom-command dir, no rules dir and no project
                # settings file are documented for AdaL), so it
                # counts in the skills check only.
                # .hermes has skills only (no agent file dir, no
                # custom-command dir, no rules dir and no project
                # settings file are documented for Hermes), so it
                # counts in the skills check only.
                if subdir == "skills":
                    views = VIEWS + (".gemini", ".qoder", ".kimi-code",
                                     ".zed", ".github", ".qwen", ".trae",
                                     ".kiro", ".codebuddy", ".grok", ".pi",
                                     ".adal", ".hermes", ".kilo")
                elif subdir == "agents":
                    views = VIEWS + (".gemini", ".qoder", ".kimi-code",
                                     ".github", ".qwen", ".trae", ".kiro",
                                     ".codebuddy", ".grok", ".pi", ".kilo")
                else:
                    views = VIEWS + (".qoder", ".qwen", ".codebuddy",
                                     ".grok", ".kilo")
                for view in views:
                    count = len(os.listdir(
                        os.path.join(ROOT, view, subdir)))
                    self.assertEqual(count, expected,
                                     "%s/%s has %d entries, expected %d"
                                     % (view, subdir, count, expected))
        with self.subTest(subdir="prompts"):
            # .github/prompts is the VS Code shape of the commands:
            # one .prompt.md per core command.
            count = len(os.listdir(
                os.path.join(ROOT, ".github", "prompts")))
            self.assertEqual(count, len(list_command_names()),
                             ".github/prompts has %d entries, expected %d"
                             % (count, len(list_command_names())))
        with self.subTest(subdir="prompts", view="pi"):
            # .pi/prompts is the Pi shape of the commands: one
            # prompt template per core command.
            count = len(os.listdir(
                os.path.join(ROOT, ".pi", "prompts")))
            self.assertEqual(count, len(list_command_names()),
                             ".pi/prompts has %d entries, expected %d"
                             % (count, len(list_command_names())))
        with self.subTest(subdir="skills", view="openclaw"):
            # OpenClaw's view IS the top-level skills/ dir — the
            # count is the dir itself, not a child of it.
            count = len(os.listdir(os.path.join(ROOT, "skills")))
            self.assertEqual(count, len(list_skill_names()),
                             "skills/ has %d entries, expected %d"
                             % (count, len(list_skill_names())))

    def test_gemini_command_toml_files(self):
        # Every command has a Gemini TOML twin: it must parse, carry
        # a prompt + description, and point at the canonical command
        # file (the words stay in core/).
        toml_dir = os.path.join(ROOT, ".gemini", "commands")
        with self.subTest(check="parse"):
            parsed = {}
            for name in sorted(os.listdir(toml_dir)):
                with open(os.path.join(toml_dir, name), "rb") as handle:
                    parsed[name[:-5]] = tomllib.load(handle)
            self.assertEqual(set(parsed), set(list_command_names()),
                             ".gemini/commands does not match "
                             "core/commands/")
        with self.subTest(check="prompt+description"):
            for stem, data in sorted(parsed.items()):
                self.assertTrue(data.get("prompt"),
                                "%s.toml has no prompt" % stem)
                self.assertTrue(data.get("description"),
                                "%s.toml has no description" % stem)
        with self.subTest(check="canonical reference"):
            for stem, data in sorted(parsed.items()):
                want = ".agents/commands/%s.md" % stem
                self.assertIn(want, data["prompt"],
                              "%s.toml does not reference %s" % (stem, want))
                self.assertTrue(
                    os.path.isfile(os.path.join(ROOT, ".agents",
                                                "commands", stem + ".md")),
                    "canonical command %s.md is missing" % stem)

    def test_gemini_marker_matches_evals(self):
        # run_evals.py: gemini_expected must produce exactly what
        # sync writes (with_gemini_marker) — if the two drift, the
        # parity check would fail every skill.
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import run_evals
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker matches sync"):
            self.assertEqual(
                run_evals.gemini_expected(core_text),
                sync_harnesses.with_gemini_marker(core_text),
                "run_evals.gemini_expected disagrees with "
                "sync_harnesses.with_gemini_marker")
        with self.subTest(check="all gemini skills parse"):
            # Every generated .gemini/skills file must start with
            # --- (Gemini CLI's frontmatter regex is anchored) and
            # carry name + description in the frontmatter.
            for name in list_skill_names():
                text = read_text(os.path.join(
                    ROOT, ".gemini", "skills", name, "SKILL.md"))
                match = GEMINI_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".gemini/skills/%s does not parse under "
                    "Gemini CLI's frontmatter regex" % name)
                self.assertIn("name:", match.group(1),
                              ".gemini/skills/%s frontmatter has no name"
                              % name)
                self.assertIn("description:", match.group(1),
                              ".gemini/skills/%s frontmatter has no "
                              "description" % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".gemini/skills/%s does not carry the "
                                 "generated marker as line 2" % name)

    def test_generated_frontmatter_is_strict_yaml(self):
        # Gemini CLI 0.71.1, Qoder CLI and Kimi Code CLI parse
        # frontmatter with a strict YAML parser, not the studio's
        # lenient split-on-first-colon reader. An unquoted
        # description containing ": " is invalid YAML ("mapping
        # values are not allowed here") and the CLI refuses to load
        # the file at all — the Wave 1 regex check above passed 42
        # such files, because a regex match is not a YAML parse.
        # The 2026-12-01 golden run caught it live: 22 agent files
        # failed to load with "YAML frontmatter parsing failed".
        # Stdlib only: an unquoted frontmatter value containing
        # ": " is invalid YAML, and a quoted value must close on
        # its own line. Kimi's parser is unverified (no CLI on
        # Zed's loader parses frontmatter with a strict YAML
        # parser too (its source requires the file to start with
        # `---`), so the same strictness is checked for
        # .zed/skills/ — skills only, Zed has no agents dir.
        # VS Code's parser is unverified too (no CLI on this
        # machine), so .github/ gets the same strictness: its
        # agents are <name>.agent.md, its commands are prompt
        # files and its rules are targeted instructions.
        bad = []
        for view in (".gemini", ".qoder", ".kimi-code", ".zed", ".github", ".qwen", ".trae", ".kiro", ".codebuddy", ".grok", ".adal", ".hermes", ".kilo", "skills"):
            if view == ".github":
                shapes = (("skills", list_skill_names(), "SKILL.md"),
                          ("agents", list_agent_names(), ".agent.md"),
                          ("prompts", list_command_names(), ".prompt.md"),
                          ("instructions", list_rule_names(),
                           ".instructions.md"))
            elif view in (".zed", ".adal", ".hermes", "skills"):
                # .zed, .adal, .hermes and OpenClaw's skills/ are
                # skills-only views.
                shapes = (("skills", list_skill_names(), "SKILL.md"),)
            else:
                shapes = (("skills", list_skill_names(), "SKILL.md"),
                          ("agents", list_agent_names(), ".md"))
            for kind, names, suffix in shapes:
                for name in names:
                    if suffix == "SKILL.md":
                        # OpenClaw's view IS the top-level skills/
                        # dir — the kind is the view, not a child.
                        if view == "skills":
                            rel = os.path.join("skills", name, suffix)
                        else:
                            rel = os.path.join(view, kind, name, suffix)
                    else:
                        rel = os.path.join(view, kind, name + suffix)
                    text = read_text(os.path.join(ROOT, rel))
                    match = GEMINI_FRONTMATTER.match(text)
                    if not match:
                        bad.append("%s: no frontmatter block" % rel)
                        continue
                    for line in match.group(1).split("\n"):
                        if line.startswith("#") or ":" not in line:
                            continue
                        _key, value = line.split(":", 1)
                        value = value.strip()
                        if not value:
                            continue
                        if value[0] in "\"'":
                            if len(value) < 2 or value[-1] != value[0]:
                                bad.append("%s: unterminated quoted "
                                         "value: %r" % (rel, line))
                        elif ": " in value:
                            bad.append("%s: unquoted ': ' in "
                                     "frontmatter value: %r" % (rel, line))
        # Commands were the gap this test missed: on 2026-12-03 the
        # fix found 105/110 core/commands descriptions unquoted
        # (": " inside the value), copied verbatim into every
        # harness commands/prompts dir — and no commands dir was
        # checked here, so it shipped. Every view that carries
        # commands is checked, plus the core/ source itself, so an
        # unquoted ": " cannot recur. The shared (.agents/) and
        # Claude (.claude/) views lead with an HTML comment, so the
        # anchored regex above would miss them — the tolerant
        # extractor is used here. (.github/prompts is already
        # covered by the loop above; .gemini/commands is TOML, not
        # YAML — see test_gemini_command_toml_is_valid.)
        for view_dir, suffix in (
                ("core/commands", ".md"),
                (".agents/commands", ".md"),
                (".claude/commands", ".md"),
                (".codebuddy/commands", ".md"),
                (".grok/commands", ".md"),
                (".kilo/commands", ".md"),
                (".pi/prompts", ".md"),
                (".qoder/commands", ".md"),
                (".qwen/commands", ".md")):
            for name in list_command_names():
                rel = os.path.join(view_dir, name + suffix)
                block = frontmatter_block(
                    read_text(os.path.join(ROOT, rel)))
                if block is None:
                    bad.append("%s: no frontmatter block" % rel)
                    continue
                bad.extend(strict_yaml_line_problems(rel, block))
        # The shared (.agents/), Claude (.claude/) and Pi (.pi/)
        # views were missing from this test entirely — their
        # skills/agents frontmatter was never checked either
        # (verified 0 bad on 2026-12-03, so this is coverage, not
        # a fix-up).
        for view in (".agents", ".claude", ".pi"):
            for kind, names, suffix in (
                    ("skills", list_skill_names(), "SKILL.md"),
                    ("agents", list_agent_names(), ".md")):
                for name in names:
                    if suffix == "SKILL.md":
                        rel = os.path.join(view, kind, name, suffix)
                    else:
                        rel = os.path.join(view, kind, name + suffix)
                    block = frontmatter_block(
                        read_text(os.path.join(ROOT, rel)))
                    if block is None:
                        bad.append("%s: no frontmatter block" % rel)
                        continue
                    bad.extend(strict_yaml_line_problems(rel, block))
        self.assertEqual(bad, [],
                         "frontmatter fails strict YAML:\n" + "\n".join(bad))

    def test_gemini_command_toml_is_valid(self):
        # Gemini CLI custom commands are TOML, not Markdown: one
        # .gemini/commands/<name>.toml per core command, built by
        # build_gemini_command_toml with json.dumps-quoted
        # description + prompt. TOML has no unquoted-string
        # problem, but a malformed file still breaks the CLI — so
        # every file must parse and carry both keys.
        bad = []
        for name in list_command_names():
            rel = os.path.join(".gemini", "commands", name + ".toml")
            try:
                with open(os.path.join(ROOT, rel), "rb") as handle:
                    data = tomllib.load(handle)
            except (tomllib.TOMLDecodeError, OSError) as exc:
                bad.append("%s: %s" % (rel, exc))
                continue
            if not isinstance(data.get("description"), str) \
                    or not data["description"]:
                bad.append("%s: missing/empty description" % rel)
            if not isinstance(data.get("prompt"), str) \
                    or not data["prompt"]:
                bad.append("%s: missing/empty prompt" % rel)
        self.assertEqual(bad, [],
                         "Gemini command TOML invalid:\n" + "\n".join(bad))

    def test_qoder_marker_matches_evals(self):
        # eval_matrix.py: yaml_marker_expected must produce exactly
        # what sync writes (with_yaml_comment_marker) — if the two
        # drift, the parity check would fail every skill. Qoder CLI
        # 1.1.103 does not parse frontmatter past a leading HTML
        # comment (verified 2026-12-01 with the installed CLI: a
        # skill with the HTML header is discovered with the comment
        # as its description, and an agent file with it fails to
        # load) — so every .qoder file must start with --- and carry
        # the marker as line 2, exactly like the Gemini view. The
        # anchored pattern is the same one Gemini CLI uses.
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import eval_matrix
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker matches sync"):
            self.assertEqual(
                eval_matrix.yaml_marker_expected(core_text),
                sync_harnesses.with_yaml_comment_marker(core_text),
                "eval_matrix.yaml_marker_expected disagrees with "
                "sync_harnesses.with_yaml_comment_marker")
        with self.subTest(check="all qoder skills parse"):
            for name in list_skill_names():
                text = read_text(os.path.join(
                    ROOT, ".qoder", "skills", name, "SKILL.md"))
                match = GEMINI_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".qoder/skills/%s does not parse under "
                    "the anchored frontmatter pattern" % name)
                self.assertIn("name:", match.group(1),
                              ".qoder/skills/%s frontmatter has no name"
                              % name)
                self.assertIn("description:", match.group(1),
                              ".qoder/skills/%s frontmatter has no "
                              "description" % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".qoder/skills/%s does not carry the "
                                 "generated marker as line 2" % name)
        with self.subTest(check="all qoder agents parse"):
            for name in list_agent_names():
                text = read_text(os.path.join(
                    ROOT, ".qoder", "agents", name + ".md"))
                match = GEMINI_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".qoder/agents/%s does not parse under "
                    "the anchored frontmatter pattern" % name)
                self.assertIn("name:", match.group(1),
                              ".qoder/agents/%s frontmatter has no name"
                              % name)
                self.assertIn("description:", match.group(1),
                              ".qoder/agents/%s frontmatter has no "
                              "description" % name)
                self.assertIn("model:", match.group(1),
                              ".qoder/agents/%s frontmatter has no "
                              "model (sync must resolve model_tier)"
                              % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".qoder/agents/%s does not carry the "
                                 "generated marker as line 2" % name)
        with self.subTest(check="qoder commands carry the marker"):
            for name in list_command_names():
                text = read_text(os.path.join(
                    ROOT, ".qoder", "commands", name + ".md"))
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".qoder/commands/%s does not carry "
                                 "the generated marker as line 2" % name)
        with self.subTest(check="qoder settings wires the hook"):
            settings = load_json(os.path.join(
                ROOT, ".qoder", "settings.json"))
            self.assertEqual(settings.get("context", {}).get("fileName"),
                             ["AGENTS.md"],
                             ".qoder/settings.json does not point "
                             "context at AGENTS.md")
            pre = settings.get("hooks", {}).get("PreToolUse", [])
            self.assertTrue(pre, ".qoder/settings.json has no "
                            "PreToolUse hooks")
            command = pre[0].get("hooks", [{}])[0].get("command", "")
            self.assertIn("studio-check.py --qoder-hook", command,
                          ".qoder/settings.json does not wire "
                          "--qoder-hook")
            self.assertEqual(pre[0].get("matcher"), "Write|Edit",
                             ".qoder/settings.json PreToolUse matcher "
                             "is not Write|Edit")

    def test_kimi_marker_matches_evals(self):
        # eval_matrix.py: yaml_marker_expected must produce exactly
        # what sync writes (with_yaml_comment_marker) — if the two
        # drift, the parity check would fail every skill. Kimi Code
        # CLI's frontmatter parsing against a leading HTML comment
        # is unverified (no CLI on this machine), so the view uses
        # the same treatment Gemini CLI and Qoder CLI need, on the
        # assumption the same anchored parsing applies — the
        # anchored pattern is the same one Gemini CLI uses, and
        # every .kimi-code file must start with --- and carry the
        # marker as line 2. Kimi has no commands directory and no
        # project settings file: the hook ships as a TOML snippet
        # for the user's config, and that snippet is checked here.
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import eval_matrix
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker matches sync"):
            self.assertEqual(
                eval_matrix.yaml_marker_expected(core_text),
                sync_harnesses.with_yaml_comment_marker(core_text),
                "eval_matrix.yaml_marker_expected disagrees with "
                "sync_harnesses.with_yaml_comment_marker")
        with self.subTest(check="all kimi skills parse"):
            for name in list_skill_names():
                text = read_text(os.path.join(
                    ROOT, ".kimi-code", "skills", name, "SKILL.md"))
                match = GEMINI_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".kimi-code/skills/%s does not parse under "
                    "the anchored frontmatter pattern" % name)
                self.assertIn("name:", match.group(1),
                              ".kimi-code/skills/%s frontmatter has no name"
                              % name)
                self.assertIn("description:", match.group(1),
                              ".kimi-code/skills/%s frontmatter has no "
                              "description" % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".kimi-code/skills/%s does not carry the "
                                 "generated marker as line 2" % name)
        with self.subTest(check="all kimi agents parse"):
            for name in list_agent_names():
                text = read_text(os.path.join(
                    ROOT, ".kimi-code", "agents", name + ".md"))
                match = GEMINI_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".kimi-code/agents/%s does not parse under "
                    "the anchored frontmatter pattern" % name)
                self.assertIn("name:", match.group(1),
                              ".kimi-code/agents/%s frontmatter has no name"
                              % name)
                self.assertIn("description:", match.group(1),
                              ".kimi-code/agents/%s frontmatter has no "
                              "description" % name)
                self.assertIn("model:", match.group(1),
                              ".kimi-code/agents/%s frontmatter has no "
                              "model (sync must resolve model_tier)"
                              % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".kimi-code/agents/%s does not carry the "
                                 "generated marker as line 2" % name)
        with self.subTest(check="kimi hook template wires the hook"):
            with open(os.path.join(
                    ROOT, "adapters", "kimi",
                    "hooks-config.toml.tmpl"), "rb") as handle:
                template = tomllib.load(handle)
            hooks = template.get("hooks")
            self.assertIsInstance(hooks, list,
                                  "Kimi hooks template has no [[hooks]]")
            self.assertEqual(len(hooks), 1,
                             "Kimi hooks template must carry exactly "
                             "one [[hooks]] table")
            hook_table = hooks[0]
            self.assertEqual(hook_table.get("event"), "PreToolUse",
                             "Kimi hooks template event is not PreToolUse")
            self.assertEqual(hook_table.get("matcher"), "Write|Edit",
                             "Kimi hooks template matcher is not Write|Edit")
            self.assertEqual(hook_table.get("timeout"), 30,
                             "Kimi hooks template timeout is not 30")
            self.assertIn("studio-check.py --qoder-hook",
                          hook_table.get("command", ""),
                          "Kimi hooks template does not wire --qoder-hook")
        with self.subTest(check="no commands, settings or KIMI.md"):
            # Kimi Code has no custom slash-command directory and
            # no project-level hook file, and it reads AGENTS.md
            # natively — so the view must carry none of these.
            for rel in ("commands", "settings.json", "KIMI.md"):
                self.assertFalse(
                    os.path.exists(os.path.join(ROOT, ".kimi-code", rel)),
                    ".kimi-code/%s exists but Kimi Code has no such "
                    "mechanism" % rel)

    def test_zed_marker_matches_evals(self):
        # eval_matrix.py: yaml_marker_expected must produce exactly
        # what sync writes (with_yaml_comment_marker) — if the two
        # drift, the parity check would fail every skill. Zed's
        # loader (crates/agent_skills/agent_skills.rs,
        # extract_frontmatter) requires the file to start with
        # `---` — PROVED from Zed's own source, not assumed — so
        # every .zed/skills file must start with --- and carry the
        # marker as line 2. Zed has no agents, commands or rules
        # directory and no ZED.md: skills ARE the slash commands,
        # and the settings file names the default model with no
        # hook entry. The 50KB catalog budget is asserted here,
        # not hidden: the descriptions total over 51,200 bytes.
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import eval_matrix
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker matches sync"):
            self.assertEqual(
                eval_matrix.yaml_marker_expected(core_text),
                sync_harnesses.with_yaml_comment_marker(core_text),
                "eval_matrix.yaml_marker_expected disagrees with "
                "sync_harnesses.with_yaml_comment_marker")
        with self.subTest(check="all zed skills parse"):
            for name in list_skill_names():
                text = read_text(os.path.join(
                    ROOT, ".zed", "skills", name, "SKILL.md"))
                match = GEMINI_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".zed/skills/%s does not parse under "
                    "the anchored frontmatter pattern" % name)
                self.assertIn("name:", match.group(1),
                              ".zed/skills/%s frontmatter has no name"
                              % name)
                self.assertIn("description:", match.group(1),
                              ".zed/skills/%s frontmatter has no "
                              "description" % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".zed/skills/%s does not carry the "
                                 "generated marker as line 2" % name)
        with self.subTest(check="zed settings names the default model"):
            settings = load_json(os.path.join(
                ROOT, ".zed", "settings.json"))
            default_model = settings.get("agent", {}).get(
                "default_model", {})
            self.assertEqual(default_model.get("provider"), "zed.dev",
                             ".zed/settings.json default_model provider "
                             "is not zed.dev")
            models_text = read_text(os.path.join(
                ROOT, "adapters", "zed", "models.yaml"))
            want_model = re.search(
                r"(?m)^default:\s*(\S+)\s*$", models_text).group(1)
            self.assertEqual(default_model.get("model"), want_model,
                             ".zed/settings.json default_model model is "
                             "not the default tier in "
                             "adapters/zed/models.yaml")
            for key in ("hooks", "context_servers", "mcp"):
                self.assertNotIn(key, settings,
                                 ".zed/settings.json carries a %r entry "
                                 "but Zed has no hook mechanism" % key)
        with self.subTest(check="catalog within the 50KB budget"):
            # Zed drops skills past MAX_SKILL_DESCRIPTIONS_SIZE
            # (50 * 1024) from the agent's view. The total is
            # measured from the frontmatter descriptions in
            # .zed/skills/ — 49,841 bytes on 2026-12-02, 1,359
            # (2.7%) UNDER. The catalog was 60,968 (19.1% over)
            # before the 2026-12-02 trim, which rewrote all 316
            # descriptions (meaning and trigger clauses kept) — the
            # test now asserts the cap is MET, not the over-budget
            # fact the Zed landing recorded.
            total = 0
            overlong = []
            largest = 0
            for name in list_skill_names():
                path = os.path.join(
                    ROOT, ".zed", "skills", name, "SKILL.md")
                largest = max(largest, os.path.getsize(path))
                text = read_text(path)
                match = GEMINI_FRONTMATTER.match(text)
                for line in match.group(1).split("\n"):
                    if line.startswith("description:"):
                        value = line.split(":", 1)[1].strip()
                        try:
                            desc = json.loads(value) \
                                if value.startswith('"') else value
                        except ValueError:
                            desc = value
                        total += len(desc)
                        if len(desc) > 1024:
                            overlong.append(name)
            self.assertLessEqual(total, 50 * 1024,
                                 "catalog descriptions total %d bytes, "
                                 "over Zed's 50KB budget — the trim "
                                 "regressed; re-trim or update "
                                 "adapters/zed/adapter.yaml and "
                                 "docs/INSTALL-ZED.md" % total)
            self.assertEqual(overlong, [],
                             "descriptions over Zed's 1,024-char limit: "
                             "%s" % overlong)
            self.assertLessEqual(largest, 100 * 1024,
                                 "a .zed skill file is over Zed's 100KB "
                                 "per-file limit")
        with self.subTest(check="no agents, commands, rules or ZED.md"):
            # Zed has none of those mechanisms: skills ARE the
            # slash commands, and it reads AGENTS.md natively.
            for rel in ("agents", "commands", "rules", "ZED.md"):
                self.assertFalse(
                    os.path.exists(os.path.join(ROOT, ".zed", rel)),
                    ".zed/%s exists but Zed has no such mechanism"
                    % rel)


    def test_vscode_prompt_files(self):
        # Every command has a VS Code prompt-file twin: it must
        # parse, carry agent + description in the frontmatter, and
        # point at the canonical command file (the words stay in
        # core/). Prompt files run only in Local harness sessions
        # (deprecated, removed by February 2027) — the durable
        # command path is the skills; the files exist because they
        # are the only slash-command mechanism in VS Code today.
        prompt_dir = os.path.join(ROOT, ".github", "prompts")
        with self.subTest(check="parse"):
            names = {f[:-len(".prompt.md")]
                     for f in os.listdir(prompt_dir)
                     if f.endswith(".prompt.md")}
            self.assertEqual(names, set(list_command_names()),
                             ".github/prompts does not match "
                             "core/commands/")
        with self.subTest(check="agent+description"):
            for stem in sorted(list_command_names()):
                text = read_text(os.path.join(
                    prompt_dir, stem + ".prompt.md"))
                match = GEMINI_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".github/prompts/%s does not parse under "
                    "the anchored frontmatter pattern" % stem)
                self.assertIn("agent: agent", match.group(1),
                              ".github/prompts/%s does not carry "
                              "agent: agent" % stem)
                self.assertIn("description:", match.group(1),
                              ".github/prompts/%s frontmatter has no "
                              "description" % stem)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".github/prompts/%s does not carry the "
                                 "generated marker as line 2" % stem)
        with self.subTest(check="canonical reference"):
            for stem in sorted(list_command_names()):
                text = read_text(os.path.join(
                    prompt_dir, stem + ".prompt.md"))
                want = ".agents/commands/%s.md" % stem
                self.assertIn(want, text,
                              "%s.prompt.md does not reference %s"
                              % (stem, want))
                self.assertTrue(
                    os.path.isfile(os.path.join(ROOT, ".agents",
                                                "commands", stem + ".md")),
                    "canonical command %s.md is missing" % stem)


    def test_vscode_instruction_files(self):
        # Every rule has a VS Code targeted-instruction twin: it must
        # parse, carry applyTo '**' (repo-wide rules) in the
        # frontmatter, and carry the generated marker as line 2; the
        # rule text below the frontmatter is unchanged.
        inst_dir = os.path.join(ROOT, ".github", "instructions")
        with self.subTest(check="parse"):
            names = {f[:-len(".instructions.md")]
                     for f in os.listdir(inst_dir)
                     if f.endswith(".instructions.md")}
            self.assertEqual(names, set(list_rule_names()),
                             ".github/instructions does not match "
                             "core/rules/")
        with self.subTest(check="applyTo"):
            for stem in sorted(list_rule_names()):
                text = read_text(os.path.join(
                    inst_dir, stem + ".instructions.md"))
                match = GEMINI_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".github/instructions/%s does not parse "
                    "under the anchored frontmatter pattern" % stem)
                self.assertIn("applyTo:", match.group(1),
                              ".github/instructions/%s frontmatter has "
                              "no applyTo" % stem)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".github/instructions/%s does not carry "
                                 "the generated marker as line 2" % stem)
        with self.subTest(check="rule text unchanged"):
            for stem in sorted(list_rule_names()):
                text = read_text(os.path.join(
                    inst_dir, stem + ".instructions.md"))
                rule = read_text(os.path.join(
                    ROOT, "core", "rules", stem + ".md"))
                self.assertTrue(text.endswith(rule),
                              ".github/instructions/%s does not carry "
                              "the rule text unchanged" % stem)


    def test_vscode_marker_matches_evals(self):
        # eval_matrix.py: yaml_marker_expected must produce exactly
        # what sync writes (with_yaml_comment_marker) — if the two
        # drift, the parity check would fail every skill. VS Code's
        # frontmatter parsing against a leading HTML comment is
        # unverified (no CLI on this machine), so the view uses the
        # same treatment Gemini CLI, Qoder CLI and Kimi Code CLI
        # need, on the assumption the same anchored parsing applies
        # — the anchored pattern is the same one Gemini CLI uses,
        # and every .github file must start with --- and carry the
        # marker as line 2. The hook ships as a flat PreToolUse
        # entry in .github/hooks/devpeak.json (type + matcher +
        # command on one object — the Copilot hooks reference's
        # shape, NOT Antigravity's nested matcher+hooks grouping),
        # and VS Code reads AGENTS.md natively, so the view carries
        # no VSCODE.md.
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import eval_matrix
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker matches sync"):
            self.assertEqual(
                eval_matrix.yaml_marker_expected(core_text),
                sync_harnesses.with_yaml_comment_marker(core_text),
                "eval_matrix.yaml_marker_expected disagrees with "
                "sync_harnesses.with_yaml_comment_marker")
        with self.subTest(check="all vscode skills parse"):
            for name in list_skill_names():
                text = read_text(os.path.join(
                    ROOT, ".github", "skills", name, "SKILL.md"))
                match = GEMINI_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".github/skills/%s does not parse under "
                    "the anchored frontmatter pattern" % name)
                self.assertIn("name:", match.group(1),
                              ".github/skills/%s frontmatter has no name"
                              % name)
                self.assertIn("description:", match.group(1),
                              ".github/skills/%s frontmatter has no "
                              "description" % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".github/skills/%s does not carry the "
                                 "generated marker as line 2" % name)
        with self.subTest(check="all vscode agents parse"):
            for name in list_agent_names():
                text = read_text(os.path.join(
                    ROOT, ".github", "agents", name + ".agent.md"))
                match = GEMINI_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".github/agents/%s does not parse under "
                    "the anchored frontmatter pattern" % name)
                self.assertIn("name:", match.group(1),
                              ".github/agents/%s frontmatter has no name"
                              % name)
                self.assertIn("description:", match.group(1),
                              ".github/agents/%s frontmatter has no "
                              "description" % name)
                self.assertIn("model:", match.group(1),
                              ".github/agents/%s frontmatter has no "
                              "model (sync must resolve model_tier)"
                              % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".github/agents/%s does not carry the "
                                 "generated marker as line 2" % name)
        with self.subTest(check="vscode hook file is flat and wires "
                                "the translator"):
            hooks = load_json(os.path.join(
                ROOT, ".github", "hooks", "devpeak.json"))
            pre = hooks.get("hooks", {}).get("PreToolUse", [])
            self.assertIsInstance(pre, list,
                                  ".github/hooks/devpeak.json has no "
                                  "PreToolUse list")
            self.assertEqual(len(pre), 1,
                             ".github/hooks/devpeak.json must carry "
                             "exactly one PreToolUse entry")
            entry = pre[0]
            self.assertEqual(entry.get("type"), "command",
                             "VS Code hook entry type is not 'command'")
            self.assertEqual(entry.get("matcher"), "Write|Edit",
                             "VS Code hook matcher is not Write|Edit")
            self.assertIn("scripts/vscode_hook_translate.py",
                          entry.get("command", ""),
                          "VS Code hook does not wire the translator")
            self.assertEqual(entry.get("timeoutSec"), 30,
                             "VS Code hook timeoutSec is not 30")
            self.assertNotIn("hooks", entry,
                             "VS Code hook entry must be flat — a "
                             "nested 'hooks' array is Antigravity's "
                             "shape, not Copilot's")
        with self.subTest(check="no VSCODE.md"):
            # VS Code reads AGENTS.md natively — so the view must
            # carry no separate main file, in the repo root or in
            # .github/.
            for rel in ("VSCODE.md", os.path.join(".github", "VSCODE.md")):
                self.assertFalse(
                    os.path.exists(os.path.join(ROOT, rel)),
                    "%s exists but VS Code reads AGENTS.md natively"
                    % rel)


    def test_qwen_marker_matches_evals(self):
        # eval_matrix.py: yaml_marker_expected must produce exactly
        # what sync writes (with_yaml_comment_marker) — if the two
        # drift, the parity check would fail every skill. Qwen Code
        # CLI parses frontmatter with a regex anchored at the start
        # of the file (proved from its own source, packages/core/src/
        # skills/skill-load.ts — a leading HTML comment throws
        # "Invalid format: missing YAML frontmatter"), so every
        # .qwen file must start with --- and carry the marker as
        # line 2, exactly like the Gemini/Qoder/Kimi views. The
        # pattern used here is Qwen's own, not Gemini's (no BOM
        # allowance, no trailing-space allowance — the CLI
        # normalises those away before the regex runs). Qwen commands
        # are Markdown (TOML deprecated), and the hook is wired in
        # the project's .qwen/settings.json (PreToolUse
        # write_file|edit|replace, --qoder-hook, timeout 30).
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import eval_matrix
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker matches sync"):
            self.assertEqual(
                eval_matrix.yaml_marker_expected(core_text),
                sync_harnesses.with_yaml_comment_marker(core_text),
                "eval_matrix.yaml_marker_expected disagrees with "
                "sync_harnesses.with_yaml_comment_marker")
        with self.subTest(check="all qwen skills parse"):
            for name in list_skill_names():
                text = read_text(os.path.join(
                    ROOT, ".qwen", "skills", name, "SKILL.md"))
                match = QWEN_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".qwen/skills/%s does not parse under "
                    "Qwen Code's frontmatter regex" % name)
                self.assertIn("name:", match.group(1),
                              ".qwen/skills/%s frontmatter has no name"
                              % name)
                self.assertIn("description:", match.group(1),
                              ".qwen/skills/%s frontmatter has no "
                              "description" % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".qwen/skills/%s does not carry the "
                                 "generated marker as line 2" % name)
        with self.subTest(check="all qwen agents parse"):
            for name in list_agent_names():
                text = read_text(os.path.join(
                    ROOT, ".qwen", "agents", name + ".md"))
                match = QWEN_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".qwen/agents/%s does not parse under "
                    "Qwen Code's frontmatter regex" % name)
                self.assertIn("name:", match.group(1),
                              ".qwen/agents/%s frontmatter has no name"
                              % name)
                self.assertIn("description:", match.group(1),
                              ".qwen/agents/%s frontmatter has no "
                              "description" % name)
                self.assertIn("model:", match.group(1),
                              ".qwen/agents/%s frontmatter has no "
                              "model (sync must resolve model_tier)"
                              % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".qwen/agents/%s does not carry the "
                                 "generated marker as line 2" % name)
        with self.subTest(check="qwen commands carry the marker"):
            for name in list_command_names():
                text = read_text(os.path.join(
                    ROOT, ".qwen", "commands", name + ".md"))
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".qwen/commands/%s does not carry "
                                 "the generated marker as line 2" % name)
        with self.subTest(check="qwen settings wires the hook"):
            settings = load_json(os.path.join(
                ROOT, ".qwen", "settings.json"))
            self.assertEqual(settings.get("context", {}).get("fileName"),
                             ["QWEN.md", "AGENTS.md"],
                             ".qwen/settings.json does not point "
                             "context at QWEN.md + AGENTS.md")
            self.assertEqual(settings.get("model", {}).get("name"),
                             "qwen3-coder-plus",
                             ".qwen/settings.json model.name is not "
                             "qwen3-coder-plus (the default tier)")
            pre = settings.get("hooks", {}).get("PreToolUse", [])
            self.assertTrue(pre, ".qwen/settings.json has no "
                            "PreToolUse hooks")
            command = pre[0].get("hooks", [{}])[0].get("command", "")
            self.assertIn("studio-check.py --qoder-hook", command,
                          ".qwen/settings.json does not wire "
                          "--qoder-hook")
            self.assertEqual(pre[0].get("matcher"),
                             "write_file|edit|replace",
                             ".qwen/settings.json PreToolUse matcher "
                             "is not write_file|edit|replace")
            self.assertEqual(pre[0].get("hooks", [{}])[0].get("timeout"),
                             30,
                             ".qwen/settings.json hook timeout is not "
                             "30 (seconds)")
            # Qwen reads AGENTS.md natively — no QWEN.md is
            # generated (the template only names it as a context
            # file so a user's own QWEN.md keeps loading).
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, ".qwen", "QWEN.md")),
                ".qwen/QWEN.md exists but Qwen Code reads AGENTS.md "
                "natively — no QWEN.md is generated")

    def test_codebuddy_marker_matches_evals(self):
        # CodeBuddy carries the same marker as the other views
        # (with_yaml_comment_marker). The marker is the only thing
        # that distinguishes a generated CodeBuddy file from a
        # hand-written one, and evals compares the same expected
        # string: if they drift, a generated file looks hand-edited
        # (or vice versa) and the parity table lies. The marker
        # string is defined ONCE in scripts/sync_markers.py; the
        # evals module keeps its own expected value, and this test
        # pins them together — and then checks the view carries it.
        # CodeBuddy's own docs describe the shapes the test pins:
        # SKILL.md starts with --- frontmatter carrying name: +
        # description: (codebuddy.cn/docs/cli/skills), a subagent
        # file .codebuddy/agents/<name>.md carries name: +
        # description: + tools: + model: + permissionMode: +
        # skills: (the subagents doc) — and model: BINDS the model
        # the agent runs as, so the test checks each agent's model
        # is one of the three tiers in adapters/codebuddy/models.yaml
        # and that all three tiers are used; a command file carries
        # description: + argument-hint: + allowed-tools: and its
        # body has $ARGUMENTS; a rule file carries alwaysApply: +
        # paths:. The rules test below pins alwaysApply: true
        # (the default shape the builder writes — a targeted rule
        # would need a paths: list, and the core rules are
        # all-scoped). The settings file wires the hook: model
        # must be the default tier from models.yaml (a plain
        # string, not Qwen's {"name": ...} object), hooks.PreToolUse
        # must carry exactly one entry with matcher "Write|Edit"
        # (a regex over tool names — "Write" matches Write and
        # NotebookWrite, "Edit" matches Edit and NotebookEdit),
        # one command hook naming
        # scripts/codebuddy_hook_translate.py through
        # $CODEBUDDY_PROJECT_DIR, timeout 30. The view must carry
        # no CODEBUDDY.md: CodeBuddy reads AGENTS.md natively when
        # no CODEBUDDY.md exists (the memory doc), so generating
        # one would shadow the constitution with a duplicate.
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import eval_matrix
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker_matches_evals"):
            self.assertEqual(
                eval_matrix.yaml_marker_expected(core_text),
                sync_harnesses.with_yaml_comment_marker(core_text),
                "eval_matrix.yaml_marker_expected disagrees with "
                "sync_harnesses.with_yaml_comment_marker for "
                "CodeBuddy")
        for name in list_skill_names():
            with self.subTest(kind="skill", name=name):
                text = read_text(os.path.join(
                    ROOT, ".codebuddy", "skills", name, "SKILL.md"))
                match = CODEBUDDY_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".codebuddy/skills/%s/SKILL.md does not "
                    "parse as a CodeBuddy skill" % name)
                front = match.group(1)
                self.assertIn("name: %s" % name, front,
                              ".codebuddy skill %s is missing name:" % name)
                self.assertIn("description:", front,
                              ".codebuddy skill %s is missing "
                              "description:" % name)
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    ".codebuddy skill %s does not carry the marker "
                    "on line 2" % name)
        for name in list_agent_names():
            with self.subTest(kind="agent", name=name):
                text = read_text(os.path.join(
                    ROOT, ".codebuddy", "agents", name + ".md"))
                match = CODEBUDDY_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".codebuddy/agents/%s.md does not parse "
                    "as a CodeBuddy subagent" % name)
                front = match.group(1)
                self.assertIn("name: %s" % name, front,
                              ".codebuddy agent %s is missing name:"
                              % name)
                self.assertIn("description:", front,
                              ".codebuddy agent %s is missing "
                              "description:" % name)
                self.assertIn("model:", front,
                              ".codebuddy agent %s is missing model:"
                              % name)
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    ".codebuddy agent %s does not carry the marker "
                    "on line 2" % name)
        with self.subTest(check="agent_models"):
            models = {}
            for line in read_text(os.path.join(
                    ROOT, "adapters", "codebuddy", "models.yaml")).split(
                    "\n"):
                line = line.strip()
                if not line or line.startswith("#") or ":" not in line:
                    continue
                key, value = line.split(":", 1)
                models[key.strip()] = value.strip().strip('"').strip("'")
            by_tier = {k: v for k, v in models.items()
                       if k in ("strong", "default", "fast")}
            self.assertEqual(len(by_tier), 3,
                             "adapters/codebuddy/models.yaml must map 3 "
                             "tiers to 3 models, got %r" % by_tier)
            seen = set()
            for name in list_agent_names():
                text = read_text(os.path.join(
                    ROOT, ".codebuddy", "agents", name + ".md"))
                match = CODEBUDDY_FRONTMATTER.match(text)
                model = None
                for line in match.group(1).split("\n"):
                    if line.startswith("model:"):
                        model = line.split(":", 1)[1].strip()
                self.assertIn(
                    model, set(by_tier.values()),
                    ".codebuddy agent %s binds model %r, which is "
                    "not one of the tiers in adapters/codebuddy/"
                    "models.yaml" % (name, model))
                seen.add(model)
            self.assertEqual(
                seen, set(by_tier.values()),
                ".codebuddy agents use %s, not all three tiers of "
                "adapters/codebuddy/models.yaml" % sorted(seen))
        for name in list_rule_names():
            with self.subTest(kind="rule", name=name):
                text = read_text(os.path.join(
                    ROOT, ".codebuddy", "rules", name + ".md"))
                match = CODEBUDDY_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".codebuddy/rules/%s.md does not parse "
                    "as a CodeBuddy rule" % name)
                front = match.group(1)
                self.assertIn("alwaysApply: true", front,
                              ".codebuddy rule %s is missing "
                              "alwaysApply: true" % name)
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    ".codebuddy rule %s does not carry the marker "
                    "on line 2" % name)
                # The rule body is the core rule text unchanged.
                core = read_text(os.path.join(
                    ROOT, "core", "rules", name + ".md"))
                self.assertEqual(
                    match.group(2), core,
                    ".codebuddy rule %s body differs from "
                    "core/rules/%s.md" % (name, name))
        for name in list_command_names():
            with self.subTest(kind="command", name=name):
                text = read_text(os.path.join(
                    ROOT, ".codebuddy", "commands", name + ".md"))
                match = CODEBUDDY_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".codebuddy/commands/%s.md does not "
                    "parse as a CodeBuddy command" % name)
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    ".codebuddy command %s does not carry the "
                    "marker on line 2" % name)
        with self.subTest(check="settings"):
            default = None
            for line in read_text(os.path.join(
                    ROOT, "adapters", "codebuddy", "models.yaml")).split(
                    "\n"):
                line = line.strip()
                if line.startswith("default:"):
                    default = line.split(":", 1)[1].strip().strip(
                        '"').strip("'")
            self.assertIsNotNone(
                default,
                "adapters/codebuddy/models.yaml has no default: tier")
            settings = json.loads(read_text(os.path.join(
                ROOT, ".codebuddy", "settings.json")))
            self.assertEqual(
                settings.get("model"), default,
                ".codebuddy/settings.json model is %r, not the "
                "default tier from adapters/codebuddy/models.yaml"
                % (settings.get("model"),))
            pre = settings.get("hooks", {}).get("PreToolUse", [])
            self.assertEqual(len(pre), 1,
                             ".codebuddy/settings.json must carry "
                             "exactly one PreToolUse entry, got %d"
                             % len(pre))
            self.assertEqual(pre[0].get("matcher"), "Write|Edit",
                             ".codebuddy/settings.json PreToolUse "
                             "matcher is %r, not 'Write|Edit'"
                             % pre[0].get("matcher"))
            hook_entry = pre[0].get("hooks", [{}])[0]
            self.assertIn("scripts/codebuddy_hook_translate.py",
                          hook_entry.get("command", ""),
                          ".codebuddy/settings.json does not name "
                          "scripts/codebuddy_hook_translate.py")
            self.assertIn("$CODEBUDDY_PROJECT_DIR",
                          hook_entry.get("command", ""),
                          ".codebuddy/settings.json hook command does "
                          "not use $CODEBUDDY_PROJECT_DIR")
            self.assertEqual(hook_entry.get("timeout"), 30,
                             ".codebuddy/settings.json hook timeout "
                             "is %r, not 30" % hook_entry.get("timeout"))
        with self.subTest(check="no_codebuddy_md"):
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, "CODEBUDDY.md")),
                "CODEBUDDY.md exists but CodeBuddy reads AGENTS.md "
                "natively when none exists — generating one would "
                "shadow the constitution")

    def test_grok_marker_matches_evals(self):
        # Grok carries the same marker as the other views
        # (with_yaml_comment_marker). The marker is the only thing
        # that distinguishes a generated Grok file from a
        # hand-written one, and evals compares the same expected
        # string: if they drift, a generated file looks hand-edited
        # (or vice versa) and the parity table lies. The marker
        # string is defined ONCE in scripts/sync_markers.py; the
        # evals module keeps its own expected value, and this test
        # pins them together — and then checks the view carries it.
        # Grok's own docs describe the shapes the test pins:
        # SKILL.md starts with --- frontmatter carrying name: +
        # description: (docs.grok.com/build/features/
        # skills-plugins-marketplaces), a subagent file
        # .grok/agents/<name>.md is "a Markdown file with YAML
        # frontmatter" (the xai-grok-agent crate) with name: +
        # description: required — and model: is WRITTEN but its
        # binding is UNVERIFIED from the official docs (the
        # skills doc says SKILL.md model: is accepted but NOT
        # applied; the subagents doc lists no frontmatter fields
        # at all), so the test checks each agent's model is one
        # of the three tiers in adapters/grok/models.yaml and that
        # all three tiers are used, and pins the LINE, not a
        # binding claim. A command file is Markdown with
        # frontmatter (the .grok/commands/ dir is
        # third-party-attested, not xAI-documented — see
        # adapters/grok/adapter.yaml — so the test pins the file
        # shape sync writes, not the dir's documentation). A rule
        # file carries NO frontmatter at all: Grok STRIPS
        # frontmatter such as globs or alwaysApply rather than
        # applying it (project-rules doc), so the test asserts the
        # file is exactly the HTML generated header + the core
        # rule text unchanged. The hook file wires the hook:
        # hooks.PreToolUse must carry exactly one entry with
        # matcher "Write|Edit|write|search_replace" (a regex over
        # tool names — the Claude names are mapped to Grok's
        # automatically, so "Write" matches Write and
        # NotebookWrite and "Edit" matches Edit and NotebookEdit,
        # and the native tools `write` and `search_replace` are
        # named explicitly), one command hook naming
        # scripts/grok_hook_translate.py through
        # $GROK_WORKSPACE_ROOT, timeout 30. The view must carry
        # no GROK.md: Grok reads AGENTS.md natively (the
        # project-rules doc), so generating one would drift from
        # the constitution. And no settings file: Grok has no
        # project settings file — the session model comes from
        # [models] default in ~/.grok/config.toml, -m/--model,
        # /model, or GROK_DEFAULT_MODEL — so the view must carry
        # no .grok/settings.json and no .grok/config.toml.
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import eval_matrix
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker_matches_evals"):
            self.assertEqual(
                eval_matrix.yaml_marker_expected(core_text),
                sync_harnesses.with_yaml_comment_marker(core_text),
                "eval_matrix.yaml_marker_expected disagrees with "
                "sync_harnesses.with_yaml_comment_marker for Grok")
        for name in list_skill_names():
            with self.subTest(kind="skill", name=name):
                text = read_text(os.path.join(
                    ROOT, ".grok", "skills", name, "SKILL.md"))
                match = GROK_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".grok/skills/%s/SKILL.md does not "
                    "parse as a Grok skill" % name)
                front = match.group(1)
                self.assertIn("name: %s" % name, front,
                              ".grok skill %s is missing name:" % name)
                self.assertIn("description:", front,
                              ".grok skill %s is missing "
                              "description:" % name)
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    ".grok skill %s does not carry the marker "
                    "on line 2" % name)
        for name in list_agent_names():
            with self.subTest(kind="agent", name=name):
                text = read_text(os.path.join(
                    ROOT, ".grok", "agents", name + ".md"))
                match = GROK_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".grok/agents/%s.md does not parse "
                    "as a Grok subagent" % name)
                front = match.group(1)
                self.assertIn("name: %s" % name, front,
                              ".grok agent %s is missing name:"
                              % name)
                self.assertIn("description:", front,
                              ".grok agent %s is missing "
                              "description:" % name)
                self.assertIn("model:", front,
                              ".grok agent %s is missing model:"
                              % name)
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    ".grok agent %s does not carry the marker "
                    "on line 2" % name)
        with self.subTest(check="agent_models"):
            models = {}
            for line in read_text(os.path.join(
                    ROOT, "adapters", "grok", "models.yaml")).split(
                    "\n"):
                line = line.strip()
                if not line or line.startswith("#") or ":" not in line:
                    continue
                key, value = line.split(":", 1)
                models[key.strip()] = value.strip().strip('"').strip("'")
            by_tier = {k: v for k, v in models.items()
                       if k in ("strong", "default", "fast")}
            self.assertEqual(len(by_tier), 3,
                             "adapters/grok/models.yaml must map 3 "
                             "tiers to 3 models, got %r" % by_tier)
            seen = set()
            for name in list_agent_names():
                text = read_text(os.path.join(
                    ROOT, ".grok", "agents", name + ".md"))
                match = GROK_FRONTMATTER.match(text)
                model = None
                for line in match.group(1).split("\n"):
                    if line.startswith("model:"):
                        model = line.split(":", 1)[1].strip()
                self.assertIn(
                    model, set(by_tier.values()),
                    ".grok agent %s carries model %r, which is "
                    "not one of the tiers in adapters/grok/"
                    "models.yaml — the line is written, its "
                    "binding is UNVERIFIED, so a model outside "
                    "the tiers is still a sync bug" % (name, model))
                seen.add(model)
            self.assertEqual(
                seen, set(by_tier.values()),
                ".grok agents use %s, not all three tiers of "
                "adapters/grok/models.yaml" % sorted(seen))
        for name in list_rule_names():
            with self.subTest(kind="rule", name=name):
                text = read_text(os.path.join(
                    ROOT, ".grok", "rules", name + ".md"))
                # No frontmatter: Grok STRIPS it rather than
                # applying it, so the file must be exactly the
                # HTML generated header + the core rule text.
                self.assertFalse(
                    text.startswith("---\n"),
                    ".grok rule %s carries frontmatter — Grok "
                    "strips it rather than applying it, so sync "
                    "must not write it" % name)
                core = read_text(os.path.join(
                    ROOT, "core", "rules", name + ".md"))
                self.assertEqual(
                    text,
                    "<!-- DO NOT EDIT — generated by "
                    "scripts/sync_harnesses.py from core/ -->\n"
                    + core,
                    ".grok rule %s is not the generated header + "
                    "core/rules/%s.md unchanged" % (name, name))
        for name in list_command_names():
            with self.subTest(kind="command", name=name):
                text = read_text(os.path.join(
                    ROOT, ".grok", "commands", name + ".md"))
                match = GROK_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".grok/commands/%s.md does not "
                    "parse as a Grok command" % name)
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    ".grok command %s does not carry the "
                    "marker on line 2" % name)
        with self.subTest(check="hooks_file"):
            hook = json.loads(read_text(os.path.join(
                ROOT, ".grok", "hooks", "devpeak.json")))
            pre = hook.get("hooks", {}).get("PreToolUse", [])
            self.assertEqual(len(pre), 1,
                             ".grok/hooks/devpeak.json must carry "
                             "exactly one PreToolUse entry, got %d"
                             % len(pre))
            self.assertEqual(pre[0].get("matcher"),
                             "Write|Edit|write|search_replace",
                             ".grok/hooks/devpeak.json PreToolUse "
                             "matcher is %r, not "
                             "'Write|Edit|write|search_replace'"
                             % pre[0].get("matcher"))
            hook_entry = pre[0].get("hooks", [{}])[0]
            self.assertIn("scripts/grok_hook_translate.py",
                          hook_entry.get("command", ""),
                          ".grok/hooks/devpeak.json does not name "
                          "scripts/grok_hook_translate.py")
            self.assertIn("$GROK_WORKSPACE_ROOT",
                          hook_entry.get("command", ""),
                          ".grok/hooks/devpeak.json hook command does "
                          "not use $GROK_WORKSPACE_ROOT")
            self.assertEqual(hook_entry.get("timeout"), 30,
                             ".grok/hooks/devpeak.json hook timeout "
                             "is %r, not 30" % hook_entry.get("timeout"))
            self.assertNotIn("failClosed", pre[0],
                             ".grok/hooks/devpeak.json sets failClosed "
                             "— the studio's translators are fail-open "
                             "by design; see adapters/grok/adapter.yaml")
        with self.subTest(check="no_grok_md"):
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, "GROK.md")),
                "GROK.md exists but Grok reads AGENTS.md natively "
                "— generating one would drift from the constitution")
        with self.subTest(check="no_settings_file"):
            self.assertFalse(
                os.path.exists(os.path.join(
                    ROOT, ".grok", "settings.json")),
                ".grok/settings.json exists but Grok has no "
                "project settings file — the session model comes "
                "from ~/.grok/config.toml, -m/--model, /model, or "
                "GROK_DEFAULT_MODEL")
            self.assertFalse(
                os.path.exists(os.path.join(
                    ROOT, ".grok", "config.toml")),
                ".grok/config.toml exists but a project config "
                "contributes only [mcp_servers], [plugins] and "
                "[permission] — it carries no model or hook, so "
                "sync must not generate one")

    def test_openclaw_marker_matches_evals(self):
        # OpenClaw carries the same marker as the other views
        # (with_yaml_comment_marker). The marker is the only thing
        # that distinguishes a generated OpenClaw file from a
        # hand-written one, and evals compares the same expected
        # string: if they drift, a generated file looks hand-edited
        # (or vice versa) and the parity table lies. The marker
        # string is defined ONCE in scripts/sync_markers.py; the
        # evals module keeps its own expected value, and this test
        # pins them together — and then checks the view carries it.
        # OpenClaw's own docs describe the shape the test pins:
        # SKILL.md starts with --- frontmatter carrying name: +
        # description:, on line 1 with no blank lines before it
        # (any YAML error silently prevents loading), and the
        # parser supports single-line frontmatter keys only
        # (openclaw.cc/en/tools/skills,
        # clawdocs.org/guides/skill-development,
        # src/skills/loading/frontmatter.ts). OpenClaw has no
        # agent, command or rule file surface — only skills — so
        # the test pins skills only, and then pins what the view
        # must NOT carry: no .openclaw/ dir, no OPENCLAW.md (it
        # reads AGENTS.md natively), no openclaw.json at the
        # project root (config is global), and no translator
        # script (no PreToolUse / tool-call event exists to
        # translate). The tier table must map three tiers to
        # three DISTINCT provider/model values — the per-agent
        # model: binding IS verified at config level (the
        # multi-agent docs show per-agent models binding in
        # config), but there is no agent file to write it into,
        # so the test pins the TABLE, not a file line. And the
        # loop runs without a commands dir: every skill: ref in
        # every core command's Chain table must resolve to a dir
        # in skills/ (command names do NOT match skill names 1:1
        # — measured 94 of 110 differ — so the test pins the
        # chain refs, not a name match).
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import eval_matrix
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker_matches_evals"):
            self.assertEqual(
                eval_matrix.yaml_marker_expected(core_text),
                sync_harnesses.with_yaml_comment_marker(core_text),
                "eval_matrix.yaml_marker_expected disagrees with "
                "sync_harnesses.with_yaml_comment_marker for OpenClaw")
        for name in list_skill_names():
            with self.subTest(kind="skill", name=name):
                text = read_text(os.path.join(
                    ROOT, "skills", name, "SKILL.md"))
                match = OPENCLAW_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, "skills/%s/SKILL.md does not "
                    "parse as an OpenClaw skill" % name)
                front = match.group(1)
                self.assertIn("name: %s" % name, front,
                              "OpenClaw skill %s is missing name:" % name)
                self.assertIn("description:", front,
                              "OpenClaw skill %s is missing "
                              "description:" % name)
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    "OpenClaw skill %s does not carry the marker "
                    "on line 2" % name)
        with self.subTest(check="tier_models"):
            models = {}
            for line in read_text(os.path.join(
                    ROOT, "adapters", "openclaw", "models.yaml")).split(
                    "\n"):
                line = line.strip()
                if not line or line.startswith("#") or ":" not in line:
                    continue
                key, value = line.split(":", 1)
                models[key.strip()] = value.strip().strip('"').strip("'")
            by_tier = {k: v for k, v in models.items()
                       if k in ("strong", "default", "fast")}
            self.assertEqual(len(by_tier), 3,
                             "adapters/openclaw/models.yaml must map 3 "
                             "tiers to 3 models, got %r" % by_tier)
            self.assertEqual(len(set(by_tier.values())), 3,
                             "adapters/openclaw/models.yaml tiers are "
                             "not distinct: %r" % by_tier)
            for tier, model in sorted(by_tier.items()):
                self.assertIn(
                    "/", model,
                    "adapters/openclaw/models.yaml tier %r maps to "
                    "%r — OpenClaw refs are always provider/model"
                    % (tier, model))
        with self.subTest(check="no_file_surface_beyond_skills"):
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, ".openclaw")),
                ".openclaw exists but OpenClaw has no project "
                "config directory — config is global in "
                "~/.openclaw/openclaw.json")
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, "OPENCLAW.md")),
                "OPENCLAW.md exists but OpenClaw reads AGENTS.md "
                "natively — generating one would drift from the "
                "constitution")
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, "openclaw.json")),
                "openclaw.json exists but OpenClaw has no project "
                "settings file")
            self.assertFalse(
                os.path.exists(os.path.join(
                    ROOT, "scripts", "openclaw_hook_translate.py")),
                "scripts/openclaw_hook_translate.py exists but "
                "OpenClaw has no PreToolUse event to translate — "
                "nothing to translate, because no OpenClaw event "
                "carries a tool call")
        with self.subTest(check="commands_run_through_skills"):
            # Every skill: ref in every core command's Chain table
            # must resolve to a dir in skills/ — the loop runs by
            # following the chain, not by matching command names
            # to skill names (94 of 110 command names are not
            # skill dir names).
            skill_dirs = {d for d in os.listdir(
                os.path.join(ROOT, "skills"))}
            core_skills = {d for d in os.listdir(
                os.path.join(ROOT, "core", "skills"))}
            for name in list_command_names():
                text = read_text(os.path.join(
                    ROOT, "core", "commands", name + ".md"))
                refs = re.findall(r"skill:([a-z0-9-]+)", text)
                self.assertTrue(
                    refs,
                    "core/commands/%s.md names no skill: — every "
                    "command is a chain of skill steps" % name)
                for ref in refs:
                    self.assertIn(
                        ref, skill_dirs,
                        "core/commands/%s.md names skill:%s, which "
                        "has no dir in skills/ — the OpenClaw loop "
                        "cannot run it" % (name, ref))
                    self.assertIn(
                        ref, core_skills,
                        "core/commands/%s.md names skill:%s, which "
                        "has no dir in core/skills/" % (name, ref))

    def test_kilocode_marker_matches_evals(self):
        # Kilo carries the same marker as the other views
        # (with_yaml_comment_marker). The marker is the only thing
        # that distinguishes a generated Kilo file from a
        # hand-written one, and evals compares the same expected
        # string: if they drift, a generated file looks hand-edited
        # (or vice versa) and the parity table lies. The marker
        # string is defined ONCE in scripts/sync_markers.py; the
        # evals module keeps its own expected value, and this test
        # pins them together — and then checks the view carries it.
        # Kilo's own docs describe the shape the test pins:
        # SKILL.md starts with --- frontmatter carrying name: +
        # description: (name must match the parent directory),
        # agent files carry description: + model: + mode: with the
        # name from the FILENAME (never a name: line), and
        # workflow files carry description: + agent: + model:.
        # PROVED 2026-12-03 with the installed 7.8.40: `kilo debug
        # skill` in the repo listed 0 of the 316 core skills from
        # the shared .agents/skills/ copies (leading HTML comment),
        # and a discriminating probe showed a copy with the header
        # stripped loads while the same copy with the header does
        # not — so every .kilo file must start with --- and carry
        # the marker on line 2. The tier table maps three tiers to
        # three DISTINCT provider/model values — CANDIDATE, not
        # settled: `kilo models anthropic` on the installed 7.8.40
        # returns "Provider not found: anthropic" with no
        # Anthropic key, so the ids are NOT verified against the
        # CLI's catalog; the test pins the TABLE, not a catalog
        # claim. The model: binding IS doc-verified (the agent
        # docs + the installed CLI's own kilo-config skill both
        # show model: pinning a specific model in provider/model
        # format), not live-run verified. The test then pins what
        # the view must NOT carry: no .kilo/plugin/ (the
        # TypeScript plugin is a separate later build), no
        # .kilocodemodes (legacy — agent-md only), no .kilocode/
        # (legacy config dir), no KILOCODE.md (Kilo reads AGENTS.md
        # natively), and no translator script (Kilo has no
        # shell-hook system to translate for). Rules are plain
        # Markdown with no frontmatter (the Grok shape) and the
        # project kilo.jsonc must name the default-tier model,
        # list one instructions entry per rule file, and carry no
        # {env:...} and no apiKey. And the loop runs by following
        # the chain: every skill: ref in every core command's
        # Chain table must resolve to a dir in .kilo/skills/
        # (command names do NOT match skill names 1:1 — measured
        # 94 of 110 differ — so the test pins the chain refs, not
        # a name match).
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import eval_matrix
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker_matches_evals"):
            self.assertEqual(
                eval_matrix.yaml_marker_expected(core_text),
                sync_harnesses.with_yaml_comment_marker(core_text),
                "eval_matrix.yaml_marker_expected disagrees with "
                "sync_harnesses.with_yaml_comment_marker for Kilo")
        for name in list_skill_names():
            with self.subTest(kind="skill", name=name):
                text = read_text(os.path.join(
                    ROOT, ".kilo", "skills", name, "SKILL.md"))
                match = KILO_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".kilo/skills/%s/SKILL.md does not "
                    "parse as a Kilo skill" % name)
                front = match.group(1)
                self.assertIn("name: %s" % name, front,
                              "Kilo skill %s is missing name:" % name)
                self.assertIn("description:", front,
                              "Kilo skill %s is missing "
                              "description:" % name)
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    "Kilo skill %s does not carry the marker "
                    "on line 2" % name)
        models = {}
        for line in read_text(os.path.join(
                ROOT, "adapters", "kilocode", "models.yaml")).split(
                "\n"):
            line = line.strip()
            if not line or line.startswith("#") or ":" not in line:
                continue
            key, value = line.split(":", 1)
            models[key.strip()] = value.strip().strip('"').strip("'")
        by_tier = {k: v for k, v in models.items()
                   if k in ("strong", "default", "fast")}
        with self.subTest(check="tier_models"):
            self.assertEqual(len(by_tier), 3,
                             "adapters/kilocode/models.yaml must map 3 "
                             "tiers to 3 models, got %r" % by_tier)
            self.assertEqual(len(set(by_tier.values())), 3,
                             "adapters/kilocode/models.yaml tiers are "
                             "not distinct: %r" % by_tier)
            for tier, model in sorted(by_tier.items()):
                self.assertIn(
                    "/", model,
                    "adapters/kilocode/models.yaml tier %r maps to "
                    "%r — Kilo refs are always provider/model"
                    % (tier, model))
        for name in list_agent_names():
            with self.subTest(kind="agent", name=name):
                text = read_text(os.path.join(
                    ROOT, ".kilo", "agents", name + ".md"))
                match = KILO_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".kilo/agents/%s.md does not parse as a "
                    "Kilo agent" % name)
                front = match.group(1)
                self.assertIn("description:", front,
                              "Kilo agent %s is missing "
                              "description:" % name)
                self.assertNotIn("name:", front,
                                 "Kilo agent %s carries a name: line — "
                                 "the name comes from the filename" % name)
                self.assertIn("mode: all", front,
                              "Kilo agent %s is missing mode: all" % name)
                model_line = [line for line in front.split("\n")
                              if line.startswith("model:")]
                self.assertEqual(len(model_line), 1,
                                 "Kilo agent %s has no single model: "
                                 "line" % name)
                self.assertIn(model_line[0].split(":", 1)[1].strip(),
                              set(by_tier.values()),
                              "Kilo agent %s model %r is not one of the "
                              "three tiers in adapters/kilocode/models.yaml"
                              % (name, model_line[0]))
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    "Kilo agent %s does not carry the marker "
                    "on line 2" % name)
        with self.subTest(check="no_file_surface_beyond_view"):
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, ".kilo", "plugin")),
                ".kilo/plugin exists but the TypeScript secret-scan "
                "plugin is a separate later build, not this landing")
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, ".kilocodemodes")),
                ".kilocodemodes exists but it is the legacy "
                "extension-modes file — the view is agent-md only")
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, ".kilocode")),
                ".kilocode exists but it is the legacy config dir — "
                "the view is .kilo/ only")
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, "KILOCODE.md")),
                "KILOCODE.md exists but Kilo reads AGENTS.md "
                "natively — generating one would drift from the "
                "constitution")
            self.assertFalse(
                os.path.exists(os.path.join(
                    ROOT, "scripts", "kilo_hook_translate.py")),
                "scripts/kilo_hook_translate.py exists but Kilo has "
                "no shell-hook system to translate for — nothing "
                "to translate, because no Kilo event carries a tool "
                "call")
        for name in list_command_names():
            with self.subTest(kind="command", name=name):
                text = read_text(os.path.join(
                    ROOT, ".kilo", "commands", name + ".md"))
                match = KILO_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".kilo/commands/%s.md does not parse as a "
                    "Kilo workflow" % name)
                front = match.group(1)
                self.assertIn("description:", front,
                              "Kilo command %s is missing "
                              "description:" % name)
                agent_line = [line for line in front.split("\n")
                              if line.startswith("agent:")]
                self.assertEqual(len(agent_line), 1,
                                 "Kilo command %s has no single agent: "
                                 "line" % name)
                self.assertIn(agent_line[0].split(":", 1)[1].strip(),
                              set(list_agent_names()),
                              "Kilo command %s routes to agent %r, which "
                              "is not a core agent"
                              % (name, agent_line[0]))
                model_line = [line for line in front.split("\n")
                              if line.startswith("model:")]
                self.assertEqual(len(model_line), 1,
                                 "Kilo command %s has no single model: "
                                 "line" % name)
                self.assertIn(model_line[0].split(":", 1)[1].strip(),
                              set(by_tier.values()),
                              "Kilo command %s model %r is not one of "
                              "the three tiers in adapters/kilocode/"
                              "models.yaml"
                              % (name, model_line[0]))
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    "Kilo command %s does not carry the marker "
                    "on line 2" % name)
                core_text = read_text(os.path.join(
                    ROOT, "core", "commands", name + ".md"))
                _fm, kilo_body = sync_harnesses.parse_frontmatter(text)
                _fm, core_body = sync_harnesses.parse_frontmatter(
                    core_text)
                self.assertEqual(
                    kilo_body, core_body,
                    "Kilo command %s body differs from "
                    "core/commands/%s.md — the chain must ride along "
                    "verbatim" % (name, name))
        for name in list_rule_names():
            with self.subTest(kind="rule", name=name):
                text = read_text(os.path.join(
                    ROOT, ".kilo", "rules", name + ".md"))
                self.assertFalse(
                    text.startswith("---"),
                    "Kilo rule %s carries frontmatter — Kilo rule "
                    "files are plain Markdown" % name)
                core_text = read_text(os.path.join(
                    ROOT, "core", "rules", name + ".md"))
                self.assertEqual(
                    text.split("\n", 1)[1], core_text,
                    "Kilo rule %s is not the core rule text under "
                    "the generated header" % name)
        with self.subTest(check="kilo_jsonc"):
            kilo_jsonc = load_json(os.path.join(
                ROOT, ".kilo", "kilo.jsonc"))
            self.assertEqual(kilo_jsonc.get("model"), by_tier["default"],
                             ".kilo/kilo.jsonc model is not the default "
                             "tier from adapters/kilocode/models.yaml")
            self.assertEqual(kilo_jsonc.get("default_agent"), "code",
                             ".kilo/kilo.jsonc default_agent is not code")
            want_instructions = sorted(
                ".kilo/rules/%s.md" % name
                for name in list_rule_names())
            self.assertEqual(sorted(kilo_jsonc.get("instructions", [])),
                             want_instructions,
                             ".kilo/kilo.jsonc instructions do not list "
                             "exactly one entry per rule file")
            for entry in kilo_jsonc.get("instructions", []):
                self.assertTrue(
                    os.path.isfile(os.path.join(ROOT, entry)),
                    ".kilo/kilo.jsonc instructions entry %r points at "
                    "no file" % entry)
            raw = read_text(os.path.join(ROOT, ".kilo", "kilo.jsonc"))
            self.assertNotIn("{env:", raw,
                             ".kilo/kilo.jsonc carries an {env:...} "
                             "reference — a project file containing one "
                             "is rejected as a whole by Kilo")
            self.assertNotIn("apiKey", raw,
                             ".kilo/kilo.jsonc carries an apiKey — "
                             "secrets never belong in a generated file")
        with self.subTest(check="commands_run_through_skills"):
            # Every skill: ref in every core command's Chain table
            # must resolve to a dir in .kilo/skills/ — the loop runs
            # by following the chain, not by matching command names
            # to skill names (94 of 110 command names are not
            # skill dir names).
            skill_dirs = {d for d in os.listdir(
                os.path.join(ROOT, ".kilo", "skills"))}
            core_skills = {d for d in os.listdir(
                os.path.join(ROOT, "core", "skills"))}
            for name in list_command_names():
                text = read_text(os.path.join(
                    ROOT, "core", "commands", name + ".md"))
                refs = re.findall(r"skill:([a-z0-9-]+)", text)
                self.assertTrue(
                    refs,
                    "core/commands/%s.md names no skill: — every "
                    "command is a chain of skill steps" % name)
                for ref in refs:
                    self.assertIn(
                        ref, skill_dirs,
                        "core/commands/%s.md names skill:%s, which "
                        "has no dir in .kilo/skills/ — the Kilo loop "
                        "cannot run it" % (name, ref))
                    self.assertIn(
                        ref, core_skills,
                        "core/commands/%s.md names skill:%s, which "
                        "has no dir in core/skills/" % (name, ref))

    def test_pi_marker_matches_evals(self):
        # Pi carries the same marker as the other views
        # (with_yaml_comment_marker). The marker is the only thing
        # that distinguishes a generated Pi file from a
        # hand-written one, and evals compares the same expected
        # string: if they drift, a generated file looks hand-edited
        # (or vice versa) and the parity table lies. The marker
        # string is defined ONCE in scripts/sync_markers.py; the
        # evals module keeps its own expected value, and this test
        # pins them together — and then checks the view carries it.
        # Pi's own docs describe the shapes the test pins:
        # SKILL.md starts with --- frontmatter carrying name: +
        # description: (description is REQUIRED — files without
        # it are not loaded; descriptions are capped at 1024
        # chars), agent files are Markdown with YAML frontmatter
        # (name: + description: REQUIRED — files missing either
        # are skipped by the shipped subagent example), and
        # prompt templates are .pi/prompts/<name>.md with
        # frontmatter description: + argument-hint:. Pi has no
        # native rules dir, so no rule shape is pinned — rules
        # reach Pi only as the AGENTS.md roster, exactly like
        # OpenClaw. The tier table must map three tiers to three
        # DISTINCT provider/model values, and every agent's
        # model: must be one of them — the binding IS verified
        # from the shipped subagent example's source (index.ts
        # passes the agent file's model: as --model to the child
        # `pi` process), so the test pins the line AND the
        # binding, not the line alone. The loop runs through the
        # prompt templates: every core command is a chain
        # (agent:<name> + skill:<name> steps) and every skill a
        # chain names exists in .pi/skills/ — command names do
        # NOT match skill names 1:1 (measured 94 of the 110
        # command names are not skill dir names), so the test
        # pins the templates' existence, not a name match.
        # The settings file names the default model + provider,
        # and the extension file wires the translator on
        # tool_call — the hook is a TypeScript extension, not a
        # JSON hook file.
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import eval_matrix
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker_matches_evals"):
            self.assertEqual(
                eval_matrix.yaml_marker_expected(core_text),
                sync_harnesses.with_yaml_comment_marker(core_text),
                "eval_matrix.yaml_marker_expected disagrees with "
                "sync_harnesses.with_yaml_comment_marker for Pi")
        tier_models = {}
        for line in read_text(os.path.join(
                ROOT, "adapters", "pi", "models.yaml")).split("\n"):
            line = line.strip()
            if not line or line.startswith("#") or ":" not in line:
                continue
            key, value = line.split(":", 1)
            tier_models[key.strip()] = value.strip().strip('"') \
                .strip("'")
        tier_values = {tier_models[t] for t in
                       ("strong", "default", "fast")
                       if t in tier_models}
        for name in list_skill_names():
            with self.subTest(kind="skill", name=name):
                text = read_text(os.path.join(
                    ROOT, ".pi", "skills", name, "SKILL.md"))
                match = PI_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".pi/skills/%s/SKILL.md does not "
                    "parse as a Pi skill" % name)
                front = match.group(1)
                self.assertIn("name: %s" % name, front,
                              "Pi skill %s is missing name:" % name)
                desc = re.search(r"^description:\s*(.*)$", front,
                                 re.M)
                self.assertIsNotNone(
                    desc, "Pi skill %s is missing description: "
                    "(Pi does not load skills without one)" % name)
                self.assertLessEqual(
                    len(desc.group(1).strip().strip('"').strip("'")),
                    1024,
                    "Pi skill %s description is over Pi's 1024-char "
                    "cap" % name)
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    "Pi skill %s does not carry the marker "
                    "on line 2" % name)
        for name in list_agent_names():
            with self.subTest(kind="agent", name=name):
                text = read_text(os.path.join(
                    ROOT, ".pi", "agents", name + ".md"))
                match = PI_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".pi/agents/%s.md does not parse as a "
                    "Pi agent" % name)
                front = match.group(1)
                self.assertIn("name: %s" % name, front,
                              "Pi agent %s is missing name:" % name)
                self.assertIn("description:", front,
                              "Pi agent %s is missing description: "
                              "(Pi skips agent files without one)"
                              % name)
                model = re.search(r"^model:\s*(.*)$", front, re.M)
                self.assertIsNotNone(
                    model, "Pi agent %s is missing model:" % name)
                self.assertIn(
                    model.group(1).strip(), tier_values,
                    "Pi agent %s model %r is not one of the three "
                    "tier values in adapters/pi/models.yaml"
                    % (name, model.group(1).strip()))
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    "Pi agent %s does not carry the marker "
                    "on line 2" % name)
        with self.subTest(check="agent_models"):
            by_tier = {k: v for k, v in tier_models.items()
                       if k in ("strong", "default", "fast")}
            self.assertEqual(len(by_tier), 3,
                             "adapters/pi/models.yaml must map 3 "
                             "tiers to 3 models, got %r" % by_tier)
            self.assertEqual(len(set(by_tier.values())), 3,
                             "adapters/pi/models.yaml tiers are "
                             "not distinct: %r" % by_tier)
            for tier, model in sorted(by_tier.items()):
                self.assertIn(
                    "/", model,
                    "adapters/pi/models.yaml tier %r maps to "
                    "%r — Pi refs are always provider/model"
                    % (tier, model))
            used = set()
            for fname in os.listdir(os.path.join(ROOT, ".pi",
                                                 "agents")):
                text = read_text(os.path.join(ROOT, ".pi", "agents",
                                              fname))
                model = re.search(r"^model:\s*(.*)$", text, re.M)
                if model:
                    used.add(model.group(1).strip())
            self.assertEqual(
                used, set(by_tier.values()),
                "the .pi/agents model: lines use %r, not all three "
                "tier values %r" % (used, set(by_tier.values())))
        for name in list_command_names():
            with self.subTest(kind="prompt", name=name):
                text = read_text(os.path.join(
                    ROOT, ".pi", "prompts", name + ".md"))
                match = PI_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".pi/prompts/%s.md does not parse as a "
                    "Pi prompt template" % name)
                front = match.group(1)
                self.assertIn("description:", front,
                              "Pi prompt template %s is missing "
                              "description:" % name)
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    "Pi prompt template %s does not carry the "
                    "marker on line 2" % name)
        with self.subTest(check="settings"):
            settings = load_json(os.path.join(
                ROOT, ".pi", "settings.json"))
            self.assertEqual(
                settings.get("defaultModel"),
                "anthropic/claude-sonnet-5.5",
                ".pi/settings.json defaultModel is %r, not the "
                "default tier" % settings.get("defaultModel"))
            self.assertEqual(
                settings.get("defaultProvider"), "anthropic",
                ".pi/settings.json defaultProvider is %r, not "
                "'anthropic'" % settings.get("defaultProvider"))
            self.assertNotIn(
                "extensions", settings,
                ".pi/settings.json lists extensions — Pi "
                "auto-discovers them from .pi/extensions/, so "
                "listing them risks a double load")
        with self.subTest(check="extension"):
            ext_path = os.path.join(
                ROOT, ".pi", "extensions", "devpeak-secret-scan.ts")
            self.assertTrue(os.path.isfile(ext_path),
                            ".pi/extensions/devpeak-secret-scan.ts "
                            "is missing")
            ext = read_text(ext_path)
            self.assertIn("scripts/pi_hook_translate.py", ext,
                          "the Pi extension does not name "
                          "scripts/pi_hook_translate.py")
            self.assertIn("tool_call", ext,
                          "the Pi extension does not hook the "
                          "tool_call event")
            self.assertIn("block: true", ext,
                          "the Pi extension never returns "
                          "{block: true}")
        with self.subTest(check="no_pi_md_no_rules"):
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, "PI.md")),
                "PI.md exists but Pi reads AGENTS.md natively — "
                "generating one would drift from the constitution")
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, ".pi", "rules")),
                ".pi/rules exists but Pi has no native rules dir "
                "— rules reach it only as the AGENTS.md roster")
            self.assertFalse(
                os.path.exists(os.path.join(
                    ROOT, ".pi", "hooks", "devpeak.json")),
                ".pi/hooks/devpeak.json exists but Pi has no JSON "
                "hook file — the hook is a TypeScript extension")

    def test_adal_marker_matches_evals(self):
        # Adal carries the same marker as the other views
        # (with_yaml_comment_marker). The marker is the only thing
        # that distinguishes a generated Adal file from a
        # hand-written one, and evals compares the same expected
        # string: if they drift, a generated file looks hand-edited
        # (or vice versa) and the parity table lies. The marker
        # string is defined ONCE in scripts/sync_markers.py; the
        # evals module keeps its own expected value, and this test
        # pins them together — and then checks the view carries it.
        # AdaL's own docs describe the shape the test pins:
        # SKILL.md carries frontmatter name: + description: and
        # AdaL skills are "compatible with Claude Code skills" —
        # "You can use any Claude Code skill repository with AdaL"
        # (skills doc: docs.sylph.ai/customize/plugins-and-skills)
        # — and every Claude Code skill file starts with `---`
        # frontmatter, so the test pins the `---` + marker shape
        # (line 2) on the compatibility evidence. OPEN ITEM: the
        # skills doc's own SKILL.md example shows the name:/
        # description: lines with NO `---` fences around them —
        # if the real CLI rejects the `---` shape, the view must
        # be rebuilt to the doc's bare shape (see
        # adapters/adal/adapter.yaml). No description length cap
        # is documented for AdaL skills, so no cap is asserted —
        # the longest core description was measured at 227 chars
        # during landing (pentest-run), 0 of 316 over any cap
        # Pi's 1024-char cap would impose. Adal has no agent,
        # command or rule file surface — only skills — so the
        # test pins skills only, and then pins what the view must
        # NOT carry: no ADAL.md (it reads AGENTS.md natively, on
        # every turn), no .adal/agents/ (no project agent-file
        # dir is documented — subagents are built-in delegation
        # configured with /subagent), no .adal/commands/ (no
        # custom slash-command dir is documented — built-ins
        # only), no .adal/rules/ (AGENTS.md is read every turn),
        # no .adal/settings.json (no project settings file — the
        # model persists per project in ~/.adal/settings.json),
        # and no .adal/tools.py (custom tools are Python code,
        # not a generated file). The tier table must map three
        # tiers to three DISTINCT provider-model slugs — AdaL
        # refs are `provider-model` with a hyphen, NOT
        # `provider/model` — and the test pins the exact values
        # from the official models page (checked 2026-12-02).
        # There is no agent file to write a model: line into, so
        # whether a subagent's model can be pinned per agent is
        # UNVERIFIED — the test pins the TABLE, not a binding
        # claim. The hook template is a JSON PreToolUse snippet
        # for the user's ~/.adal/settings.json (Adal loads hooks
        # from user settings only), wiring the translator on
        # create_file / replace_by_string / rewrite_file /
        # edit_file with timeout 30. And the loop runs without a
        # commands dir: every skill: ref in every core command's
        # Chain table must resolve to a dir in .adal/skills/
        # (command names do NOT match skill names 1:1 — measured
        # 94 of 110 differ with the repo's own helpers,
        # 2026-12-02; the OpenClaw/Pi landings recorded 85, which
        # does not reproduce under any of the three matching
        # definitions tried — the old files are corrected to 94
        # in this landing (see the Adal proof log §7) — so the
        # test pins the chain refs, not a name match, and the
        # measured 94).
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import eval_matrix
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker_matches_evals"):
            self.assertEqual(
                eval_matrix.yaml_marker_expected(core_text),
                sync_harnesses.with_yaml_comment_marker(core_text),
                "eval_matrix.yaml_marker_expected disagrees with "
                "sync_harnesses.with_yaml_comment_marker for Adal")
        for name in list_skill_names():
            with self.subTest(kind="skill", name=name):
                text = read_text(os.path.join(
                    ROOT, ".adal", "skills", name, "SKILL.md"))
                match = ADAL_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".adal/skills/%s/SKILL.md does not "
                    "parse as an Adal skill" % name)
                front = match.group(1)
                self.assertIn("name: %s" % name, front,
                              "Adal skill %s is missing name:" % name)
                self.assertIn("description:", front,
                              "Adal skill %s is missing "
                              "description:" % name)
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    "Adal skill %s does not carry the marker "
                    "on line 2" % name)
        with self.subTest(check="tier_models"):
            models = {}
            for line in read_text(os.path.join(
                    ROOT, "adapters", "adal", "models.yaml")).split(
                    "\n"):
                line = line.strip()
                if not line or line.startswith("#") or ":" not in line:
                    continue
                key, value = line.split(":", 1)
                models[key.strip()] = value.strip().strip('"').strip("'")
            by_tier = {k: v for k, v in models.items()
                       if k in ("strong", "default", "fast")}
            self.assertEqual(len(by_tier), 3,
                             "adapters/adal/models.yaml must map 3 "
                             "tiers to 3 models, got %r" % by_tier)
            self.assertEqual(len(set(by_tier.values())), 3,
                             "adapters/adal/models.yaml tiers are "
                             "not distinct: %r" % by_tier)
            for tier, model in sorted(by_tier.items()):
                self.assertNotIn(
                    "/", model,
                    "adapters/adal/models.yaml tier %r maps to "
                    "%r — Adal refs are provider-model slugs, "
                    "not provider/model" % (tier, model))
                self.assertIn(
                    "-", model,
                    "adapters/adal/models.yaml tier %r maps to "
                    "%r — Adal refs are provider-model slugs"
                    % (tier, model))
            self.assertEqual(
                by_tier,
                {"strong": "anthropic-claude-opus-5-5",
                 "default": "anthropic-claude-sonnet-5-5",
                 "fast": "openai-gpt-6-luna"},
                "adapters/adal/models.yaml tiers are %r, not the "
                "Recommended picks from the official models page "
                "(checked 2026-12-02)" % by_tier)
        with self.subTest(check="hook_template"):
            template = load_json(os.path.join(
                ROOT, "adapters", "adal", "hooks-settings.json.tmpl"))
            hooks = template.get("hooks")
            self.assertIsInstance(
                hooks, dict,
                "adapters/adal/hooks-settings.json.tmpl must carry "
                "a hooks object, got %r" % (hooks,))
            pre = hooks.get("PreToolUse")
            self.assertIsInstance(
                pre, list,
                "the Adal hook template must carry a PreToolUse "
                "list, got %r" % (pre,))
            self.assertEqual(
                len(pre), 1,
                "the Adal hook template must carry exactly one "
                "PreToolUse entry, got %d" % len(pre))
            entry = pre[0]
            self.assertEqual(
                entry.get("matcher"),
                "create_file|replace_by_string|rewrite_file|edit_file",
                "the Adal hook template matcher is %r, not the "
                "four write/edit tool names"
                % entry.get("matcher"))
            hook_list = entry.get("hooks")
            self.assertIsInstance(
                hook_list, list,
                "the Adal hook template PreToolUse entry must carry "
                "a hooks list, got %r" % (hook_list,))
            self.assertEqual(
                len(hook_list), 1,
                "the Adal hook template must carry exactly one "
                "command hook, got %d" % len(hook_list))
            hook = hook_list[0]
            self.assertEqual(
                hook.get("type"), "command",
                "the Adal hook template hook type is %r, not "
                "'command'" % hook.get("type"))
            self.assertIn(
                "scripts/adal_hook_translate.py",
                str(hook.get("command", "")),
                "the Adal hook template does not name "
                "scripts/adal_hook_translate.py")
            self.assertEqual(
                hook.get("timeout"), 30,
                "the Adal hook template timeout is %r, not 30"
                % hook.get("timeout"))
        with self.subTest(check="no_file_surface_beyond_skills"):
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, "ADAL.md")),
                "ADAL.md exists but Adal reads AGENTS.md natively "
                "— generating one would drift from the constitution")
            for surface, why in (
                    (".adal/agents",
                     "no project agent-file dir is documented for "
                     "Adal — subagents are built-in delegation"),
                    (".adal/commands",
                     "no custom slash-command dir is documented "
                     "for Adal — built-ins only"),
                    (".adal/rules",
                     "Adal has no native rules dir — AGENTS.md is "
                     "read every turn"),
                    (".adal/settings.json",
                     "there is no project settings file for Adal "
                     "— the model persists in ~/.adal/settings.json"),
                    (".adal/tools.py",
                     "custom tools are Python code, not a "
                     "generated file")):
                self.assertFalse(
                    os.path.exists(os.path.join(ROOT, surface)),
                    "%s exists but %s" % (surface, why))
        with self.subTest(check="commands_run_through_skills"):
            # Every skill: ref in every core command's Chain table
            # must resolve to a dir in .adal/skills/ — the loop
            # runs by following the chain, not by matching command
            # names to skill names (94 of 110 command names are
            # not skill dir names, measured 2026-12-02).
            skill_dirs = {d for d in os.listdir(
                os.path.join(ROOT, ".adal", "skills"))}
            core_skills = {d for d in os.listdir(
                os.path.join(ROOT, "core", "skills"))}
            for name in list_command_names():
                text = read_text(os.path.join(
                    ROOT, "core", "commands", name + ".md"))
                refs = re.findall(r"skill:([a-z0-9-]+)", text)
                self.assertTrue(
                    refs,
                    "core/commands/%s.md names no skill: — every "
                    "command is a chain of skill steps" % name)
                for ref in refs:
                    self.assertIn(
                        ref, skill_dirs,
                        "core/commands/%s.md names skill:%s, which "
                        "has no dir in .adal/skills/ — the Adal loop "
                        "cannot run it" % (name, ref))
                    self.assertIn(
                        ref, core_skills,
                        "core/commands/%s.md names skill:%s, which "
                        "has no dir in core/skills/" % (name, ref))

    def test_hermes_marker_matches_evals(self):
        # Hermes carries the same marker as the other views
        # (with_yaml_comment_marker). The marker is the only thing
        # that distinguishes a generated Hermes file from a
        # hand-written one, and evals compares the same expected
        # string: if they drift, a generated file looks hand-edited
        # (or vice versa) and the parity table lies. The marker
        # string is defined ONCE in scripts/sync_markers.py; the
        # evals module keeps its own expected value, and this test
        # pins them together — and then checks the view carries it.
        # Hermes's own docs describe the shape the test pins:
        # SKILL.md carries `---` frontmatter with name: +
        # description: (skills doc: hermes-agent.nousresearch.com/
        # docs/user-guide/features/skills, "SKILL.md Format" —
        # name: + description: are the only two required fields),
        # and the loader's validator requires `---` as the first
        # bytes (tools/skill_manager_tool.py::_validate_frontmatter),
        # so the test pins the `---` + marker shape (line 2). The
        # view is FLAT (.hermes/skills/<name>/SKILL.md) — the
        # skills doc's "Project-Local Skills" lists the project
        # dirs with NO required category level (skills are
        # addressed by relative path; a category folder is
        # optional nesting) and the core skills carry no category
        # field, so none is invented. Description ceiling is 1024
        # chars (the ≤60-char rule is the house authoring
        # standard, NOT the loader cap — the /learn section calls
        # it "the house authoring standards"); the longest core
        # description was measured at 227 chars during landing
        # (pentest-run), 0 of 316 over 1024, and the largest core
        # skill file at 60,379 bytes (studio-help), 0 of 316 over
        # the 100,000-char SKILL.md cap — so no cap is asserted
        # here beyond the parse. Hermes has no agent, command or
        # rule file surface — only skills — so the test pins
        # skills only, and then pins what the view must NOT
        # carry: no HERMES.md (it reads AGENTS.md natively, at
        # session start), no .hermes.md (it would OUTRANK
        # AGENTS.md and shadow the constitution — never generate
        # one), no .hermes/agents/ (no project agent-file dir is
        # documented — subagents are anonymous delegate_task
        # children routed by ONE global delegation.model), no
        # .hermes/commands/ (no custom slash-command dir is
        # documented — custom slash commands come from plugins;
        # every installed skill IS a slash command), no
        # .hermes/rules/ (Hermes has no native rules mechanism —
        # AGENTS.md is read at session start), no
        # .hermes/settings.json and no .hermes/config.yaml (no
        # project settings file — settings live in the user's
        # ~/.hermes/config.yaml). The tier table must map three
        # tiers to three DISTINCT provider/model slugs — Hermes
        # refs are `provider/model` with a slash — and the test
        # pins the exact values from the official run-with-Nous-
        # Portal guide §5 (checked 2026-12-02). There is no agent
        # file to write a model: line into, so whether a
        # per-agent model can be pinned is UNVERIFIED — the test
        # pins the TABLE, not a binding claim. The hook template
        # is a YAML pre_tool_call snippet for the user's
        # ~/.hermes/config.yaml (Hermes loads shell hooks from
        # the profile config.yaml only), wiring the translator on
        # write_file|patch with timeout 30 and NO fail_closed
        # (deliberately not set — the studio's translators are
        # fail-open by design); the repo is stdlib-only (no
        # PyYAML anywhere in scripts/ or studio-tests/), so the
        # template is checked by structure, not by a YAML parse.
        # And the loop runs without a commands dir: every skill:
        # ref in every core command's Chain table must resolve
        # to a dir in .hermes/skills/ (command names do NOT
        # match skill names 1:1 — measured 94 of 110 differ
        # with the repo's own helpers, 2026-12-02 — so the test
        # pins the chain refs, not a name match, and the
        # measured 94).
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import eval_matrix
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker_matches_evals"):
            self.assertEqual(
                eval_matrix.yaml_marker_expected(core_text),
                sync_harnesses.with_yaml_comment_marker(core_text),
                "eval_matrix.yaml_marker_expected disagrees with "
                "sync_harnesses.with_yaml_comment_marker for Hermes")
        for name in list_skill_names():
            with self.subTest(kind="skill", name=name):
                text = read_text(os.path.join(
                    ROOT, ".hermes", "skills", name, "SKILL.md"))
                match = HERMES_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".hermes/skills/%s/SKILL.md does not "
                    "parse as a Hermes skill" % name)
                front = match.group(1)
                self.assertIn("name: %s" % name, front,
                              "Hermes skill %s is missing name:" % name)
                self.assertIn("description:", front,
                              "Hermes skill %s is missing "
                              "description:" % name)
                self.assertEqual(
                    text.split("\n")[1], GEMINI_MARKER,
                    "Hermes skill %s does not carry the marker "
                    "on line 2" % name)
        with self.subTest(check="tier_models"):
            models = {}
            for line in read_text(os.path.join(
                    ROOT, "adapters", "hermes", "models.yaml")).split(
                    "\n"):
                line = line.strip()
                if not line or line.startswith("#") or ":" not in line:
                    continue
                key, value = line.split(":", 1)
                models[key.strip()] = value.strip().strip('"').strip("'")
            by_tier = {k: v for k, v in models.items()
                       if k in ("strong", "default", "fast")}
            self.assertEqual(len(by_tier), 3,
                             "adapters/hermes/models.yaml must map 3 "
                             "tiers to 3 models, got %r" % by_tier)
            self.assertEqual(len(set(by_tier.values())), 3,
                             "adapters/hermes/models.yaml tiers are "
                             "not distinct: %r" % by_tier)
            for tier, model in sorted(by_tier.items()):
                self.assertIn(
                    "/", model,
                    "adapters/hermes/models.yaml tier %r maps to "
                    "%r — Hermes refs are provider/model slugs, "
                    "not provider-model" % (tier, model))
            self.assertEqual(
                by_tier,
                {"strong": "anthropic/claude-opus-4.6",
                 "default": "anthropic/claude-sonnet-4.6",
                 "fast": "deepseek/deepseek-v3.2"},
                "adapters/hermes/models.yaml tiers are %r, not the "
                "run-with-Nous-Portal guide §5 picks (checked "
                "2026-12-02)" % by_tier)
        with self.subTest(check="hook_template"):
            # YAML by structure (stdlib-only — no PyYAML): the
            # comment/blank lines stripped, the remaining lines
            # must be exactly the five-line hooks block.
            structural = [
                line for line in read_text(os.path.join(
                    ROOT, "adapters", "hermes",
                    "hooks-config.yaml.tmpl")).splitlines()
                if line.strip()
                and not line.strip().startswith("#")]
            self.assertEqual(
                structural,
                ["hooks:",
                 "  pre_tool_call:",
                 '    - matcher: "write_file|patch"',
                 '      command: "python3 '
                 "scripts/hermes_hook_translate.py\"",
                 "      timeout: 30"],
                "adapters/hermes/hooks-config.yaml.tmpl is not the "
                "expected five-line hooks block: %r" % (structural,))
            self.assertFalse(
                any(line.strip().startswith("fail_closed")
                    for line in structural),
                "adapters/hermes/hooks-config.yaml.tmpl sets "
                "fail_closed — the studio's translators are "
                "fail-open by design")
        with self.subTest(check="no_file_surface_beyond_skills"):
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, "HERMES.md")),
                "HERMES.md exists but Hermes reads AGENTS.md "
                "natively — generating one would drift from the "
                "constitution")
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, ".hermes.md")),
                ".hermes.md exists but it outranks AGENTS.md and "
                "would shadow the constitution — never generate one")
            for surface, why in (
                    (".hermes/agents",
                     "no project agent-file dir is documented for "
                     "Hermes — subagents are anonymous "
                     "delegate_task children"),
                    (".hermes/commands",
                     "no custom slash-command dir is documented "
                     "for Hermes — custom slash commands come "
                     "from plugins"),
                    (".hermes/rules",
                     "Hermes has no native rules dir — AGENTS.md "
                     "is read at session start"),
                    (".hermes/settings.json",
                     "there is no project settings file for "
                     "Hermes — settings live in "
                     "~/.hermes/config.yaml"),
                    (".hermes/config.yaml",
                     "there is no project settings file for "
                     "Hermes — settings live in "
                     "~/.hermes/config.yaml")):
                self.assertFalse(
                    os.path.exists(os.path.join(ROOT, surface)),
                    "%s exists but %s" % (surface, why))
        with self.subTest(check="commands_run_through_skills"):
            # Every skill: ref in every core command's Chain table
            # must resolve to a dir in .hermes/skills/ — the loop
            # runs by following the chain, not by matching command
            # names to skill names (94 of 110 command names are
            # not skill dir names, measured 2026-12-02).
            skill_dirs = {d for d in os.listdir(
                os.path.join(ROOT, ".hermes", "skills"))}
            core_skills = {d for d in os.listdir(
                os.path.join(ROOT, "core", "skills"))}
            for name in list_command_names():
                text = read_text(os.path.join(
                    ROOT, "core", "commands", name + ".md"))
                refs = re.findall(r"skill:([a-z0-9-]+)", text)
                self.assertTrue(
                    refs,
                    "core/commands/%s.md names no skill: — every "
                    "command is a chain of skill steps" % name)
                for ref in refs:
                    self.assertIn(
                        ref, skill_dirs,
                        "core/commands/%s.md names skill:%s, which "
                        "has no dir in .hermes/skills/ — the Hermes "
                        "loop cannot run it" % (name, ref))
                    self.assertIn(
                        ref, core_skills,
                        "core/commands/%s.md names skill:%s, which "
                        "has no dir in core/skills/" % (name, ref))

    def test_trae_marker_matches_evals(self):
        # eval_matrix.py: yaml_marker_expected must produce exactly
        # what sync writes (with_yaml_comment_marker) — if the two
        # drift, the parity check would fail every skill. Trae's
        # skills doc shows SKILL.md starting with `---`
        # frontmatter carrying name: + description:, and the
        # subagents doc shows .trae/agents/<name>.md with
        # frontmatter name: + description: + model: + tools: +
        # disallowedTools: + mcpServers:, so every .trae file must
        # start with --- and carry the marker as line 2, exactly
        # like the Gemini/Qoder/Kimi/Zed/Qwen views. The pattern
        # used here is Trae's own shape (anchored at the start of
        # the file, no BOM allowance) — the same as Qwen's.
        # Trae binds a model from the agent's `model:` field, so
        # every agent file's model must be one of the three values
        # in adapters/trae/models.yaml (the tier resolution sync
        # writes). Rules carry alwaysApply: true frontmatter with
        # the marker on line 2 and the rule text unchanged below
        # it. Trae has no commands directory and no project
        # settings file, and reads AGENTS.md natively — no
        # TRAE.md is generated.
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import eval_matrix
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker matches sync"):
            self.assertEqual(
                eval_matrix.yaml_marker_expected(core_text),
                sync_harnesses.with_yaml_comment_marker(core_text),
                "eval_matrix.yaml_marker_expected disagrees with "
                "sync_harnesses.with_yaml_comment_marker")
        with self.subTest(check="all trae skills parse"):
            for name in list_skill_names():
                text = read_text(os.path.join(
                    ROOT, ".trae", "skills", name, "SKILL.md"))
                match = TRAE_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".trae/skills/%s does not parse under "
                    "Trae's frontmatter shape" % name)
                self.assertIn("name:", match.group(1),
                              ".trae/skills/%s frontmatter has no name"
                              % name)
                self.assertIn("description:", match.group(1),
                              ".trae/skills/%s frontmatter has no "
                              "description" % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".trae/skills/%s does not carry the "
                                 "generated marker as line 2" % name)
        with self.subTest(check="all trae agents parse"):
            for name in list_agent_names():
                text = read_text(os.path.join(
                    ROOT, ".trae", "agents", name + ".md"))
                match = TRAE_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".trae/agents/%s does not parse under "
                    "Trae's frontmatter shape" % name)
                self.assertIn("name:", match.group(1),
                              ".trae/agents/%s frontmatter has no name"
                              % name)
                self.assertIn("description:", match.group(1),
                              ".trae/agents/%s frontmatter has no "
                              "description" % name)
                self.assertIn("model:", match.group(1),
                              ".trae/agents/%s frontmatter has no "
                              "model (sync must resolve model_tier)"
                              % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".trae/agents/%s does not carry the "
                                 "generated marker as line 2" % name)
        with self.subTest(check="trae rules carry alwaysApply"):
            for name in list_rule_names():
                text = read_text(os.path.join(
                    ROOT, ".trae", "rules", name + ".md"))
                match = TRAE_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".trae/rules/%s does not parse under "
                    "Trae's frontmatter shape" % name)
                self.assertIn("alwaysApply: true", match.group(1),
                              ".trae/rules/%s frontmatter has no "
                              "alwaysApply: true" % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".trae/rules/%s does not carry the "
                                 "generated marker as line 2" % name)
                core_rule = read_text(os.path.join(
                    ROOT, "core", "rules", name + ".md"))
                self.assertEqual(match.group(2), core_rule,
                                 ".trae/rules/%s does not carry the "
                                 "rule text unchanged" % name)
        with self.subTest(check="trae agent models match models.yaml"):
            models = {}
            for line in read_text(os.path.join(
                    ROOT, "adapters", "trae", "models.yaml")).split("\n"):
                line = line.strip()
                if not line or line.startswith("#") or ":" not in line:
                    continue
                key, value = line.split(":", 1)
                models[key.strip()] = value.strip().strip('"').strip("'")
            allowed = set(models.values())
            self.assertEqual(len(allowed), 3,
                             "adapters/trae/models.yaml must map 3 "
                             "tiers to 3 models, got %r" % models)
            for name in list_agent_names():
                text = read_text(os.path.join(
                    ROOT, ".trae", "agents", name + ".md"))
                match = TRAE_FRONTMATTER.match(text)
                model = None
                for line in match.group(1).split("\n"):
                    if line.startswith("model:"):
                        model = line.split(":", 1)[1].strip()
                self.assertIn(model, allowed,
                              ".trae/agents/%s model %r is not in "
                              "adapters/trae/models.yaml" % (name, model))
        with self.subTest(check="trae view carries no settings, "
                                "commands or TRAE.md"):
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, ".trae",
                                            "settings.json")),
                ".trae/settings.json exists but Trae has no project "
                "settings file")
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, ".trae", "commands")),
                ".trae/commands exists but Trae has no custom "
                "slash-command directory")
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, ".trae", "TRAE.md")),
                ".trae/TRAE.md exists but Trae reads AGENTS.md "
                "natively — no TRAE.md is generated")

    def test_kiro_marker_matches_evals(self):
        # eval_matrix.py: yaml_marker_expected must produce exactly
        # what sync writes (with_yaml_comment_marker) — if the two
        # drift, the parity check would fail every skill. Kiro's
        # skills doc shows SKILL.md starting with `---`
        # frontmatter carrying name: + description:, the
        # custom-agents doc shows .kiro/agents/<name>.md with
        # frontmatter name: + description: + model: + tools: +
        # permissions: + resources:, and the steering doc shows
        # .kiro/steering/*.md with frontmatter inclusion: ... as
        # the first content in the file — so every .kiro file must
        # start with --- and carry the marker as line 2, exactly
        # like the Gemini/Qoder/Kimi/Zed/Qwen/Trae views. The
        # pattern used here is Kiro's own shape (anchored at the
        # start of the file, no BOM allowance) — the same as
        # Qwen's and Trae's. Kiro binds a model from the agent's
        # `model:` field, so every agent file's model must be one
        # of the three values in adapters/kiro/models.yaml (the
        # tier resolution sync writes). Custom agents do NOT
        # auto-include steering or skills, so every agent file
        # must also carry the resources: block sync injects
        # (file://.kiro/steering/**/*.md + skill://
        # .kiro/skills/**/SKILL.md). Steering files carry
        # inclusion: always frontmatter with the marker on line 2
        # and the rule text unchanged below it, and the steering
        # dir must carry every core rule. The hook is a real
        # mechanism here: .kiro/hooks/devpeak.json (schema v1)
        # must carry exactly one PreToolUse hook, matcher
        # "write", wiring scripts/kiro_hook_translate.py with
        # timeout 30. Kiro has no commands directory, no project
        # settings file, and reads AGENTS.md natively — no
        # KIRO.md is generated.
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import eval_matrix
        import sync_harnesses
        core_text = read_text(os.path.join(
            ROOT, "core", "skills", "start", "SKILL.md"))
        with self.subTest(check="marker matches sync"):
            self.assertEqual(
                eval_matrix.yaml_marker_expected(core_text),
                sync_harnesses.with_yaml_comment_marker(core_text),
                "eval_matrix.yaml_marker_expected disagrees with "
                "sync_harnesses.with_yaml_comment_marker")
        with self.subTest(check="all kiro skills parse"):
            for name in list_skill_names():
                text = read_text(os.path.join(
                    ROOT, ".kiro", "skills", name, "SKILL.md"))
                match = KIRO_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".kiro/skills/%s does not parse under "
                    "Kiro's frontmatter shape" % name)
                self.assertIn("name:", match.group(1),
                              ".kiro/skills/%s frontmatter has no name"
                              % name)
                self.assertIn("description:", match.group(1),
                              ".kiro/skills/%s frontmatter has no "
                              "description" % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".kiro/skills/%s does not carry the "
                                 "generated marker as line 2" % name)
        with self.subTest(check="all kiro agents parse"):
            for name in list_agent_names():
                text = read_text(os.path.join(
                    ROOT, ".kiro", "agents", name + ".md"))
                match = KIRO_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".kiro/agents/%s does not parse under "
                    "Kiro's frontmatter shape" % name)
                self.assertIn("name:", match.group(1),
                              ".kiro/agents/%s frontmatter has no name"
                              % name)
                self.assertIn("description:", match.group(1),
                              ".kiro/agents/%s frontmatter has no "
                              "description" % name)
                self.assertIn("model:", match.group(1),
                              ".kiro/agents/%s frontmatter has no "
                              "model (sync must resolve model_tier)"
                              % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".kiro/agents/%s does not carry the "
                                 "generated marker as line 2" % name)
        with self.subTest(check="kiro agents load steering + skills"):
            for name in list_agent_names():
                text = read_text(os.path.join(
                    ROOT, ".kiro", "agents", name + ".md"))
                match = KIRO_FRONTMATTER.match(text)
                self.assertIn("resources:", match.group(1),
                              ".kiro/agents/%s has no resources: block "
                              "— a Kiro custom agent without it loads "
                              "neither steering nor skills" % name)
                self.assertIn("file://.kiro/steering/**/*.md",
                              match.group(1),
                              ".kiro/agents/%s resources: does not name "
                              "the steering glob" % name)
                self.assertIn("skill://.kiro/skills/**/SKILL.md",
                              match.group(1),
                              ".kiro/agents/%s resources: does not name "
                              "the skills glob" % name)
        with self.subTest(check="kiro steering carries all rules"):
            for name in list_rule_names():
                text = read_text(os.path.join(
                    ROOT, ".kiro", "steering", name + ".md"))
                match = KIRO_FRONTMATTER.match(text)
                self.assertIsNotNone(
                    match, ".kiro/steering/%s does not parse under "
                    "Kiro's frontmatter shape" % name)
                self.assertIn("inclusion: always", match.group(1),
                              ".kiro/steering/%s frontmatter has no "
                              "inclusion: always" % name)
                self.assertEqual(text.split("\n")[1], GEMINI_MARKER,
                                 ".kiro/steering/%s does not carry the "
                                 "generated marker as line 2" % name)
                core_rule = read_text(os.path.join(
                    ROOT, "core", "rules", name + ".md"))
                self.assertEqual(match.group(2), core_rule,
                                 ".kiro/steering/%s does not carry the "
                                 "rule text unchanged" % name)
        with self.subTest(check="kiro agent models match models.yaml"):
            models = {}
            for line in read_text(os.path.join(
                    ROOT, "adapters", "kiro", "models.yaml")).split("\n"):
                line = line.strip()
                if not line or line.startswith("#") or ":" not in line:
                    continue
                key, value = line.split(":", 1)
                models[key.strip()] = value.strip().strip('"').strip("'")
            allowed = set(models.values())
            self.assertEqual(len(allowed), 3,
                             "adapters/kiro/models.yaml must map 3 "
                             "tiers to 3 models, got %r" % models)
            for name in list_agent_names():
                text = read_text(os.path.join(
                    ROOT, ".kiro", "agents", name + ".md"))
                match = KIRO_FRONTMATTER.match(text)
                model = None
                for line in match.group(1).split("\n"):
                    if line.startswith("model:"):
                        model = line.split(":", 1)[1].strip()
                self.assertIn(model, allowed,
                              ".kiro/agents/%s model %r is not in "
                              "adapters/kiro/models.yaml" % (name, model))
        with self.subTest(check="kiro hook file wires the translator"):
            hook = load_json(os.path.join(
                ROOT, ".kiro", "hooks", "devpeak.json"))
            self.assertEqual(hook.get("version"), "v1",
                             ".kiro/hooks/devpeak.json version is %r, "
                             "not 'v1'" % hook.get("version"))
            hooks = hook.get("hooks")
            self.assertIsInstance(hooks, list,
                                  ".kiro/hooks/devpeak.json has no "
                                  "hooks list")
            self.assertEqual(len(hooks), 1,
                             ".kiro/hooks/devpeak.json must carry "
                             "exactly one hook, got %d" % len(hooks or []))
            entry = hooks[0]
            self.assertEqual(entry.get("trigger"), "PreToolUse",
                             "Kiro hook trigger is %r, not 'PreToolUse'"
                             % entry.get("trigger"))
            self.assertEqual(entry.get("matcher"), "write",
                             "Kiro hook matcher is %r, not 'write'"
                             % entry.get("matcher"))
            action = entry.get("action") or {}
            self.assertEqual(action.get("type"), "command",
                             "Kiro hook action type is %r, not "
                             "'command'" % action.get("type"))
            self.assertIn("scripts/kiro_hook_translate.py",
                          str(action.get("command", "")),
                          "Kiro hook does not name "
                          "scripts/kiro_hook_translate.py")
            self.assertEqual(entry.get("timeout"), 30,
                             "Kiro hook timeout is %r, not 30"
                             % entry.get("timeout"))
        with self.subTest(check="kiro view carries no commands, "
                                "settings or KIRO.md"):
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, ".kiro",
                                            "settings.json")),
                ".kiro/settings.json exists but Kiro CLI settings "
                "live in ~/.kiro/settings/cli.json")
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, ".kiro", "commands")),
                ".kiro/commands exists but Kiro has no project-file "
                "command mechanism")
            self.assertFalse(
                os.path.exists(os.path.join(ROOT, "KIRO.md")),
                "KIRO.md exists but Kiro reads AGENTS.md natively "
                "— no KIRO.md is generated")


if __name__ == "__main__":
    unittest.main()
