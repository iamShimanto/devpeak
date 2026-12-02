#!/usr/bin/env python3
"""Sync DevPeak core content into every harness view.

Reads:
  core/agents/*.md            one file per agent; frontmatter names only a
                              model_tier (strong / default / fast)
  core/skills/*/SKILL.md      copied unchanged into each harness view
  core/rules/*.md             copied into the shared .agents view
  core/commands/*.md          one file per slash command; copied unchanged
                              into each harness view, listed in the plugin
                              manifest and in the generated indexes
  adapters/*/adapter.yaml     per-harness folder mapping (informational)
  adapters/*/models.yaml      model_tier -> harness model name
  adapters/claude/CLAUDE.md.tmpl
                              template for the generated root CLAUDE.md
  adapters/claude/hooks-settings.json.tmpl
                              template for the generated .claude/settings.json
  adapters/antigravity/hooks.json.tmpl
                              template for the generated .agents/hooks.json
  adapters/codex/plugin.json.tmpl
                              template for the generated .codex-plugin/plugin.json
  adapters/gemini/GEMINI.md.tmpl
                              template for the generated root GEMINI.md
  adapters/gemini/hooks-settings.json.tmpl
                              template for the generated .gemini/settings.json
  adapters/qoder/hooks-settings.json.tmpl
                              template for the generated .qoder/settings.json
  adapters/kimi/hooks-config.toml.tmpl
                              snippet for the user's ~/.kimi-code/config.toml
                              (Kimi Code has no project-level hook file)
  adapters/zed/settings.json.tmpl
                              template for the generated .zed/settings.json
                              (agent.default_model only — Zed has no hook
                              mechanism; the hook runs as a git
                              pre-commit check)
  adapters/vscode/hooks.json.tmpl
                              template for the generated
                              .github/hooks/devpeak.json
  adapters/qwen/hooks-settings.json.tmpl
                              template for the generated .qwen/settings.json
  adapters/trae/models.yaml  Trae model names by tier (checked 2026-12-02
                              from the subagents doc's model table)
  adapters/trae/adapter.yaml Trae adapter notes (docs links, no commands
                              dir, no settings file, hook = pre-commit)
  adapters/kiro/models.yaml  Kiro model names by tier (checked 2026-12-02
                              from kiro.dev/docs/models/)
  adapters/kiro/adapter.yaml Kiro adapter notes (docs links, no commands
                              dir, no settings file, hook = .kiro/hooks/)
  adapters/kiro/hooks.json.tmpl
                              template for the generated
                              .kiro/hooks/devpeak.json

Writes (all generated -- never hand-edit; each carries a DO NOT EDIT header):
  .claude/skills/<name>/SKILL.md
  .claude/agents/<name>.md    frontmatter model_tier replaced by the
                              resolved Claude model from adapters/claude/models.yaml
  .claude/commands/<name>.md  copied unchanged from core/commands/
  .claude/settings.json        hooks wired to core/hooks/studio-check.py
  .agents/skills/<name>/SKILL.md
  .agents/agents/<name>.md    strong tier -> model: pro, others -> model: inherit
  .agents/rules/*.md
  .agents/commands/<name>.md  copied unchanged from core/commands/
  .agents/hooks.json           {"devpeak": {enabled, PreToolUse write/edit
                              -> studio-check.py}} (Antigravity shape)
  .codex-plugin/plugin.json    name devpeak, skills + agents + commands lists from core
  .gemini/skills/<name>/SKILL.md
                              core file verbatim except the generated
                              marker, which lives as a YAML comment
                              inside the frontmatter: Gemini CLI parses
                              SKILL.md frontmatter with a regex anchored
                              at the start of the file, so the shared
                              .agents/skills/ copy (leading HTML comment)
                              would be silently undiscovered there.
  .gemini/agents/<name>.md    same marker rule (the agent parser uses
                              the same anchored regex), frontmatter
                              model_tier replaced by the resolved Gemini
                              model from adapters/gemini/models.yaml
  .gemini/commands/<name>.toml
                              one TOML per command (prompt + description);
                              the prompt tells the model to read the
                              canonical .agents/commands/<name>.md and
                              run it — the words stay in core/
  .gemini/settings.json        hooks wired to core/hooks/studio-check.py
                              --json-hook on BeforeTool write_file/replace
  GEMINI.md                    Gemini CLI view; AGENTS.md is the source of truth
  .qoder/skills/<name>/SKILL.md
                              same marker rule as .gemini/: Qoder CLI
                              does not parse frontmatter past a leading
                              HTML comment either (verified 2026-12-01
                              with the installed CLI 1.1.103 — a skill
                              with the HTML header is discovered with
                              the comment as its description, and an
                              agent file with it fails to load).
  .qoder/agents/<name>.md     same marker rule, frontmatter model_tier
                              replaced by the resolved Qoder model from
                              adapters/qoder/models.yaml
  .qoder/commands/<name>.md   core command file with the marker as a
                              YAML comment inside the frontmatter — the
                              words stay in core/
  .qoder/rules/*.md           copied unchanged from core/rules/
  .qoder/settings.json         hooks wired to core/hooks/studio-check.py
                              --qoder-hook on PreToolUse Write/Edit
  .kimi-code/skills/<name>/SKILL.md
                              same marker rule as .gemini/ and .qoder/:
                              Kimi Code's frontmatter parsing against
                              a leading HTML comment is unverified (no
                              CLI on this machine), so the copies carry
                              the marker as a YAML comment inside the
                              frontmatter, like the other two.
  .kimi-code/agents/<name>.md  same marker rule, frontmatter model_tier
                              replaced by the resolved Kimi model from
                              adapters/kimi/models.yaml (Kimi ignores
                              unknown frontmatter fields, so `model:`
                              does not bind a model there — the model
                              comes from config.toml default_model)
  .kimi-code/rules/*.md        copied unchanged from core/rules/
  (no .kimi-code/commands/ — Kimi Code has no custom slash-command
  directory; skills take on the command role. No
  .kimi-code/settings.json either — Kimi Code has no project-level
  hook file; the hook ships as adapters/kimi/hooks-config.toml.tmpl,
  a snippet for the user's ~/.kimi-code/config.toml)
  .zed/skills/<name>/SKILL.md
                              same marker rule as .gemini/, .qoder/ and
                              .kimi-code/: Zed's own loader
                              (crates/agent_skills/agent_skills.rs,
                              extract_frontmatter) requires the file to
                              start with `---`, so the shared
                              .agents/skills/ copies (leading HTML
                              header) are rejected outright — proved
                              2026-12-01 from Zed's own source, not
                              assumed (see adapters/zed/adapter.yaml).
  .zed/settings.json          agent.default_model only (provider zed.dev,
                              model from adapters/zed/models.yaml
                              default tier) — no hook or MCP entry; Zed
                              has no hook mechanism, so the secret-scan
                              hook runs as a git pre-commit check.
  (no .zed/agents/, .zed/commands/ or .zed/rules/ — Zed has none of
  those mechanisms; skills ARE the slash commands, and Zed reads
  AGENTS.md natively)
  .qwen/skills/<name>/SKILL.md
                              same marker rule as .gemini/, .qoder/ and
                              .kimi-code/: Qwen Code parses frontmatter
                              with a regex anchored at the start of the
                              file (proved from its own source, HEAD
                              0155cf6e), so the shared .agents/ copy
                              (leading HTML comment) would be silently
                              undiscovered there.
  .qwen/agents/<name>.md      same marker rule, frontmatter model_tier
                              replaced by the resolved Qwen model from
                              adapters/qwen/models.yaml (Qwen BINDS a
                              model from the agent's `model:` field,
                              unlike Kimi — see adapters/qwen/adapter.yaml)
  .qwen/commands/<name>.md    core command file with the marker as a
                              YAML comment inside the frontmatter —
                              Markdown, not TOML (TOML deprecated)
  .qwen/rules/*.md            copied unchanged from core/rules/
  .qwen/settings.json         hooks wired to core/hooks/studio-check.py
                              --qoder-hook on PreToolUse
                              write_file|edit|replace; context
                              ["QWEN.md", "AGENTS.md"]; model from
                              adapters/qwen/models.yaml (default tier)
  .trae/skills/<name>/SKILL.md
                              same marker rule as .gemini/, .qoder/,
                              .kimi-code/, .zed/ and .qwen/: Trae's
                              skills doc shows SKILL.md starting with
                              `---` frontmatter carrying name: +
                              description:, so the shared .agents/
                              copy (leading HTML comment) would fail
                              the frontmatter parse.
  .trae/agents/<name>.md     same marker rule, frontmatter model_tier
                              replaced by the resolved Trae model from
                              adapters/trae/models.yaml (Trae BINDS a
                              model from the agent's `model:` field,
                              unlike Kimi — see adapters/trae/adapter.yaml;
                              needs the Beta "Enable Subagents
                              Directory" toggle)
  .trae/rules/*.md            frontmatter alwaysApply: true + the
                              generated marker on line 2; the rule text
                              itself is unchanged
  (no .trae/commands/ — Trae commands are IDE-managed in
  Settings > Commands, not project files; no .trae/settings.json
  either — Trae has no project settings file, so the hook runs as
  a git pre-commit check. Trae reads AGENTS.md natively, so there
  is no TRAE.md)
  .kiro/skills/<name>/SKILL.md
                              same marker rule as .gemini/, .qoder/,
                              .kimi-code/, .zed/, .qwen/ and .trae/:
                              Kiro's skills doc shows SKILL.md
                              starting with `---` frontmatter
                              carrying name: + description:, so the
                              shared .agents/ copy (leading HTML
                              comment) would fail the frontmatter
                              parse. Kiro CLI 3.7.1+ also reads
                              .agents/skills/, but .kiro/skills/
                              wins on clash.
  .kiro/agents/<name>.md     same marker rule, frontmatter model_tier
                              replaced by the resolved Kiro model from
                              adapters/kiro/models.yaml (Kiro BINDS a
                              model from the agent's `model:` field,
                              like Qwen and Trae — see
                              adapters/kiro/adapter.yaml) AND a
                              resources: block injected after the
                              model: line (file://
                              .kiro/steering/**/*.md + skill://
                              .kiro/skills/**/SKILL.md), because
                              custom agents otherwise load neither
                              steering nor skills; resources cap
                              32 files / 100,000 characters
  .kiro/steering/*.md         frontmatter inclusion: always + the
                              generated marker on line 2; the rule
                              text itself is unchanged (Kiro steering
                              frontmatter must be the first content
                              in the file)
  .kiro/hooks/devpeak.json    one PreToolUse hook, matcher "write",
                              command scripts/kiro_hook_translate.py,
                              timeout 30 s — the translator maps
                              Kiro's fs_write / fs_append / str_replace
                              onto the studio-check --qoder-hook
                              event and passes the exit code through
                              (exit 2 blocks)
  (no .kiro/commands/ — Kiro has no project-file command
  mechanism; the `/` menu pulls from steering, agents and skills
  — skills ARE the slash commands. No .kiro/settings.json either
  — Kiro CLI settings live in ~/.kiro/settings/cli.json. No
  KIRO.md — Kiro reads AGENTS.md natively, so there is none.
  No .kiro/specs/ — Kiro specs are a different thing from the
  DevPeak /spec command)
  AGENTS.md                    shared constitution; also the Qoder,
                              Kimi, Zed, VS Code / Copilot, Qwen Code,
                              Trae and Kiro main file (all seven read
                              it natively)
  core/commands/INDEX.md       grouped index of all commands, from core/
  docs/COMMANDS.md             one-page quick reference: all commands, one line each
  AGENTS.md                    shared constitution, rosters from core
  CLAUDE.md                    Claude view; AGENTS.md is the source of truth

Usage:
  python3 scripts/sync_harnesses.py        (run from the repo root)

Stdlib only. Idempotent: running it twice produces zero diff. Files that
disappear from core/ are pruned from the generated views, so a rename
never leaves a stale copy behind.

Empty core: if core/agents, core/skills and core/rules are all empty or
missing (other contributors still landing content), the harness view files
are still written, but AGENTS.md and CLAUDE.md are left untouched, so the
hand-written MVP initial versions survive. Re-run sync once core lands;
the rosters are then regenerated from core. The hook wiring still
references core/hooks/studio-check.py by path even if that file does not
exist yet.
"""

import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GENERATED_MD = "<!-- DO NOT EDIT — generated by scripts/sync_harnesses.py from core/ -->"
GENERATED_JSON = "DO NOT EDIT — generated by scripts/sync_harnesses.py from core/"
# The generated marker for Gemini CLI, Qoder CLI, Kimi Code CLI, Zed,
# VS Code / Copilot, Qwen Code CLI, Trae and Kiro files. All eight parse
# SKILL.md and agent frontmatter with the frontmatter anchored at the
# start of the file (Gemini CLI: a regex; Qoder CLI: verified 2026-12-01
# with the installed 1.1.103 — a leading HTML comment makes the
# frontmatter unparsed; Kimi Code: unverified, no CLI on this machine —
# the same treatment is used until it can be checked; Zed: proved
# 2026-12-01 from its own source — extract_frontmatter requires the
# file to start with `---`; VS Code: unverified, no CLI on this machine
# — the same treatment is used until it can be checked; Qwen Code:
# proved 2026-12-01 from its own source — parseSkillContent requires
# the file to start with `---`; Trae: the skills doc shows SKILL.md
# starting with `---` frontmatter; Kiro: the skills doc shows SKILL.md
# starting with `---` frontmatter carrying name: + description:),
# so these files cannot carry the
# HTML header above — they would be silently undiscovered (skills)
# or fail to load (agents).
# The marker lives as a YAML comment inside the frontmatter instead:
# the file still starts with `---`, YAML ignores comments, and the
# marker stays inside the first five lines, which is what the hook's
# generated-file check reads.
# run_evals.py's parity check must use this same line (see
# eval_matrix.py: yaml_marker_expected).
GENERATED_YAML_COMMENT = ("# DO NOT EDIT — generated by "
                          "scripts/sync_harnesses.py from core/")
HOOK_COMMAND = "python3 core/hooks/studio-check.py"

CORE_AGENTS = os.path.join(ROOT, "core", "agents")
CORE_SKILLS = os.path.join(ROOT, "core", "skills")
CORE_RULES = os.path.join(ROOT, "core", "rules")
CORE_COMMANDS = os.path.join(ROOT, "core", "commands")
CORE_HOOK = os.path.join(ROOT, "core", "hooks", "studio-check.py")
ADAPTERS = os.path.join(ROOT, "adapters")

COMMAND_GROUPS = [
    ("start-plan", "Start + plan"),
    ("build", "Build"),
    ("quality", "Quality"),
    ("security", "Security"),
    ("ship", "Ship"),
    ("memory-docs", "Memory + docs"),
    ("team", "Team"),
]


# ---------------------------------------------------------------- helpers

def read_text(path):
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def write_text(path, content):
    """Write only when the content changed, so a re-run is a no-op."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if os.path.exists(path) and read_text(path) == content:
        return False
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)
    return True


def write_json(path, data):
    return write_text(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def with_generated_key(data):
    """Put the DO NOT EDIT marker first in a generated JSON file."""
    marked = {"$generated": GENERATED_JSON}
    marked.update(data)
    return marked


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


def load_simple_yaml(path):
    """Parse a flat `key: value` YAML file; comments and blanks ignored."""
    data = {}
    if not os.path.exists(path):
        return data
    for line in read_text(path).splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def load_json_template(path, fallback):
    """Load a JSON template file; fall back to a built-in default."""
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as handle:
                return json.load(handle)
        except ValueError as exc:
            print("sync: WARNING — %s is not valid JSON (%s); using built-in default"
                  % (path, exc))
    else:
        print("sync: WARNING — template %s missing; using built-in default" % path)
    return fallback


# ---------------------------------------------------------------- core reads

def list_agents():
    agents = []
    if not os.path.isdir(CORE_AGENTS):
        return agents
    for name in sorted(os.listdir(CORE_AGENTS)):
        if not name.endswith(".md") or name == "INDEX.md":
            continue
        path = os.path.join(CORE_AGENTS, name)
        text = read_text(path)
        fm, _body = parse_frontmatter(text)
        agents.append({
            "file": name,
            "stem": name[:-3],
            "name": fm.get("name", name[:-3]),
            "description": fm.get("description", ""),
            "tier": fm.get("model_tier", ""),
            "text": text,
        })
    return agents


def list_skills():
    skills = []
    if not os.path.isdir(CORE_SKILLS):
        return skills
    for name in sorted(os.listdir(CORE_SKILLS)):
        path = os.path.join(CORE_SKILLS, name, "SKILL.md")
        if not os.path.isfile(path):
            continue
        text = read_text(path)
        fm, _body = parse_frontmatter(text)
        skills.append({
            "name": name,
            "description": fm.get("description", ""),
            "text": text,
        })
    return skills


def list_rules():
    rules = []
    if not os.path.isdir(CORE_RULES):
        return rules
    for name in sorted(os.listdir(CORE_RULES)):
        if not name.endswith(".md"):
            continue
        path = os.path.join(CORE_RULES, name)
        text = read_text(path)
        title = name[:-3]
        for line in text.splitlines():
            if line.startswith("# "):
                title = line[2:].strip()
                break
        rules.append({"file": name, "stem": name[:-3], "title": title, "text": text})
    return rules


def list_commands():
    commands = []
    if not os.path.isdir(CORE_COMMANDS):
        return commands
    for name in sorted(os.listdir(CORE_COMMANDS)):
        if not name.endswith(".md") or name == "INDEX.md":
            continue
        path = os.path.join(CORE_COMMANDS, name)
        text = read_text(path)
        fm, _body = parse_frontmatter(text)
        commands.append({
            "file": name,
            "stem": name[:-3],
            "name": fm.get("name", name[:-3]),
            "description": fm.get("description", ""),
            "group": fm.get("group", ""),
            "text": text,
        })
    return commands


def grouped_command_bullets(commands):
    """Commands grouped by plan group, as Markdown sections."""
    parts = []
    for group, title in COMMAND_GROUPS:
        members = [c for c in commands if c["group"] == group]
        if not members:
            continue
        parts.append("### %s (%d)\n\n%s" % (
            title, len(members),
            roster_bullets([(c["name"], c["description"]) for c in members])))
    return "\n\n".join(parts)


def build_commands_index(commands):
    """core/commands/INDEX.md: grouped index, generated from core/."""
    lines = [GENERATED_MD,
             "# Command index",
             "",
             "All %d slash commands, grouped by plan group. Generated from "
             "core/commands/ by scripts/sync_harnesses.py — never edit by "
             "hand." % len(commands),
             ""]
    for group, title in COMMAND_GROUPS:
        members = [c for c in commands if c["group"] == group]
        if not members:
            continue
        lines.append("## %s (%d)" % (title, len(members)))
        lines.append("")
        for c in members:
            lines.append("- **%s** — %s" % (c["name"], c["description"]))
        lines.append("")
    return "\n".join(lines)


def build_commands_quick_ref(commands):
    """docs/COMMANDS.md: one-page quick reference, one line per command."""
    lines = [GENERATED_MD,
             "# Commands — quick reference",
             "",
             "All %d DevPeak slash commands, one line each. Commands are "
             "how a user drives the studio on purpose: each one chains "
             "named agents and skills into one run, and prints what "
             "\"done\" looks like at the end — no silent runs. The files "
             "live in `core/commands/`; this page is generated from them "
             "by scripts/sync_harnesses.py." % len(commands),
             ""]
    for group, title in COMMAND_GROUPS:
        members = [c for c in commands if c["group"] == group]
        if not members:
            continue
        lines.append("## %s (%d)" % (title, len(members)))
        lines.append("")
        for c in members:
            lines.append("- `/%s` — %s" % (c["name"], c["description"]))
        lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------- transforms

def with_yaml_comment_marker(text):
    """Insert the generated marker as a YAML comment after the opening
    `---` line of a core file, for Gemini CLI, Qoder CLI, Kimi Code
    CLI, Zed, VS Code / Copilot, Qwen Code CLI, Trae and Kiro views. See
    GENERATED_YAML_COMMENT: the file must still start with `---`."""
    lines = text.split("\n")
    if lines and lines[0].strip() == "---":
        lines.insert(1, GENERATED_YAML_COMMENT)
        return "\n".join(lines)
    return GENERATED_YAML_COMMENT + "\n" + text


def with_gemini_marker(text):
    """Backwards-compatible alias: the Gemini view was the first to
    need the YAML-comment marker; Qoder, Kimi Code, Zed, VS Code /
    Copilot, Qwen Code, Trae and Kiro need the same one."""
    return with_yaml_comment_marker(text)


def replace_model_tier(text, model):
    """Replace the `model_tier:` line in frontmatter with `model: <model>`."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return text
    for i in range(1, len(lines)):
        stripped = lines[i].strip()
        if stripped == "---":
            break
        if re.match(r"model_tier\s*:", stripped):
            lines[i] = "model: " + model
            break
    return "\n".join(lines)


def add_kiro_resources(text):
    """Insert the Kiro agent `resources:` block after the `model:` line.

    Kiro custom agents do NOT auto-include steering files or skills
    (kiro.dev/docs/custom-agents/) — a generated agent with no
    resources: would run with neither the studio's rules nor its
    skills. The block names the exact URIs from Kiro's own agent
    docs: file://.kiro/steering/**/*.md for the rules and skill://
    .kiro/skills/**/SKILL.md for the skills. Known limit: Kiro
    stops loading resources at 32 files / 100,000 characters — with
    35 steering files the glob may stop short; the exact runtime
    cutoff is unverified here (see adapters/kiro/adapter.yaml).
    Inserted after model: so the frontmatter keeps its order
    (name, description, model, resources); a file with no model:
    line is left untouched."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return text
    for i in range(1, len(lines)):
        stripped = lines[i].strip()
        if stripped == "---":
            break
        if re.match(r"model\s*:", stripped):
            insert = ["resources:",
                      "  - file://.kiro/steering/**/*.md",
                      "  - skill://.kiro/skills/**/SKILL.md"]
            lines[i + 1:i + 1] = insert
            break
    return "\n".join(lines)


def prune_dir(base, expected):
    """Delete generated entries under base/ that are not in expected.

    expected holds directory names (for skills) or file names (for agents
    and rules). Anything else is a stale copy from a rename or removal.
    """
    if not os.path.isdir(base):
        return []
    removed = []
    for entry in sorted(os.listdir(base)):
        if entry not in expected:
            path = os.path.join(base, entry)
            if os.path.isdir(path):
                shutil.rmtree(path)
            else:
                os.remove(path)
            removed.append(path)
    return removed


# ---------------------------------------------------------------- AGENTS.md

AGENTS_TEMPLATE = """# DevPeak — shared constitution

DevPeak is an open-source AI development studio. One shared core of agents,
skills, rules and templates is written once in `core/` and shipped, through
thin adapters, to Claude Code, Codex, Google Antigravity, Gemini CLI, Qoder, Kimi Code, Zed,
VS Code / Copilot, Qwen Code, Trae, Kiro, Cursor and OpenCode. This file is the constitution every harness reads. It is generated
from `core/` by `scripts/sync_harnesses.py` — never edit it by hand; change
`core/` and re-run sync.

## What DevPeak is

- Coding and development first — not a game studio, not a content studio.
- Worldwide target, English only in v1.
- The core is harness-neutral: no harness model names anywhere in `core/`.
  Agents name only a `model_tier` (`strong`, `default` or `fast`); each
  adapter translates the tier into that harness's model names.

## Coordination flow

Work flows down the chain and results flow back up. Each agent has one job.

studio-director -> producer -> technical-director -> leads -> specialists -> code-reviewer -> quality-director -> release

1. **studio-director** owns the studio: takes the goal, picks the crew and the plan, and hands the goal to the producer.
2. **producer** turns a goal in plain language into a brief, milestones and a task list.
3. **technical-director** owns the architecture and turns the brief into a spec, data model and API contract.
4. **leads** split the work across specialists, who build it task by task — routes, services, pages, tests — one module at a time.
5. **code-reviewer** reviews every change before it merges: correctness, security basics, readability, test coverage.
6. **quality-director** makes the final shippable-or-not call: tests, reviews, evals and golden runs weighed together.
7. **release** prepares the changelog, version and deploy checklist, and ships.

No agent talks to everyone; each tier has one job, so a broken step is easy to find.

## Model tiers

| Tier | Used by | Why |
| --- | --- | --- |
| `strong` | Directors, architect, security lead, code reviewer | Judgement calls where a mistake is expensive |
| `default` | Leads and most specialists | The harness's standard model |
| `fast` | Docs, changelog, formatting, scaffolding | High-volume, low-risk output |

Core files name only the tier. The adapter for each harness owns the actual model names.

## Collaboration protocol

- **Ask before writing.** Confirm the goal, stack and constraints before producing code or docs.
- **Show drafts.** Share a plan or a draft before a long build; do not surprise the user with a finished artefact they never saw coming.
- **No commits without instruction.** Never commit, push or deploy unless the user explicitly asks for it.
- **One job per agent.** If a task needs another agent's job, hand it over in the handoff format — do not copy its steps.
- **Follow the rules.** The rules in `core/rules/` are always on; no agent may override them.
- **Never commit secrets.** If a secret appears in a new file, block the write and say so — never print the secret back.
- **Keep docs in sync.** If code changes, the README and docs change in the same step.

## Agents

{{AGENTS}}

## Skills

{{SKILLS}}

## Rules

{{RULES}}

## Commands

{{COMMANDS}}

## Changing this file

Edit `core/agents/`, `core/skills/` or `core/rules/`, then run:

    python3 scripts/sync_harnesses.py

and commit the regenerated views together with the core change.
"""


def roster_bullets(items):
    if not items:
        return "- _None yet — add content under core/ and re-run sync._"
    return "\n".join(
        "- **%s** — %s" % (name, desc or "_no description yet_")
        for name, desc in items
    )


def build_agents_md(agents, skills, rules, commands):
    text = AGENTS_TEMPLATE
    text = text.replace(
        "{{AGENTS}}",
        roster_bullets([(a["name"], a["description"]) for a in agents]),
    )
    text = text.replace(
        "{{SKILLS}}",
        roster_bullets([(s["name"], s["description"]) for s in skills]),
    )
    text = text.replace(
        "{{RULES}}",
        roster_bullets([(r["stem"], r["title"]) for r in rules]),
    )
    text = text.replace(
        "{{COMMANDS}}",
        grouped_command_bullets(commands) if commands
        else "- _None yet — add content under core/commands/ and re-run sync._",
    )
    return GENERATED_MD + "\n" + text


GEMINI_FALLBACK = """# GEMINI.md — Gemini CLI view

DevPeak is an open-source AI development studio: one shared core of agents,
skills, rules and templates, shipped to Claude Code, Codex, Google
Antigravity, Gemini CLI, Qoder, Kimi Code, Zed, VS Code / Copilot, Qwen Code, Trae, Kiro, Cursor and OpenCode through thin adapters.

## Source of truth

`AGENTS.md` in the repo root is the shared constitution for every harness.
It is generated from `core/` by `scripts/sync_harnesses.py`. Read it first
and treat it as the source of truth; this file is only the Gemini CLI view
of the same studio.

## Agents

{{AGENTS_LIST}}

## Skills

{{SKILLS_LIST}}

## Rules

{{RULES_LIST}}

## Commands

{{COMMANDS_LIST}}

## Collaboration protocol

Ask before writing, show drafts, no commits without instruction, one job per
agent, follow the rules in `core/rules/`, and never commit secrets. The full
protocol lives in `AGENTS.md`.
"""


def build_gemini_md(agents, skills, rules, commands):
    tmpl_path = os.path.join(ADAPTERS, "gemini", "GEMINI.md.tmpl")
    if os.path.exists(tmpl_path):
        template = read_text(tmpl_path)
    else:
        print("sync: WARNING — %s missing; using built-in GEMINI.md template"
              % tmpl_path)
        template = GEMINI_FALLBACK
    text = template
    text = text.replace(
        "{{AGENTS_LIST}}",
        roster_bullets([(a["name"], a["description"]) for a in agents]),
    )
    text = text.replace(
        "{{SKILLS_LIST}}",
        roster_bullets([(s["name"], s["description"]) for s in skills]),
    )
    text = text.replace(
        "{{RULES_LIST}}",
        roster_bullets([(r["stem"], r["title"]) for r in rules]),
    )
    text = text.replace(
        "{{COMMANDS_LIST}}",
        grouped_command_bullets(commands) if commands
        else "- _None yet — add content under core/commands/ and re-run sync._",
    )
    return GENERATED_MD + "\n" + text


def build_gemini_command_toml(command):
    """One .gemini/commands/<name>.toml for a core command.

    Gemini CLI custom commands are TOML (prompt + description) — the
    command's words live in core/commands/<name>.md and are never
    duplicated into TOML. The prompt tells the model to read that
    file and run it step by step; {{args}} carries the user's
    arguments. Values are JSON-encoded: a JSON double-quoted string
    is a valid TOML basic string, so the escaping is exact.
    """
    name = command["name"]
    description = command["description"] or name
    prompt = ("Follow the DevPeak command /%s (%s). Read the canonical "
              "command definition at .agents/commands/%s in this project "
              "and run it step by step, in order, exactly as written — "
              "that file is the definition; this prompt is only the "
              "trigger. Arguments from the user follow: {{args}}"
              % (name, description, command["file"]))
    lines = [
        "# DO NOT EDIT — generated by scripts/sync_harnesses.py "
        "from core/commands/%s" % command["file"],
        "description = %s" % json.dumps(description),
        "prompt = %s" % json.dumps(prompt),
        "",
    ]
    return "\n".join(lines)


def build_vscode_prompt(command):
    """One .github/prompts/<name>.prompt.md for a core command.

    VS Code prompt files carry frontmatter (agent + description)
    and a body. The command's words live in
    core/commands/<name>.md and are never duplicated into the
    prompt file: the body tells the model to read that file and run
    it step by step. The description is JSON-encoded: a JSON
    double-quoted string is a valid YAML double-quoted string, so
    the escaping is exact (the strict-YAML bug the 2026-12-01
    golden run caught — unquoted ': ' in a value — cannot recur
    here). The generated marker sits on line 2, inside the
    frontmatter, like the skill and agent copies.
    """
    name = command["name"]
    description = command["description"] or name
    body = ("Follow the DevPeak command /%s (%s). Read the canonical "
            "command definition at .agents/commands/%s in this project "
            "and run it step by step, in order, exactly as written — "
            "that file is the definition; this prompt is only the "
            "trigger. Arguments from the user follow in the message "
            "that invoked this prompt."
            % (name, description, command["file"]))
    lines = [
        "---",
        GENERATED_YAML_COMMENT,
        "agent: agent",
        "description: %s" % json.dumps(description),
        "---",
        "",
        body,
        "",
    ]
    return "\n".join(lines)


def build_vscode_instruction(rule):
    """One .github/instructions/<name>.instructions.md for a core rule.

    Copilot targeted instructions carry frontmatter with applyTo
    (repo-wide rules use '**'); the rule text itself is unchanged
    below the frontmatter. Rules are plain Markdown with no
    frontmatter of their own, so the frontmatter is built here and
    the generated marker inserted on line 2 by
    with_yaml_comment_marker, like every other VS Code file.
    """
    text = "---\napplyTo: '**'\n---\n" + rule["text"]
    return with_yaml_comment_marker(text)


def build_trae_rule(rule):
    """One .trae/rules/<name>.md for a core rule.

    Trae rules carry frontmatter with alwaysApply (the rules doc:
    frontmatter alwaysApply / description / globs, 4 application
    modes; the studio's rules are always on, so alwaysApply: true
    on every rule). Rules are plain Markdown with no frontmatter
    of their own, so the frontmatter is built here and the
    generated marker inserted on line 2 by
    with_yaml_comment_marker, like the skill and agent copies.
    The rule text itself is unchanged below the frontmatter.
    """
    text = "---\nalwaysApply: true\n---\n" + rule["text"]
    return with_yaml_comment_marker(text)


def build_kiro_rule(rule):
    """One .kiro/steering/<name>.md for a core rule.

    Kiro steering files carry frontmatter with inclusion (the
    steering doc: four modes — always, fileMatch +
    fileMatchPattern, manual, auto + name + description; the
    frontmatter must be the FIRST content in the file, and a file
    with no frontmatter defaults to always). The studio's rules
    are always on, so inclusion: always on every rule. Rules are
    plain Markdown with no frontmatter of their own, so the
    frontmatter is built here and the generated marker inserted on
    line 2 by with_yaml_comment_marker, like the skill and agent
    copies. The rule text itself is unchanged below the
    frontmatter. Note: steering is NOT auto-included in Kiro
    custom agents — the agents carry an explicit resources: block
    (add_kiro_resources) so they still see these files.
    """
    text = "---\ninclusion: always\n---\n" + rule["text"]
    return with_yaml_comment_marker(text)


CLAUDE_FALLBACK = """# CLAUDE.md — Claude Code view

DevPeak is an open-source AI development studio: one shared core of agents,
skills, rules and templates, shipped to Claude Code, Codex, Google
Antigravity, Gemini CLI, Qoder, Kimi Code, Zed, VS Code / Copilot, Qwen Code, Trae, Kiro, Cursor and OpenCode through thin adapters.

## Source of truth

`AGENTS.md` in the repo root is the shared constitution for every harness.
It is generated from `core/` by `scripts/sync_harnesses.py`. Read it first
and treat it as the source of truth; this file is only the Claude Code view
of the same studio.

## Agents

{{AGENTS_LIST}}

## Skills

{{SKILLS_LIST}}

## Rules

{{RULES_LIST}}

## Commands

{{COMMANDS_LIST}}

## Collaboration protocol

Ask before writing, show drafts, no commits without instruction, one job per
agent, follow the rules in `core/rules/`, and never commit secrets. The full
protocol lives in `AGENTS.md`.
"""


def build_claude_md(agents, skills, rules, commands):
    tmpl_path = os.path.join(ADAPTERS, "claude", "CLAUDE.md.tmpl")
    if os.path.exists(tmpl_path):
        template = read_text(tmpl_path)
    else:
        print("sync: WARNING — %s missing; using built-in CLAUDE.md template"
              % tmpl_path)
        template = CLAUDE_FALLBACK
    text = template
    text = text.replace(
        "{{AGENTS_LIST}}",
        roster_bullets([(a["name"], a["description"]) for a in agents]),
    )
    text = text.replace(
        "{{SKILLS_LIST}}",
        roster_bullets([(s["name"], s["description"]) for s in skills]),
    )
    text = text.replace(
        "{{RULES_LIST}}",
        roster_bullets([(r["stem"], r["title"]) for r in rules]),
    )
    text = text.replace(
        "{{COMMANDS_LIST}}",
        grouped_command_bullets(commands) if commands
        else "- _None yet — add content under core/commands/ and re-run sync._",
    )
    return GENERATED_MD + "\n" + text


# ---------------------------------------------------------------- main

def main():
    agents = list_agents()
    skills = list_skills()
    rules = list_rules()
    commands = list_commands()
    core_empty = not agents and not skills and not rules and not commands

    if not os.path.exists(CORE_HOOK):
        print("sync: note — core/hooks/studio-check.py does not exist yet; "
              "hook wiring still references it by path.")

    # --- skills: copied unchanged into both harness views (header added) ---
    for view in (".claude/skills", ".agents/skills"):
        for skill in skills:
            path = os.path.join(ROOT, view, skill["name"], "SKILL.md")
            write_text(path, GENERATED_MD + "\n" + skill["text"])
        prune_dir(os.path.join(ROOT, view),
                  {s["name"] for s in skills})

    # --- agents: Claude view resolves model_tier via adapters/claude ---
    claude_models = load_simple_yaml(
        os.path.join(ADAPTERS, "claude", "models.yaml"))
    if agents and not claude_models:
        print("sync: WARNING — adapters/claude/models.yaml missing or empty; "
              "no .claude/agents files written.")
    for agent in agents:
        model = claude_models.get(agent["tier"])
        if not model:
            print("sync: WARNING — no Claude model for tier %r (agent %s); "
                  "skipped .claude/agents/%s"
                  % (agent["tier"], agent["name"], agent["file"]))
            continue
        path = os.path.join(ROOT, ".claude", "agents", agent["file"])
        write_text(path, GENERATED_MD + "\n"
                   + replace_model_tier(agent["text"], model))
    prune_dir(os.path.join(ROOT, ".claude", "agents"),
              {a["file"] for a in agents if a["tier"] in claude_models})

    # --- agents: shared .agents view (Antigravity + Codex + Cursor/OpenCode)
    for agent in agents:
        # strong tier -> model: pro, every other tier -> model: inherit
        model = "pro" if agent["tier"] == "strong" else "inherit"
        path = os.path.join(ROOT, ".agents", "agents", agent["file"])
        write_text(path, GENERATED_MD + "\n"
                   + replace_model_tier(agent["text"], model))
    prune_dir(os.path.join(ROOT, ".agents", "agents"),
              {a["file"] for a in agents})

    # --- skills + agents: Gemini CLI view (.gemini/) ---
    # The skill files here are the core file with the generated marker
    # as a YAML comment inside the frontmatter (see with_gemini_marker):
    # Gemini CLI's frontmatter regex is anchored at the start of the
    # file, so the shared .agents/skills/ copy — leading HTML comment
    # — would be silently undiscovered. Same rule for agents, whose
    # parser uses the same anchored regex; the model is resolved from
    # adapters/gemini/models.yaml.
    for skill in skills:
        path = os.path.join(ROOT, ".gemini", "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_gemini_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, ".gemini", "skills"),
              {s["name"] for s in skills})
    gemini_models = load_simple_yaml(
        os.path.join(ADAPTERS, "gemini", "models.yaml"))
    if agents and not gemini_models:
        print("sync: WARNING — adapters/gemini/models.yaml missing or empty; "
              "no .gemini/agents files written.")
    for agent in agents:
        model = gemini_models.get(agent["tier"])
        if not model:
            print("sync: WARNING — no Gemini model for tier %r (agent %s); "
                  "skipped .gemini/agents/%s"
                  % (agent["tier"], agent["name"], agent["file"]))
            continue
        path = os.path.join(ROOT, ".gemini", "agents", agent["file"])
        write_text(path, with_gemini_marker(
            replace_model_tier(agent["text"], model)))
    prune_dir(os.path.join(ROOT, ".gemini", "agents"),
              {a["file"] for a in agents if a["tier"] in gemini_models})

    # --- commands: copied unchanged into both harness views ---
    for view in (".claude/commands", ".agents/commands"):
        for command in commands:
            path = os.path.join(ROOT, view, command["file"])
            write_text(path, GENERATED_MD + "\n" + command["text"])
        prune_dir(os.path.join(ROOT, view),
                  {c["file"] for c in commands})

    # --- commands: Gemini CLI TOML view (.gemini/commands/) ---
    # One TOML per command; the prompt points at the canonical
    # .agents/commands/<name>.md — the words stay in core/.
    for command in commands:
        path = os.path.join(ROOT, ".gemini", "commands",
                            command["stem"] + ".toml")
        write_text(path, build_gemini_command_toml(command))
    prune_dir(os.path.join(ROOT, ".gemini", "commands"),
              {c["stem"] + ".toml" for c in commands})

    # --- generated command indexes (from core/, never hand-edited) ---
    if commands:
        write_text(os.path.join(ROOT, "core", "commands", "INDEX.md"),
                   build_commands_index(commands))
        write_text(os.path.join(ROOT, "docs", "COMMANDS.md"),
                   build_commands_quick_ref(commands))

    # --- rules: copied into the shared .agents view ---
    for rule in rules:
        path = os.path.join(ROOT, ".agents", "rules", rule["file"])
        write_text(path, GENERATED_MD + "\n" + rule["text"])
    prune_dir(os.path.join(ROOT, ".agents", "rules"),
              {r["file"] for r in rules})

    # --- Claude settings.json from its adapter template ---
    settings_default = {
        "hooks": {
            "PreToolUse": [
                {
                    "matcher": "Write|Edit",
                    "hooks": [
                        {
                            "type": "command",
                            "command": HOOK_COMMAND,
                            "timeout": 30,
                        }
                    ],
                }
            ]
        }
    }
    settings = load_json_template(
        os.path.join(ADAPTERS, "claude", "hooks-settings.json.tmpl"),
        settings_default)
    write_json(os.path.join(ROOT, ".claude", "settings.json"),
               with_generated_key(settings))

    # --- Antigravity hooks.json from its adapter template ---
    # Shape follows the Antigravity hooks file: one top-level key per
    # studio ("devpeak"), enabled flag, then event lists. PreToolUse
    # matches the write/edit tools in both the App/CLI and IDE surfaces.
    hooks_default = {
        "devpeak": {
            "enabled": True,
            "PreToolUse": [
                {
                    "matcher": "write_file|edit_file|write_to_file|replace_file_content|multi_replace_file_content",
                    "hooks": [
                        {
                            "type": "command",
                            "command": HOOK_COMMAND,
                            "timeout": 20,
                        }
                    ],
                }
            ]
        }
    }
    hooks = load_json_template(
        os.path.join(ADAPTERS, "antigravity", "hooks.json.tmpl"),
        hooks_default)
    write_json(os.path.join(ROOT, ".agents", "hooks.json"),
               with_generated_key(hooks))

    # --- Codex plugin manifest from its adapter template ---
    plugin_default = {
        "name": "devpeak",
        "version": "0.1.0",
        "description": "DevPeak — an open-source AI development studio.",
        "skills": [],
        "agents": [],
        "commands": [],
        "entrypoint": "AGENTS.md",
    }
    plugin = load_json_template(
        os.path.join(ADAPTERS, "codex", "plugin.json.tmpl"),
        plugin_default)
    plugin["name"] = "devpeak"
    plugin["skills"] = sorted(s["name"] for s in skills)
    plugin["agents"] = sorted(a["name"] for a in agents)
    plugin["commands"] = sorted(c["name"] for c in commands)
    write_json(os.path.join(ROOT, ".codex-plugin", "plugin.json"),
               with_generated_key(plugin))

    # --- Gemini settings.json from its adapter template ---
    # Shape follows the Gemini CLI settings file: context.fileName so
    # the CLI reads GEMINI.md and AGENTS.md, hooks.BeforeTool with a
    # regex matcher over the write tools, and model.name. The hook
    # timeout is in MILLISECONDS here (Claude's is seconds). The
    # default model comes from adapters/gemini/models.yaml, not from
    # the template, so the two cannot drift apart.
    gemini_settings_default = {
        "context": {"fileName": ["GEMINI.md", "AGENTS.md"]},
        "hooks": {
            "BeforeTool": [
                {
                    "matcher": "write_file|replace",
                    "hooks": [
                        {
                            "type": "command",
                            "command": HOOK_COMMAND + " --json-hook",
                            "timeout": 30000,
                        }
                    ],
                }
            ]
        },
        "model": {"name": "gemini-3.5-flash"},
    }
    gemini_settings = load_json_template(
        os.path.join(ADAPTERS, "gemini", "hooks-settings.json.tmpl"),
        gemini_settings_default)
    if gemini_models:
        gemini_settings.setdefault("model", {})["name"] = (
            gemini_models.get("default", "gemini-3.5-flash"))
    write_json(os.path.join(ROOT, ".gemini", "settings.json"),
               with_generated_key(gemini_settings))

    # --- skills + agents + commands + rules: Qoder CLI view (.qoder/) ---
    # Same marker rule as .gemini/ (see with_yaml_comment_marker):
    # Qoder CLI does not parse frontmatter past a leading HTML
    # comment — verified 2026-12-01 with the installed CLI 1.1.103.
    # Skills and agents get the YAML-comment marker; commands too
    # (core command files start with frontmatter); rules are plain
    # Markdown with no frontmatter, so they carry the HTML header
    # like the shared view. Qoder reads AGENTS.md natively, so
    # there is no QODER.md — the shared constitution is the view.
    for skill in skills:
        path = os.path.join(ROOT, ".qoder", "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_yaml_comment_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, ".qoder", "skills"),
              {s["name"] for s in skills})
    qoder_models = load_simple_yaml(
        os.path.join(ADAPTERS, "qoder", "models.yaml"))
    if agents and not qoder_models:
        print("sync: WARNING — adapters/qoder/models.yaml missing or empty; "
              "no .qoder/agents files written.")
    for agent in agents:
        model = qoder_models.get(agent["tier"])
        if not model:
            print("sync: WARNING — no Qoder model for tier %r (agent %s); "
                  "skipped .qoder/agents/%s"
                  % (agent["tier"], agent["name"], agent["file"]))
            continue
        path = os.path.join(ROOT, ".qoder", "agents", agent["file"])
        write_text(path, with_yaml_comment_marker(
            replace_model_tier(agent["text"], model)))
    prune_dir(os.path.join(ROOT, ".qoder", "agents"),
              {a["file"] for a in agents if a["tier"] in qoder_models})
    for command in commands:
        path = os.path.join(ROOT, ".qoder", "commands", command["file"])
        write_text(path, with_yaml_comment_marker(command["text"]))
    prune_dir(os.path.join(ROOT, ".qoder", "commands"),
              {c["file"] for c in commands})
    for rule in rules:
        path = os.path.join(ROOT, ".qoder", "rules", rule["file"])
        write_text(path, GENERATED_MD + "\n" + rule["text"])
    prune_dir(os.path.join(ROOT, ".qoder", "rules"),
              {r["file"] for r in rules})

    # --- Qoder settings.json from its adapter template ---
    # Shape follows the Qoder CLI settings file: context.fileName so
    # the CLI reads AGENTS.md, hooks.PreToolUse with a matcher over
    # the Write and Edit tools. The hook timeout is in SECONDS here
    # (default 600); 30 matches Claude Code. There is no model key:
    # Qoder's default is Auto, and the model is picked with /model
    # or --model, not in settings.
    qoder_settings_default = {
        "context": {"fileName": ["AGENTS.md"]},
        "hooks": {
            "PreToolUse": [
                {
                    "matcher": "Write|Edit",
                    "hooks": [
                        {
                            "type": "command",
                            "command": HOOK_COMMAND + " --qoder-hook",
                            "timeout": 30,
                        }
                    ],
                }
            ]
        },
    }
    qoder_settings = load_json_template(
        os.path.join(ADAPTERS, "qoder", "hooks-settings.json.tmpl"),
        qoder_settings_default)
    write_json(os.path.join(ROOT, ".qoder", "settings.json"),
               with_generated_key(qoder_settings))

    # --- skills + agents + rules: Kimi Code CLI view (.kimi-code/) ---
    # Same marker rule as .gemini/ and .qoder/ (see
    # with_yaml_comment_marker): Kimi Code's frontmatter parsing
    # against a leading HTML comment is UNVERIFIED — the CLI is not
    # installed on this machine, so this is the safe treatment until
    # it can be checked with the real CLI (see
    # docs/INSTALL-KIMI-CODE.md). Skills and agents get the
    # YAML-comment marker; rules are plain Markdown with no
    # frontmatter, so they carry the HTML header like the shared
    # view. There is NO commands directory: Kimi Code has no custom
    # slash-command mechanism — skills take on the command role
    # (the 16 commands whose names match a skill are invoked as
    # /skill:<name>; the rest are run by asking the model to follow
    # .agents/commands/<name>.md). There is NO settings.json:
    # Kimi Code has no project-level hook file — the hook ships as
    # adapters/kimi/hooks-config.toml.tmpl, a snippet the user
    # appends to ~/.kimi-code/config.toml. Kimi reads AGENTS.md
    # natively, so there is no KIMI.md — the shared constitution
    # is the view.
    for skill in skills:
        path = os.path.join(ROOT, ".kimi-code", "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_yaml_comment_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, ".kimi-code", "skills"),
              {s["name"] for s in skills})
    kimi_models = load_simple_yaml(
        os.path.join(ADAPTERS, "kimi", "models.yaml"))
    if agents and not kimi_models:
        print("sync: WARNING — adapters/kimi/models.yaml missing or empty; "
              "no .kimi-code/agents files written.")
    for agent in agents:
        model = kimi_models.get(agent["tier"])
        if not model:
            print("sync: WARNING — no Kimi model for tier %r (agent %s); "
                  "skipped .kimi-code/agents/%s"
                  % (agent["tier"], agent["name"], agent["file"]))
            continue
        path = os.path.join(ROOT, ".kimi-code", "agents", agent["file"])
        write_text(path, with_yaml_comment_marker(
            replace_model_tier(agent["text"], model)))
    prune_dir(os.path.join(ROOT, ".kimi-code", "agents"),
              {a["file"] for a in agents if a["tier"] in kimi_models})
    for rule in rules:
        path = os.path.join(ROOT, ".kimi-code", "rules", rule["file"])
        write_text(path, GENERATED_MD + "\n" + rule["text"])
    prune_dir(os.path.join(ROOT, ".kimi-code", "rules"),
              {r["file"] for r in rules})

    # --- skills only: Zed view (.zed/) ---
    # Same marker rule as .gemini/, .qoder/ and .kimi-code/ (see
    # with_yaml_comment_marker) — but for Zed it is PROVED, not
    # assumed: Zed's own loader (crates/agent_skills/
    # agent_skills.rs, extract_frontmatter, read 2026-12-01 from
    # zed-industries/zed main) requires the file to start with
    # `---`, and the shared .agents/skills/ copies start with the
    # HTML generated header, so Zed rejects every one of the 316
    # outright. The .zed copies carry the marker as a YAML comment
    # inside the frontmatter, exactly like the other three.
    # Zed has NO agents, commands or rules directory and NO main
    # file of its own: skills ARE the slash commands (invoked as
    # /<name>), Zed reads AGENTS.md natively from the project root
    # (first match in its instructions priority list), and there is
    # no ZED.md. Per-agent model binding does not exist in Zed —
    # the panel runs agent.default_model from settings for every
    # thread, so only .zed/settings.json carries a model, resolved
    # from adapters/zed/models.yaml default tier below. The
    # copies are an INSTALL source, not a live directory: Zed
    # loads skills only from <worktree>/.agents/skills/ and
    # ~/.agents/skills/, so the install is
    # `cp -r .zed/skills/* ~/.agents/skills/` (see
    # docs/INSTALL-ZED.md). Zed has no hook mechanism at all — the
    # secret-scan hook runs as a git pre-commit check, like Codex,
    # so there is no hook wiring in the view at all.
    for skill in skills:
        path = os.path.join(ROOT, ".zed", "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_yaml_comment_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, ".zed", "skills"),
              {s["name"] for s in skills})

    # --- Zed settings.json from its adapter template ---
    # Shape follows Zed's own settings file: agent.default_model
    # with provider + model only. The model is the default tier
    # from adapters/zed/models.yaml (sync overwrites the template
    # value on every run, so the template never drifts from the
    # tier mapping). There is no hook or MCP entry: Zed has no
    # hook mechanism, and the studio ships no MCP servers.
    zed_models = load_simple_yaml(
        os.path.join(ADAPTERS, "zed", "models.yaml"))
    zed_settings_default = {
        "agent": {
            "default_model": {
                "provider": zed_models.get("provider", "zed.dev"),
                "model": zed_models.get("default", "claude-sonnet-4-5"),
            }
        },
    }
    zed_settings = load_json_template(
        os.path.join(ADAPTERS, "zed", "settings.json.tmpl"),
        zed_settings_default)
    zed_settings.setdefault("agent", {}).setdefault(
        "default_model", {})["model"] = zed_models.get(
            "default", "claude-sonnet-4-5")
    zed_settings["agent"]["default_model"]["provider"] = \
        zed_models.get("provider", "zed.dev")
    write_json(os.path.join(ROOT, ".zed", "settings.json"),
               with_generated_key(zed_settings))

    # --- skills + agents + prompts + instructions: VS Code view (.github/) ---
    # Same marker rule as .gemini/, .qoder/ and .kimi-code/ (see
    # with_yaml_comment_marker): VS Code's frontmatter parsing
    # against a leading HTML comment is UNVERIFIED — no CLI on this
    # machine — so the copies carry the marker as a YAML comment
    # inside the frontmatter, like the other three. Skills and
    # agents get the marker; agents live in .agent.md files (the
    # current custom-agent format — .chatmode.md is legacy) with
    # the model resolved from adapters/vscode/models.yaml.
    # Commands become prompt files (.github/prompts/<name>.prompt.md,
    # frontmatter agent + description, body points at the canonical
    # .agents/commands/<name>.md — the words stay in core/).
    # Rules become targeted instructions
    # (.github/instructions/<name>.instructions.md, frontmatter
    # applyTo '**'). The hook is wired in .github/hooks/devpeak.json
    # from adapters/vscode/hooks.json.tmpl — flat entries (type +
    # matcher + command on ONE object), the Copilot hooks
    # reference's shape, NOT Antigravity's nested matcher+hooks
    # grouping. Sync prunes ONLY the four generated subdirs it owns
    # — never .github/ itself (workflows, issue templates live
    # there) and never .github/hooks/ (a user's own hooks may live
    # beside devpeak.json).
    for skill in skills:
        path = os.path.join(ROOT, ".github", "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_yaml_comment_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, ".github", "skills"),
              {s["name"] for s in skills})
    vscode_models = load_simple_yaml(
        os.path.join(ADAPTERS, "vscode", "models.yaml"))
    if agents and not vscode_models:
        print("sync: WARNING — adapters/vscode/models.yaml missing or empty; "
              "no .github/agents files written.")
    for agent in agents:
        model = vscode_models.get(agent["tier"])
        if not model:
            print("sync: WARNING — no VS Code model for tier %r (agent %s); "
                  "skipped .github/agents/%s"
                  % (agent["tier"], agent["name"], agent["file"]))
            continue
        path = os.path.join(ROOT, ".github", "agents",
                            agent["stem"] + ".agent.md")
        write_text(path, with_yaml_comment_marker(
            replace_model_tier(agent["text"], model)))
    prune_dir(os.path.join(ROOT, ".github", "agents"),
              {a["stem"] + ".agent.md" for a in agents
               if a["tier"] in vscode_models})
    for command in commands:
        path = os.path.join(ROOT, ".github", "prompts",
                            command["stem"] + ".prompt.md")
        write_text(path, build_vscode_prompt(command))
    prune_dir(os.path.join(ROOT, ".github", "prompts"),
              {c["stem"] + ".prompt.md" for c in commands})
    for rule in rules:
        path = os.path.join(ROOT, ".github", "instructions",
                            rule["stem"] + ".instructions.md")
        write_text(path, build_vscode_instruction(rule))
    prune_dir(os.path.join(ROOT, ".github", "instructions"),
              {r["stem"] + ".instructions.md" for r in rules})

    # --- VS Code hooks file from its adapter template ---
    # Shape follows the Copilot hooks reference: version 1, hooks
    # keyed by event, each entry FLAT — type + matcher + command on
    # one object. PreToolUse (PascalCase) applies Claude's matcher
    # semantics, so the matcher names the Claude tools Write|Edit.
    # The command is the translator, which normalises the event
    # into the hook's --qoder-hook shape and answers with
    # permissionDecision JSON. timeoutSec is seconds here (the VS
    # Code hooks page's own example uses timeoutSec: 10).
    vscode_hooks_default = {
        "version": 1,
        "hooks": {
            "PreToolUse": [
                {
                    "type": "command",
                    "matcher": "Write|Edit",
                    "command": "python3 scripts/vscode_hook_translate.py",
                    "timeoutSec": 30,
                }
            ]
        },
    }
    vscode_hooks = load_json_template(
        os.path.join(ADAPTERS, "vscode", "hooks.json.tmpl"),
        vscode_hooks_default)
    write_json(os.path.join(ROOT, ".github", "hooks", "devpeak.json"),
               with_generated_key(vscode_hooks))

    # --- skills + agents + commands + rules: Qwen Code CLI view (.qwen/) ---
    # Same marker rule as .gemini/, .qoder/ and .kimi-code/ (see
    # with_yaml_comment_marker): Qwen Code parses frontmatter with a
    # regex anchored at the start of the file — proved from its own
    # source (packages/core/src/skills/skill-load.ts,
    # parseSkillContent), so the shared .agents/skills/ copy
    # (leading HTML comment) would throw "Invalid format: missing
    # YAML frontmatter" and be silently undiscovered. Skills and
    # agents get the YAML-comment marker; commands too (core
    # command files start with frontmatter, and Qwen commands are
    # Markdown); rules are plain Markdown with no frontmatter, so
    # they carry the HTML header like the shared view. Qwen reads
    # AGENTS.md natively, so there is no QWEN.md — the shared
    # constitution is the view.
    for skill in skills:
        path = os.path.join(ROOT, ".qwen", "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_yaml_comment_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, ".qwen", "skills"),
              {s["name"] for s in skills})
    qwen_models = load_simple_yaml(
        os.path.join(ADAPTERS, "qwen", "models.yaml"))
    if agents and not qwen_models:
        print("sync: WARNING — adapters/qwen/models.yaml missing or empty; "
              "no .qwen/agents files written.")
    for agent in agents:
        model = qwen_models.get(agent["tier"])
        if not model:
            print("sync: WARNING — no Qwen model for tier %r (agent %s); "
                  "skipped .qwen/agents/%s"
                  % (agent["tier"], agent["name"], agent["file"]))
            continue
        path = os.path.join(ROOT, ".qwen", "agents", agent["file"])
        write_text(path, with_yaml_comment_marker(
            replace_model_tier(agent["text"], model)))
    prune_dir(os.path.join(ROOT, ".qwen", "agents"),
              {a["file"] for a in agents if a["tier"] in qwen_models})
    for command in commands:
        path = os.path.join(ROOT, ".qwen", "commands", command["file"])
        write_text(path, with_yaml_comment_marker(command["text"]))
    prune_dir(os.path.join(ROOT, ".qwen", "commands"),
              {c["file"] for c in commands})
    for rule in rules:
        path = os.path.join(ROOT, ".qwen", "rules", rule["file"])
        write_text(path, GENERATED_MD + "\n" + rule["text"])
    prune_dir(os.path.join(ROOT, ".qwen", "rules"),
              {r["file"] for r in rules})

    # --- Qwen settings.json from its adapter template ---
    # Shape follows the Qwen Code CLI settings file: context.fileName
    # so the CLI reads QWEN.md and AGENTS.md, hooks.PreToolUse with
    # a matcher over the write_file/edit/replace tools, and
    # model.name. The hook timeout is in SECONDS here (a value of
    # 1000 or more is read as legacy milliseconds); 30 matches
    # Claude Code and Qoder. The default model comes from
    # adapters/qwen/models.yaml, not from the template, so the two
    # cannot drift apart.
    qwen_settings_default = {
        "context": {"fileName": ["QWEN.md", "AGENTS.md"]},
        "hooks": {
            "PreToolUse": [
                {
                    "matcher": "write_file|edit|replace",
                    "hooks": [
                        {
                            "type": "command",
                            "command": HOOK_COMMAND + " --qoder-hook",
                            "timeout": 30,
                        }
                    ],
                }
            ]
        },
        "model": {"name": "qwen3-coder-plus"},
    }
    qwen_settings = load_json_template(
        os.path.join(ADAPTERS, "qwen", "hooks-settings.json.tmpl"),
        qwen_settings_default)
    if qwen_models:
        qwen_settings.setdefault("model", {})["name"] = (
            qwen_models.get("default", "qwen3-coder-plus"))
    write_json(os.path.join(ROOT, ".qwen", "settings.json"),
               with_generated_key(qwen_settings))

    # --- skills + agents + rules: Trae view (.trae/) ---
    # Same marker rule as .gemini/, .qoder/, .kimi-code/, .zed/ and
    # .qwen/ (see with_yaml_comment_marker): Trae's skills doc shows
    # .trae/skills/<name>/SKILL.md starting with `---` frontmatter
    # carrying name: + description:, and the subagents doc shows
    # .trae/agents/<name>.md with frontmatter name: + description: +
    # model: + tools: + disallowedTools: + mcpServers:, so the
    # shared .agents/ copies (leading HTML comment) would fail the
    # frontmatter parse and be silently undiscovered. Skills and
    # agents get the YAML-comment marker; rules get alwaysApply:
    # true frontmatter (build_trae_rule) with the marker on line 2.
    # Trae has no custom slash-command mechanism (commands are
    # IDE-managed in Settings > Commands) and no project settings
    # file, so there is no .trae/commands/ and no .trae/settings.json
    # — the loop runs by asking Trae to follow
    # .agents/commands/<name>.md, and the hook runs as a git
    # pre-commit check. Trae reads AGENTS.md natively, so there is
    # no TRAE.md.
    for skill in skills:
        path = os.path.join(ROOT, ".trae", "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_yaml_comment_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, ".trae", "skills"),
              {s["name"] for s in skills})
    trae_models = load_simple_yaml(
        os.path.join(ADAPTERS, "trae", "models.yaml"))
    if agents and not trae_models:
        print("sync: WARNING — adapters/trae/models.yaml missing or empty; "
              "no .trae/agents files written.")
    for agent in agents:
        model = trae_models.get(agent["tier"])
        if not model:
            print("sync: WARNING — no Trae model for tier %r (agent %s); "
                  "skipped .trae/agents/%s"
                  % (agent["tier"], agent["name"], agent["file"]))
            continue
        path = os.path.join(ROOT, ".trae", "agents", agent["file"])
        write_text(path, with_yaml_comment_marker(
            replace_model_tier(agent["text"], model)))
    prune_dir(os.path.join(ROOT, ".trae", "agents"),
              {a["file"] for a in agents if a["tier"] in trae_models})
    for rule in rules:
        path = os.path.join(ROOT, ".trae", "rules", rule["file"])
        write_text(path, build_trae_rule(rule))
    prune_dir(os.path.join(ROOT, ".trae", "rules"),
              {r["file"] for r in rules})

    # --- skills + agents + steering + hooks: Kiro view (.kiro/) ---
    # Same marker rule as .gemini/, .qoder/, .kimi-code/, .zed/,
    # .qwen/ and .trae/ (see with_yaml_comment_marker): Kiro's
    # skills doc shows .kiro/skills/<name>/SKILL.md starting with
    # `---` frontmatter carrying name: + description:, and the
    # custom-agents doc shows .kiro/agents/<name>.md with
    # frontmatter name: + description: + model: + tools: +
    # permissions: + resources:, so the shared .agents/ copies
    # (leading HTML comment) would fail the frontmatter parse and
    # be silently undiscovered. Skills and agents get the
    # YAML-comment marker; agents ALSO get a resources: block
    # injected after model: (add_kiro_resources) — Kiro custom
    # agents do NOT auto-include steering or skills, and without
    # it the agents would run with neither. Rules go to
    # .kiro/steering/ with inclusion: always frontmatter
    # (build_kiro_rule) and the marker on line 2. Kiro has no
    # project-file command mechanism (the `/` menu pulls from
    # steering, agents and skills — skills ARE the slash commands)
    # and no project settings file, so there is no .kiro/commands/
    # and no .kiro/settings.json — the loop runs by invoking the
    # skill or by asking Kiro to follow
    # .agents/commands/<name>.md. Kiro reads AGENTS.md natively,
    # so there is no KIRO.md, and Kiro's own specs
    # (.kiro/specs/<feature>/) are a different thing from the
    # DevPeak /spec command, so none is generated. The hook is a
    # REAL mechanism here (unlike Trae): .kiro/hooks/devpeak.json
    # (schema v1) wires one PreToolUse hook, matcher "write", to
    # scripts/kiro_hook_translate.py — the translator maps Kiro's
    # fs_write / fs_append / str_replace onto the studio-check
    # --qoder-hook event and passes the exit code through
    # (exit 2 blocks). The hook file is generated from
    # adapters/kiro/hooks.json.tmpl with the usual $generated
    # first key (like .github/hooks/devpeak.json) — Kiro's docs do
    # not say whether unknown top-level keys fail validation, so
    # VERIFY AT BUILD TIME with the real CLI.
    for skill in skills:
        path = os.path.join(ROOT, ".kiro", "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_yaml_comment_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, ".kiro", "skills"),
              {s["name"] for s in skills})
    kiro_models = load_simple_yaml(
        os.path.join(ADAPTERS, "kiro", "models.yaml"))
    if agents and not kiro_models:
        print("sync: WARNING — adapters/kiro/models.yaml missing or empty; "
              "no .kiro/agents files written.")
    for agent in agents:
        model = kiro_models.get(agent["tier"])
        if not model:
            print("sync: WARNING — no Kiro model for tier %r (agent %s); "
                  "skipped .kiro/agents/%s"
                  % (agent["tier"], agent["name"], agent["file"]))
            continue
        path = os.path.join(ROOT, ".kiro", "agents", agent["file"])
        write_text(path, with_yaml_comment_marker(
            add_kiro_resources(replace_model_tier(agent["text"], model))))
    prune_dir(os.path.join(ROOT, ".kiro", "agents"),
              {a["file"] for a in agents if a["tier"] in kiro_models})
    for rule in rules:
        path = os.path.join(ROOT, ".kiro", "steering", rule["file"])
        write_text(path, build_kiro_rule(rule))
    prune_dir(os.path.join(ROOT, ".kiro", "steering"),
              {r["file"] for r in rules})

    # --- Kiro hook file from its adapter template ---
    kiro_hook_default = {
        "version": "v1",
        "hooks": [
            {
                "name": "devpeak-secret-scan",
                "description": "Block writes and edits that introduce "
                               "a secret (DevPeak studio-check).",
                "trigger": "PreToolUse",
                "matcher": "write",
                "action": {
                    "type": "command",
                    "command": "python3 scripts/kiro_hook_translate.py",
                },
                "timeout": 30,
            },
        ],
    }
    kiro_hook = load_json_template(
        os.path.join(ADAPTERS, "kiro", "hooks.json.tmpl"),
        kiro_hook_default)
    write_json(os.path.join(ROOT, ".kiro", "hooks", "devpeak.json"),
               with_generated_key(kiro_hook))

    # --- shared constitution + Claude view (skipped while core is empty) ---
    if core_empty:
        print("sync: core/ is empty — AGENTS.md, CLAUDE.md and GEMINI.md "
              "left unchanged; re-run after core content lands.")
    else:
        write_text(os.path.join(ROOT, "AGENTS.md"),
                   build_agents_md(agents, skills, rules, commands))
        write_text(os.path.join(ROOT, "CLAUDE.md"),
                   build_claude_md(agents, skills, rules, commands))
        write_text(os.path.join(ROOT, "GEMINI.md"),
                   build_gemini_md(agents, skills, rules, commands))

    print("sync: done — %d agents, %d skills, %d rules, %d commands "
          "from core/ into .claude/, .agents/, .codex-plugin/, .gemini/, "
          ".qoder/, .kimi-code/, .zed/, .github/, .qwen/, .trae/ and .kiro/"
          % (len(agents), len(skills), len(rules), len(commands)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
