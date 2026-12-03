"""Per-file builders for the sync_harnesses split.

Split out of scripts/sync_harnesses.py (2026-12-02): the AGENTS.md /
GEMINI.md / CLAUDE.md templates and every builder that turns core
listings into one generated file. Moved verbatim except for the
module docstring and imports.

Stdlib only.
"""

import json
import os
import re

from sync_common import ADAPTERS, GENERATED_MD, GENERATED_YAML_COMMENT
from sync_io import parse_frontmatter, read_text
from sync_listings import grouped_command_bullets, roster_bullets
from sync_markers import (replace_model_tier, with_yaml_comment_marker)


AGENTS_TEMPLATE = """# DevPeak — shared constitution

DevPeak is an open-source AI development studio. One shared core of agents,
skills, rules and templates is written once in `core/` and shipped, through
thin adapters, to Claude Code, Codex, Google Antigravity, Gemini CLI, Qoder, Kimi Code, Zed,
VS Code / Copilot, Qwen Code, Trae, Kiro, CodeBuddy, Grok, OpenClaw, Pi, Adal, Hermes, Kilo Code, Cursor and OpenCode. This file is the constitution every harness reads. It is generated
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
Antigravity, Gemini CLI, Qoder, Kimi Code, Zed, VS Code / Copilot, Qwen Code, Trae, Kiro, CodeBuddy, Grok, OpenClaw, Pi, Adal, Hermes, Kilo Code, Cursor and OpenCode through thin adapters.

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


def build_codebuddy_rule(rule):
    """One .codebuddy/rules/<name>.md for a core rule.

    CodeBuddy rules carry frontmatter with alwaysApply (the
    codebuddy-dir doc: frontmatter alwaysApply / paths; all .md
    files under .codebuddy/rules/ load automatically — the
    studio's rules are always on, so alwaysApply: true on every
    rule). Rules are plain Markdown with no frontmatter of their
    own, so the frontmatter is built here and the generated
    marker inserted on line 2 by with_yaml_comment_marker, like
    the skill and agent copies. The rule text itself is
    unchanged below the frontmatter. The shape is Trae's
    (build_trae_rule) with the same alwaysApply: true — the two
    harnesses document the same field, so the two builders agree
    by construction, not by copy.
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


def build_kilo_agent(text, model):
    """One .kilo/agents/<name>.md for a core agent.

    Kilo takes the agent name from the FILENAME — `name:` is
    never written (the installed CLI's own bundled kilo-config
    skill: "The agent name comes from the filename, not
    frontmatter") — so the core `name:` line is stripped.
    `model_tier:` becomes `model:` (the binding,
    tier-resolved from adapters/kilocode/models.yaml), and
    `mode: all` is inserted after it: every core agent is
    both user-selectable and delegable (the research
    recommendation — no primary/subagent split is made here).
    No `permission:` map is generated: no per-role permission
    derivation exists in core/, and inventing one from role
    names would be a guess (see adapters/kilocode/
    adapter.yaml). The marker goes on line 2 via
    with_yaml_comment_marker, like the skill copies. The body
    is unchanged below the frontmatter.
    """
    text = replace_model_tier(text, model)
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return with_yaml_comment_marker(text)
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return with_yaml_comment_marker(text)
    fm = []
    saw_model = False
    for line in lines[1:end]:
        stripped = line.strip()
        if re.match(r"name\s*:", stripped):
            continue
        fm.append(line)
        if re.match(r"model\s*:", stripped):
            fm.append("mode: all")
            saw_model = True
    if not saw_model:
        # No model: line (no model_tier in the core file) — the
        # view skips such an agent anyway, but keep mode: present
        # so the file is never silently a primary-only agent.
        fm.append("mode: all")
    rebuilt = "\n".join(["---"] + fm + ["---"] + lines[end + 1:])
    return with_yaml_comment_marker(rebuilt)


def build_kilo_command(command, model):
    """One .kilo/commands/<name>.md for a core command.

    Kilo workflows ARE slash commands (filename without .md
    is the command name). Fresh frontmatter per command:
    `description` (from core, json.dumps-quoted so strict
    YAML holds — the 2026-12-03 command-description fix),
    `agent` (the FIRST agent: step in the core Chain table —
    the one that starts the run; 25 of the 110 commands have
    more than one distinct agent in the chain, and the rest
    run by delegation from the body), `model`
    (tier-resolved from adapters/kilocode/models.yaml — the
    per-workflow model binding). The core frontmatter fields
    name:/cost:/model_tier:/group: do NOT ride along: the
    name comes from the filename, cost: and group: are
    DevPeak-internal metadata Kilo has no field for, and
    model_tier: is replaced by model:. Body = the core
    command body verbatim (the Chain table + steps — the loop
    follows the chain, it does not assume command names
    match skill names 1:1). A command with no agent: step
    (only core/commands/INDEX.md, which list_commands
    excludes) falls back to Kilo's built-in default primary
    agent `code`.
    """
    _fm, body = parse_frontmatter(command["text"])
    chain_at = command["text"].find("## Chain")
    search_from = chain_at if chain_at >= 0 else 0
    match = re.search(r"agent:([a-z0-9-]+)",
                      command["text"][search_from:])
    agent = match.group(1) if match else "code"
    text = ("---\ndescription: %s\nagent: %s\nmodel: %s\n---\n"
            % (json.dumps(command["description"], ensure_ascii=False),
               agent, model)) + body
    return with_yaml_comment_marker(text)


CLAUDE_FALLBACK = """# CLAUDE.md — Claude Code view

DevPeak is an open-source AI development studio: one shared core of agents,
skills, rules and templates, shipped to Claude Code, Codex, Google
Antigravity, Gemini CLI, Qoder, Kimi Code, Zed, VS Code / Copilot, Qwen Code, Trae, Kiro, CodeBuddy, Grok, OpenClaw, Pi, Adal, Hermes, Kilo Code, Cursor and OpenCode through thin adapters.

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
