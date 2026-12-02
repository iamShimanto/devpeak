"""Core listings + command indexes for the sync_harnesses split.

Split out of scripts/sync_harnesses.py (2026-12-02). Moved verbatim
except for the module docstring and imports. roster_bullets lives
here, not in sync_builders: it renders (name, description) pairs as
Markdown bullets — the shape the listings produce — and both this
module (grouped_command_bullets) and sync_builders (the AGENTS.md /
GEMINI.md / CLAUDE.md builders) call it, so putting it here keeps
the dependency graph one-way (listings <- builders) with no cycle
and no deferred import.

Stdlib only.
"""

import os

from sync_common import (
    COMMAND_GROUPS,
    CORE_AGENTS,
    CORE_COMMANDS,
    CORE_RULES,
    CORE_SKILLS,
    GENERATED_MD,
)
from sync_io import parse_frontmatter, read_text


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


def roster_bullets(items):
    if not items:
        return "- _None yet — add content under core/ and re-run sync._"
    return "\n".join(
        "- **%s** — %s" % (name, desc or "_no description yet_")
        for name, desc in items
    )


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
