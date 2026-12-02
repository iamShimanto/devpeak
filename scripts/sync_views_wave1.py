"""Wave 1 view functions for the sync_harnesses split.

Split out of scripts/sync_harnesses.py (2026-12-02): the blocks of
main() that write the shared, Claude, Gemini, commands, rules,
settings, Antigravity, Codex, Qoder, Kimi and Zed views. Each block
moved verbatim — only the indentation and the `def` line changed, and
view_gemini returns the gemini_models table its settings block needs.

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
from sync_builders import build_gemini_command_toml
from sync_listings import build_commands_index, build_commands_quick_ref
from sync_markers import (
    replace_model_tier,
    with_gemini_marker,
    with_yaml_comment_marker,
)


def view_shared_skills(skills):
    # --- skills: copied unchanged into both harness views (header added) ---
    for view in (".claude/skills", ".agents/skills"):
        for skill in skills:
            path = os.path.join(ROOT, view, skill["name"], "SKILL.md")
            write_text(path, GENERATED_MD + "\n" + skill["text"])
        prune_dir(os.path.join(ROOT, view),
                  {s["name"] for s in skills})


def view_claude_agents(agents):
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


def view_shared_agents(agents):
    # --- agents: shared .agents view (Antigravity + Codex + Cursor/OpenCode)
    for agent in agents:
        # strong tier -> model: pro, every other tier -> model: inherit
        model = "pro" if agent["tier"] == "strong" else "inherit"
        path = os.path.join(ROOT, ".agents", "agents", agent["file"])
        write_text(path, GENERATED_MD + "\n"
                   + replace_model_tier(agent["text"], model))
    prune_dir(os.path.join(ROOT, ".agents", "agents"),
              {a["file"] for a in agents})


def view_gemini(agents, skills):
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
    return gemini_models


def view_shared_commands(commands):
    # --- commands: copied unchanged into both harness views ---
    for view in (".claude/commands", ".agents/commands"):
        for command in commands:
            path = os.path.join(ROOT, view, command["file"])
            write_text(path, GENERATED_MD + "\n" + command["text"])
        prune_dir(os.path.join(ROOT, view),
                  {c["file"] for c in commands})


def view_gemini_commands(commands):
    # --- commands: Gemini CLI TOML view (.gemini/commands/) ---
    # One TOML per command; the prompt points at the canonical
    # .agents/commands/<name>.md — the words stay in core/.
    for command in commands:
        path = os.path.join(ROOT, ".gemini", "commands",
                            command["stem"] + ".toml")
        write_text(path, build_gemini_command_toml(command))
    prune_dir(os.path.join(ROOT, ".gemini", "commands"),
              {c["stem"] + ".toml" for c in commands})


def view_command_indexes(commands):
    # --- generated command indexes (from core/, never hand-edited) ---
    if commands:
        write_text(os.path.join(ROOT, "core", "commands", "INDEX.md"),
                   build_commands_index(commands))
        write_text(os.path.join(ROOT, "docs", "COMMANDS.md"),
                   build_commands_quick_ref(commands))


def view_shared_rules(rules):
    # --- rules: copied into the shared .agents view ---
    for rule in rules:
        path = os.path.join(ROOT, ".agents", "rules", rule["file"])
        write_text(path, GENERATED_MD + "\n" + rule["text"])
    prune_dir(os.path.join(ROOT, ".agents", "rules"),
              {r["file"] for r in rules})


def view_claude_settings():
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


def view_antigravity_hooks():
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


def view_codex_plugin(agents, skills, commands):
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


def view_gemini_settings(gemini_models):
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


def view_qoder(agents, skills, rules, commands):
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


def view_qoder_settings():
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


def view_kimi(agents, skills, rules):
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


def view_zed_skills(skills):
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


def view_zed_settings():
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
