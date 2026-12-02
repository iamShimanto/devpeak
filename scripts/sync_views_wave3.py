"""Wave 3 view functions for the sync_harnesses split.

New module for Wave 3 (2026-12-02): the functions that write the
CodeBuddy view and its settings file, following the Wave 2
module's shape (plain sibling imports, stdlib only, one function
per view block, the settings function returning the models table
its settings block needs). Later Wave 3 harnesses (Grok,
OpenClaw, Pi, Adal, Hermes) land here the same way, one function
per harness, in landing order.

Stdlib only.
"""

import os

from sync_common import ADAPTERS, ROOT
from sync_io import (
    load_json_template,
    load_simple_yaml,
    prune_dir,
    with_generated_key,
    write_json,
    write_text,
)
from sync_builders import build_codebuddy_rule
from sync_markers import (
    replace_model_tier,
    with_yaml_comment_marker,
)


def view_codebuddy(agents, skills, rules, commands):
    # --- skills + agents + commands + rules: CodeBuddy view (.codebuddy/) ---
    # Same marker rule as .gemini/, .qoder/, .kimi-code/, .zed/,
    # .qwen/, .trae/ and .kiro/ (see with_yaml_comment_marker):
    # CodeBuddy's skills doc shows .codebuddy/skills/<name>/SKILL.md
    # starting with `---` frontmatter carrying name: +
    # description:, and the subagent doc shows
    # .codebuddy/agents/<name>.md with frontmatter name: +
    # description: + tools: + model: + permissionMode: + skills:,
    # so the shared .agents/ copies (leading HTML comment) would
    # fail the frontmatter parse and be silently undiscovered.
    # Skills and agents get the YAML-comment marker; commands too
    # (core command files start with frontmatter, and CodeBuddy
    # commands are Markdown — the extra core frontmatter fields
    # name:/cost:/model_tier:/group: ride along verbatim, see
    # adapters/codebuddy/adapter.yaml); rules get alwaysApply:
    # true frontmatter (build_codebuddy_rule) with the marker on
    # line 2. CodeBuddy reads AGENTS.md natively when no
    # CODEBUDDY.md exists (memory doc), so there is no
    # CODEBUDDY.md — generating one would shadow AGENTS.md.
    # The hook is a REAL mechanism here (unlike Trae/Zed): the
    # settings file wires one PreToolUse hook, matcher
    # "Write|Edit", to scripts/codebuddy_hook_translate.py — the
    # translator maps CodeBuddy's Write / Edit (and the notebook
    # variants when they carry checkable content) onto the
    # studio-check --qoder-hook event and passes the exit code
    # through (exit 2 blocks). Agents do NOT get a skills:
    # injection: the field takes a comma-separated list with no
    # documented glob form, and a 316-name list per agent is
    # unproven against the CLI's parsing limits — the main
    # session auto-invokes skills by description, and the
    # adapter records the gap.
    for skill in skills:
        path = os.path.join(ROOT, ".codebuddy", "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_yaml_comment_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, ".codebuddy", "skills"),
              {s["name"] for s in skills})
    codebuddy_models = load_simple_yaml(
        os.path.join(ADAPTERS, "codebuddy", "models.yaml"))
    if agents and not codebuddy_models:
        print("sync: WARNING — adapters/codebuddy/models.yaml missing or "
              "empty; no .codebuddy/agents files written.")
    for agent in agents:
        model = codebuddy_models.get(agent["tier"])
        if not model:
            print("sync: WARNING — no CodeBuddy model for tier %r (agent "
                  "%s); skipped .codebuddy/agents/%s"
                  % (agent["tier"], agent["name"], agent["file"]))
            continue
        path = os.path.join(ROOT, ".codebuddy", "agents", agent["file"])
        write_text(path, with_yaml_comment_marker(
            replace_model_tier(agent["text"], model)))
    prune_dir(os.path.join(ROOT, ".codebuddy", "agents"),
              {a["file"] for a in agents if a["tier"] in codebuddy_models})
    for command in commands:
        path = os.path.join(ROOT, ".codebuddy", "commands",
                            command["file"])
        write_text(path, with_yaml_comment_marker(command["text"]))
    prune_dir(os.path.join(ROOT, ".codebuddy", "commands"),
              {c["file"] for c in commands})
    for rule in rules:
        path = os.path.join(ROOT, ".codebuddy", "rules", rule["file"])
        write_text(path, build_codebuddy_rule(rule))
    prune_dir(os.path.join(ROOT, ".codebuddy", "rules"),
              {r["file"] for r in rules})
    return codebuddy_models


def view_codebuddy_settings(codebuddy_models):
    # --- CodeBuddy settings.json from its adapter template ---
    # Shape follows the CodeBuddy settings file: a plain-string
    # model (NOT Qwen's {"name": ...} object) and hooks grouped
    # by event, each entry carrying a regex matcher over tool
    # names and a hooks[] array of command entries. The hook
    # command names the translator through $CODEBUDDY_PROJECT_DIR
    # (the hooks guide's own project-script form — the hook runs
    # in the session's working directory, which may be a
    # subdirectory, so a bare relative path is not robust here).
    # Timeout is in SECONDS (the hooks reference default is 60);
    # 30 matches Claude Code, Qoder, Qwen and Kiro. The default
    # model comes from adapters/codebuddy/models.yaml, not from
    # the template, so the two cannot drift apart.
    codebuddy_settings_default = {
        "model": "claude-sonnet-5.5",
        "hooks": {
            "PreToolUse": [
                {
                    "matcher": "Write|Edit",
                    "hooks": [
                        {
                            "type": "command",
                            "command": "python3 \"$CODEBUDDY_PROJECT_DIR\""
                                       "/scripts/codebuddy_hook_translate.py",
                            "timeout": 30,
                        }
                    ],
                }
            ]
        },
    }
    codebuddy_settings = load_json_template(
        os.path.join(ADAPTERS, "codebuddy", "hooks-settings.json.tmpl"),
        codebuddy_settings_default)
    if codebuddy_models:
        codebuddy_settings["model"] = codebuddy_models.get(
            "default", "claude-sonnet-5.5")
    write_json(os.path.join(ROOT, ".codebuddy", "settings.json"),
               with_generated_key(codebuddy_settings))
