"""Wave 2 view functions for the sync_harnesses split.

Split out of scripts/sync_harnesses.py (2026-12-02): the blocks of
main() that write the VS Code, Qwen, Trae and Kiro views, the Kiro
hook file and the root files (AGENTS.md, CLAUDE.md, GEMINI.md).
Each block moved verbatim — only the indentation and the `def` line
changed, and view_qwen returns the qwen_models table its settings
block needs.

Stdlib only.
"""

import os

from sync_common import ADAPTERS, GENERATED_MD, HOOK_COMMAND, ROOT
from sync_io import (
    load_json_template,
    load_simple_yaml,
    prune_dir,
    with_generated_key,
    write_json,
    write_text,
)
from sync_builders import (
    build_agents_md,
    build_claude_md,
    build_gemini_md,
    build_kiro_rule,
    build_trae_rule,
    build_vscode_instruction,
    build_vscode_prompt,
)
from sync_markers import (
    add_kiro_resources,
    replace_model_tier,
    with_yaml_comment_marker,
)


def view_vscode(agents, skills, rules, commands):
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


def view_vscode_hooks():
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


def view_qwen(agents, skills, rules, commands):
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
    return qwen_models


def view_qwen_settings(qwen_models):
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


def view_trae(agents, skills, rules):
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


def view_kiro(agents, skills, rules):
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


def view_kiro_hooks():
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


def view_root_files(agents, skills, rules, commands, core_empty):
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
