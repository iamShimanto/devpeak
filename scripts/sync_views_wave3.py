"""Wave 3 view functions for the sync_harnesses split.

New module for Wave 3 (2026-12-02): the functions that write the
CodeBuddy view and its settings file, following the Wave 2
module's shape (plain sibling imports, stdlib only, one function
per view block, the settings function returning the models table
its settings block needs). Later Wave 3 harnesses (Grok,
OpenClaw, Pi, Adal, Hermes) land here the same way, one function
per harness, in landing order — Grok landed second, OpenClaw
third (skills only: OpenClaw has no agent, command, rule or
settings file surface — see adapters/openclaw/adapter.yaml),
Pi fourth (skills, agents, prompt templates, settings.json and
a TypeScript extension; no rules dir — Pi has no native rules
mechanism, rules reach it only as the AGENTS.md roster — see
adapters/pi/adapter.yaml), Adal fifth (skills only: no agent
file dir, no custom-command dir, no rules dir and no project
settings file are documented for AdaL — see
adapters/adal/adapter.yaml; the hook lives in the user's
~/.adal/settings.json, not in a generated file), Hermes sixth
(skills only: no agent file dir, no custom-command dir, no
rules dir and no project settings file are documented for
Hermes — see adapters/hermes/adapter.yaml; the hook lives in
the user's ~/.hermes/config.yaml, not in a generated file).

Stdlib only.
"""

import os

from sync_common import ADAPTERS, GENERATED_MD, ROOT
from sync_io import (
    load_json_template,
    load_simple_yaml,
    prune_dir,
    read_text,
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


def view_grok(agents, skills, rules, commands):
    # --- skills + agents + commands + rules: Grok view (.grok/) ---
    # Same marker rule as .gemini/, .qoder/, .kimi-code/, .zed/,
    # .qwen/, .trae/, .kiro/ and .codebuddy/ (see
    # with_yaml_comment_marker): Grok's skills doc shows
    # .grok/skills/<name>/SKILL.md starting with `---`
    # frontmatter carrying name: + description:, and the
    # xai-grok-agent crate parses an agent definition as "a
    # Markdown file with YAML frontmatter" (.grok/agents/<name>.md
    # — name: + description: required, tools: + disallowedTools:
    # in the source's own frontmatter example), so the shared
    # .agents/ copies (leading HTML comment) would fail the
    # frontmatter parse and be silently undiscovered. Skills and
    # agents get the YAML-comment marker; commands too (core
    # command files start with frontmatter, and Grok commands are
    # Markdown — the extra core frontmatter fields name:/cost:/
    # model_tier:/group: ride along verbatim, see
    # adapters/grok/adapter.yaml; Grok's skills doc says extra
    # keys are ignored). Rules are plain Markdown with no
    # frontmatter — Grok STRIPS frontmatter such as globs or
    # alwaysApply rather than applying it (project-rules doc) —
    # so they carry the HTML header like the shared view (the
    # Qoder/Kimi shape), with the rule text unchanged. Grok reads
    # AGENTS.md natively (the AGENTS.md family is walked from
    # cwd to the repo root), so there is no GROK.md — generating
    # one would drift from the constitution. Agents do NOT get a
    # skills: injection: no such field is documented for Grok
    # agent definitions, and the main session auto-invokes skills
    # by description. The model: line IS written (replace_model_
    # tier, the Kimi precedent — Kimi's files carry model: even
    # though Kimi ignores it): whether Grok BINDS a subagent
    # model from it is UNVERIFIED from the official docs (the
    # skills doc says SKILL.md model: is accepted but NOT
    # applied; the subagents doc lists no frontmatter fields at
    # all), so the adapter records the gap and the test pins the
    # line's presence, not a binding claim.
    for skill in skills:
        path = os.path.join(ROOT, ".grok", "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_yaml_comment_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, ".grok", "skills"),
              {s["name"] for s in skills})
    grok_models = load_simple_yaml(
        os.path.join(ADAPTERS, "grok", "models.yaml"))
    if agents and not grok_models:
        print("sync: WARNING — adapters/grok/models.yaml missing or "
              "empty; no .grok/agents files written.")
    for agent in agents:
        model = grok_models.get(agent["tier"])
        if not model:
            print("sync: WARNING — no Grok model for tier %r (agent "
                  "%s); skipped .grok/agents/%s"
                  % (agent["tier"], agent["name"], agent["file"]))
            continue
        path = os.path.join(ROOT, ".grok", "agents", agent["file"])
        write_text(path, with_yaml_comment_marker(
            replace_model_tier(agent["text"], model)))
    prune_dir(os.path.join(ROOT, ".grok", "agents"),
              {a["file"] for a in agents if a["tier"] in grok_models})
    for command in commands:
        path = os.path.join(ROOT, ".grok", "commands",
                            command["file"])
        write_text(path, with_yaml_comment_marker(command["text"]))
    prune_dir(os.path.join(ROOT, ".grok", "commands"),
              {c["file"] for c in commands})
    for rule in rules:
        path = os.path.join(ROOT, ".grok", "rules", rule["file"])
        write_text(path, GENERATED_MD + "\n" + rule["text"])
    prune_dir(os.path.join(ROOT, ".grok", "rules"),
              {r["file"] for r in rules})


def view_grok_hooks():
    # --- Grok hook file from its adapter template ---
    # Shape follows Grok's hooks doc: hooks are JSON files, one
    # per file under .grok/hooks/ (project scope — requires
    # /hooks-trust on first open) or ~/.grok/hooks/ (personal).
    # The file keys hooks by event; each entry carries a regex
    # matcher over tool names and a hooks[] array of command
    # entries. The matcher names both vocabularies: the Claude
    # names Write|Edit (mapped to Grok's automatically, per the
    # doc — "Write" matches Write and NotebookWrite, "Edit"
    # matches Edit and NotebookEdit) AND Grok's native tools
    # `write` and `search_replace` (the regex is case-sensitive
    # in the CodeBuddy precedent, so "Write" does not match
    # "write"; if Grok's matcher is case-insensitive the extra
    # alternatives are harmless). The hook command names the
    # translator through $GROK_WORKSPACE_ROOT (the hooks doc's
    # own env list — every hook process receives it). Timeout is
    # in SECONDS (PreToolUse default is 5 s; 30 is set
    # explicitly, matching Claude Code, Qoder, Qwen, Kiro and
    # CodeBuddy). There is NO model in this file and no
    # settings function: Grok has no project settings file —
    # the session model comes from [models] default in
    # ~/.grok/config.toml, -m/--model, /model, or
    # GROK_DEFAULT_MODEL. "failClosed" is deliberately NOT set
    # (see adapters/grok/adapter.yaml): the studio's translators
    # are fail-open by design.
    grok_hook_default = {
        "hooks": {
            "PreToolUse": [
                {
                    "matcher": "Write|Edit|write|search_replace",
                    "hooks": [
                        {
                            "type": "command",
                            "command": "python3 \"$GROK_WORKSPACE_ROOT\""
                                       "/scripts/grok_hook_translate.py",
                            "timeout": 30,
                        }
                    ],
                }
            ]
        },
    }
    grok_hook = load_json_template(
        os.path.join(ADAPTERS, "grok", "hooks.json.tmpl"),
        grok_hook_default)
    write_json(os.path.join(ROOT, ".grok", "hooks", "devpeak.json"),
               with_generated_key(grok_hook))


def view_openclaw(agents, skills, rules, commands):
    # --- skills only: OpenClaw view (skills/) ---
    # OpenClaw is a gateway, not a terminal loop, and its file
    # surface is skills only. The view is the workspace skill
    # root <workspace>/skills — repo-root skills/ when the repo
    # is the agent's workspace — the HIGHEST-precedence root,
    # above <workspace>/.agents/skills (precedence 2), so the
    # copies win on clash with the shared view anyway. Same
    # marker rule as .gemini/, .qoder/, .kimi-code/, .zed/,
    # .qwen/, .trae/, .kiro/, .codebuddy/ and .grok/ (see
    # with_yaml_comment_marker): OpenClaw's skill docs show
    # SKILL.md starting with `---` frontmatter carrying name: +
    # description:, the frontmatter must start on line 1 (no
    # blank lines before the opening `---` — any YAML error
    # silently prevents loading), and the parser supports
    # single-line frontmatter keys only — so the shared .agents/
    # copies (leading HTML comment) would fail the frontmatter
    # parse and be silently undiscovered. Skills get the
    # YAML-comment marker; the file still starts with `---`.
    # There are NO agent files: OpenClaw agents are config
    # roster entries (agents.entries.<id> in
    # ~/.openclaw/openclaw.json, created with `openclaw agents
    # add`), not Markdown — the `agents`, `rules` and
    # `commands` arguments are accepted for the common
    # signature and deliberately unused. There is NO commands
    # dir (no project-file command mechanism — skills ARE the
    # slash commands via user-invocable, and every core
    # command's chain names the skills it runs, which the
    # studio test proves resolve to dirs in skills/) and NO
    # rules dir (no rules directory exists — OpenClaw reads
    # AGENTS.md natively as the first bootstrap file, and the
    # generated AGENTS.md carries the rules roster; the full
    # rule text is a recorded gap, see
    # adapters/openclaw/adapter.yaml). There is NO settings
    # file and NO .openclaw/ dir (config is global, in
    # ~/.openclaw/openclaw.json), and NO hook file or
    # translator: OpenClaw has no PreToolUse / tool-call hook
    # mechanism (internal hooks fire only on gateway lifecycle
    # events; blocking a tool call needs a typed plugin hook,
    # which is plugin code, not a generated file) — the
    # secret-scan hook runs as a git pre-commit check
    # (hook_mode openclaw-precommit). The models table is
    # loaded only to guard the adapter: the tier resolution
    # lives in adapters/openclaw/models.yaml for the roster
    # setup (`openclaw agents add <id> --model <ref>`), and a
    # missing or tier-less file warns here rather than failing
    # silently. Returns nothing: there is no settings/hooks
    # function that needs the table (the dead-return lesson —
    # the coordinator removed a dead `return grok_models` on
    # the Grok landing).
    for skill in skills:
        path = os.path.join(ROOT, "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_yaml_comment_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, "skills"),
              {s["name"] for s in skills})
    openclaw_models = load_simple_yaml(
        os.path.join(ADAPTERS, "openclaw", "models.yaml"))
    if not openclaw_models or not all(
            tier in openclaw_models
            for tier in ("strong", "default", "fast")):
        print("sync: WARNING — adapters/openclaw/models.yaml missing "
              "or does not map all three tiers; the roster setup "
              "in docs/INSTALL-OPENCLAW.md has no tier resolution.")


def view_pi(agents, skills, rules, commands):
    # --- skills + agents + commands: Pi view (.pi/) ---
    # Same marker rule as .gemini/, .qoder/, .kimi-code/, .zed/,
    # .qwen/, .trae/, .kiro/, .codebuddy/ and .grok/ (see
    # with_yaml_comment_marker): Pi's skills doc shows
    # .pi/skills/<name>/SKILL.md starting with `---`
    # frontmatter carrying name: + description: (description
    # is REQUIRED — files without it are not loaded), and the
    # shipped subagent example reads agent files as "Markdown
    # with YAML frontmatter" (.pi/agents/<name>.md — name: +
    # description: required, files missing either are skipped),
    # so the shared .agents/ copies (leading HTML comment)
    # would fail the frontmatter parse and be silently
    # undiscovered. Skills and agents get the YAML-comment
    # marker; commands too — Pi commands are prompt templates
    # (.pi/prompts/<name>.md, filename is the command name),
    # and the core command files start with frontmatter, so
    # the extra core frontmatter fields name:/cost:/
    # model_tier:/group: ride along verbatim (see
    # adapters/pi/adapter.yaml — whether the template loader
    # ignores extra keys is NOT documented; if the real CLI
    # rejects them, the view must be rebuilt with
    # description-only frontmatter). There is NO rules dir:
    # Pi has no native rules mechanism (dirs.rules is null in
    # the adapter) — AGENTS.md / CLAUDE.md context files are
    # loaded from the agent dir, working dir and parents, so
    # the `rules` argument is accepted for the common
    # signature and deliberately unused; the rules reach Pi
    # only as the AGENTS.md roster, exactly like OpenClaw.
    # Pi reads AGENTS.md natively, so there is no PI.md —
    # generating one would drift from the constitution.
    # Agents do NOT get a skills: injection: no such field is
    # documented for Pi agent files; the subagent inherits
    # the session's skills. The model: line IS written
    # (replace_model_tier) — and unlike Grok, the binding IS
    # verified from the official source: the shipped subagent
    # example's index.ts passes the agent file's model: as
    # --model to the child `pi` process (see
    # adapters/pi/adapter.yaml). The extension file is copied
    # verbatim from adapters/pi/devpeak-secret-scan.ts.tmpl
    # (the template carries the // DO NOT EDIT header); the
    # subagent example extension itself is NOT copied here —
    # Pi core has no built-in subagent tool, so the .pi/agents/
    # files are only live when that extension (or an
    # equivalent) is installed and the dispatch passes
    # agentScope "project" / "both" (recorded in the adapter).
    for skill in skills:
        path = os.path.join(ROOT, ".pi", "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_yaml_comment_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, ".pi", "skills"),
              {s["name"] for s in skills})
    pi_models = load_simple_yaml(
        os.path.join(ADAPTERS, "pi", "models.yaml"))
    if agents and not pi_models:
        print("sync: WARNING — adapters/pi/models.yaml missing or "
              "empty; no .pi/agents files written.")
    for agent in agents:
        model = pi_models.get(agent["tier"])
        if not model:
            print("sync: WARNING — no Pi model for tier %r (agent "
                  "%s); skipped .pi/agents/%s"
                  % (agent["tier"], agent["name"], agent["file"]))
            continue
        path = os.path.join(ROOT, ".pi", "agents", agent["file"])
        write_text(path, with_yaml_comment_marker(
            replace_model_tier(agent["text"], model)))
    prune_dir(os.path.join(ROOT, ".pi", "agents"),
              {a["file"] for a in agents if a["tier"] in pi_models})
    for command in commands:
        path = os.path.join(ROOT, ".pi", "prompts",
                            command["file"])
        write_text(path, with_yaml_comment_marker(command["text"]))
    prune_dir(os.path.join(ROOT, ".pi", "prompts"),
              {c["file"] for c in commands})
    extension_path = os.path.join(ROOT, ".pi", "extensions",
                                  "devpeak-secret-scan.ts")
    write_text(extension_path, read_text(os.path.join(
        ADAPTERS, "pi", "devpeak-secret-scan.ts.tmpl")))
    prune_dir(os.path.join(ROOT, ".pi", "extensions"),
              {"devpeak-secret-scan.ts"})
    return pi_models


def view_pi_settings(pi_models):
    # --- Pi settings.json from its adapter models ---
    # Shape follows Pi's settings doc: defaultModel is the
    # startup model id (a provider/modelId string) and
    # defaultProvider the provider it belongs to, both derived
    # from adapters/pi/models.yaml — the default tier's model
    # is the session default, so the two cannot drift apart.
    # The extension is NOT listed here: Pi auto-discovers
    # extensions from .pi/extensions/ (project, trusted), and
    # listing it risks a double load. There is no hook entry
    # in this file: the hook IS the extension (see view_pi).
    # Returns nothing: the models table is loaded by view_pi
    # and passed in, and no caller needs it back (the
    # dead-return lesson — the coordinator removed a dead
    # `return grok_models` on the Grok landing).
    pi_settings = {
        "defaultModel": "anthropic/claude-sonnet-5.5",
        "defaultProvider": "anthropic",
    }
    if pi_models:
        default_model = pi_models.get("default")
        if default_model:
            pi_settings["defaultModel"] = default_model
            pi_settings["defaultProvider"] = default_model.split(
                "/", 1)[0]
    write_json(os.path.join(ROOT, ".pi", "settings.json"),
               with_generated_key(pi_settings))


def view_adal(agents, skills, rules, commands):
    # --- skills: Adal view (.adal/) ---
    # Skills only. Same marker rule as .gemini/, .qoder/,
    # .kimi-code/, .zed/, .qwen/, .trae/, .kiro/, .codebuddy/,
    # .grok/ and .pi/ (see with_yaml_comment_marker): AdaL
    # skills are "compatible with Claude Code skills" — "You
    # can use any Claude Code skill repository with AdaL"
    # (skills doc: docs.sylph.ai/customize/plugins-and-skills),
    # and every Claude Code skill file carries `---`
    # frontmatter with name: + description:, so the shared
    # .agents/ copies (leading HTML comment) would fail the
    # frontmatter parse and the skills would be silently
    # undiscovered. The skills get the YAML-comment marker.
    # OPEN ITEM (re-probe with the real CLI): the skills doc's
    # own SKILL.md example shows the name:/description: lines
    # with NO `---` fences around them — the `---` shape is
    # used here on the Claude Code compatibility evidence
    # (see adapters/adal/adapter.yaml); if the real CLI
    # rejects it, rebuild the view to the doc's bare shape.
    # AdaL loads skills from ~/.adal/skills/ (personal),
    # .adal/skills/ (project) and ~/.adal/plugin-cache/
    # (plugins) — NOT from .agents/skills/ — so its own
    # copies are required, not optional. No description
    # length cap is documented for AdaL skills; the longest
    # core description was measured during landing — 227
    # chars (pentest-run), 0 of 316 over any cap Pi's
    # 1024-char cap would impose.
    # There is NO agents dir: no project agent-file dir is
    # documented for AdaL (subagents are built-in delegation
    # configured with the interactive /subagent command —
    # see adapters/adal/adapter.yaml), so the `agents`
    # argument is accepted for the common signature and
    # deliberately unused, and no `model:` line is written
    # anywhere — whether a subagent's model can be pinned
    # per agent is UNVERIFIED, and the tier resolution lives
    # only in adapters/adal/models.yaml for /model and -m.
    # There is NO commands dir: no custom slash-command dir
    # is documented for AdaL (the slash-commands doc lists
    # built-ins only), so the `commands` argument is accepted
    # and deliberately unused — the loop runs by following
    # the chain in AGENTS.md. There is NO rules dir: AGENTS.md
    # at the workspace root is read every turn, so the
    # `rules` argument is accepted and deliberately unused —
    # the rules reach AdaL only as the AGENTS.md roster,
    # exactly like OpenClaw and Pi. There is NO settings
    # file: the model and permission mode persist per project
    # under that folder's entry in ~/.adal/settings.json
    # (user scope), so there is nothing to generate — and
    # there is NO hook file either: AdaL loads hooks from
    # ~/.adal/settings.json only (project/plugin hook scopes
    # are not available), so the hook ships as the
    # adapters/adal/hooks-settings.json.tmpl snippet the user
    # merges into ~/.adal/settings.json and NOT as a
    # generated file. Adal reads AGENTS.md natively, so there
    # is no ADAL.md — generating one would drift from the
    # constitution.
    # The models table is loaded only to guard the adapter —
    # a missing or tier-incomplete models.yaml warns, the
    # OpenClaw precedent — and nothing is returned: no
    # settings function consumes the table and no caller
    # needs it back (the dead-return lesson).
    for skill in skills:
        path = os.path.join(ROOT, ".adal", "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_yaml_comment_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, ".adal", "skills"),
              {s["name"] for s in skills})
    adal_models = load_simple_yaml(
        os.path.join(ADAPTERS, "adal", "models.yaml"))
    if not adal_models or not all(
            tier in adal_models for tier in ("strong", "default",
                                             "fast")):
        print("sync: WARNING — adapters/adal/models.yaml missing "
              "or tier-incomplete; the .adal/skills view was "
              "still written (skills carry no model refs).")


def view_hermes(agents, skills, rules, commands):
    # --- skills: Hermes view (.hermes/) ---
    # Skills only. Same marker rule as .gemini/, .qoder/,
    # .kimi-code/, .zed/, .qwen/, .trae/, .kiro/, .codebuddy/,
    # .grok/, .pi/ and .adal/ (see with_yaml_comment_marker):
    # Hermes skills are SKILL.md files starting with `---`
    # frontmatter carrying name: + description: (skills doc:
    # hermes-agent.nousresearch.com/docs/user-guide/features/
    # skills, "SKILL.md Format" — name: + description: are
    # the only two required fields), and the loader's
    # validator (tools/skill_manager_tool.py::
    # _validate_frontmatter) requires `---` as the first
    # bytes — so the shared .agents/ copies (leading HTML
    # comment) would fail the frontmatter parse and the
    # skills would be silently undiscovered. The skills get
    # the YAML-comment marker.
    # FLAT, not category-nested: the skills doc's
    # "Project-Local Skills" lists the project dirs as
    # <project-root>/.hermes/skills/ and
    # <project-root>/.agents/skills/ with NO required
    # category level — skills are addressed by relative
    # path inside the skills dir (the duplicate-name
    # section: `a/one` vs `b/two`, `productivity/xdup`),
    # and a category folder is OPTIONAL nesting (the
    # bundled catalog groups by category; the core skills
    # carry no category field, so none is invented here).
    # Hermes loads project skills from .hermes/skills/
    # (Hermes-native, highest precedence: project > local
    # ~/.hermes/skills/ > skills.create_dir >
    # external_dirs) — NOT from .agents/skills/ as a
    # Hermes view (that path is the shared cross-tool view,
    # which Hermes also scans, but its own copies are
    # required, not optional). One gate, recorded not
    # hidden: project skills do NOT auto-load from an
    # arbitrary cloned repo — the first run shows "run
    # `hermes skills trust` to enable them", trust is
    # stored in skills.trusted_project_dirs in
    # ~/.hermes/config.yaml, and cron / API / ACP never
    # auto-trust — so the view is only live after one
    # `hermes skills trust` in the repo (INSTALL-HERMES.md
    # step 5). Description cap: the validator ceiling is
    # 1024 chars (the ≤60-char rule is the house
    # authoring standard, NOT the loader cap — the /learn
    # section calls it "the house authoring standards");
    # the longest core description was measured during
    # landing — 227 chars (pentest-run), 0 of 316 over
    # 1024. Full SKILL.md size cap is 100,000 chars
    # enforced (MAX_SKILL_CONTENT_CHARS); the largest
    # core skill file was measured during landing —
    # 60,379 bytes (studio-help) — 0 of 316 over the cap.
    # Every installed skill is automatically a slash
    # command (`/skill-name`, up to 5 chained).
    # There is NO agents dir: no project agent-file dir
    # is documented for Hermes — subagents are ANONYMOUS
    # `delegate_task` children (no `role` parameter) routed
    # by ONE global setting, `delegation.provider` /
    # `delegation.model` in ~/.hermes/config.yaml — so the
    # `agents` argument is accepted for the common
    # signature and deliberately unused, and no `model:`
    # line is written anywhere — whether a per-agent
    # `model:` binds is UNVERIFIED (there is no file to
    # bind in), and the tier resolution lives only in
    # adapters/hermes/models.yaml for `model.default`
    # (session) and `delegation.model` (subagents). Bots
    # ARE the named-agent surface, but their model pin
    # lives in a user profile dir under
    # ~/.hermes/profiles/<name>/, created via the Desktop
    # New Agent dialog — sync writes no bot profiles.
    # There is NO commands dir: no custom slash-command
    # dir is documented for Hermes (custom slash commands
    # come from plugins, `ctx.register_command`), so the
    # `commands` argument is accepted and deliberately
    # unused — the commands surface IS the skills dir
    # (every installed skill is a slash command), and the
    # loop runs by following the chain in AGENTS.md.
    # There is NO rules dir: Hermes has no native rules
    # mechanism (no per-rule file dir is documented — the
    # context-files doc lists only project context files),
    # so the `rules` argument is accepted and deliberately
    # unused — the rules reach Hermes only as the
    # AGENTS.md roster, exactly like OpenClaw, Pi and
    # Adal. Hermes reads AGENTS.md natively (one project
    # instructions file per session — first match wins:
    # .hermes.md -> AGENTS.override.md -> AGENTS.md ->
    # CLAUDE.md -> .cursorrules), so there is no
    # HERMES.md — and do NOT generate a `.hermes.md`: it
    # outranks AGENTS.md and would shadow the
    # constitution. There is NO settings file: all
    # settings live in the user profile
    # (~/.hermes/config.yaml + ~/.hermes/.env), so there
    # is nothing to generate — and there is NO hook file
    # either: Hermes loads shell hooks from the `hooks:`
    # block in ~/.hermes/config.yaml only, so the hook
    # ships as the adapters/hermes/hooks-config.yaml.tmpl
    # snippet the user merges into ~/.hermes/config.yaml
    # and NOT as a generated file.
    # The models table is loaded only to guard the adapter —
    # a missing or tier-incomplete models.yaml warns, the
    # OpenClaw precedent — and nothing is returned: no
    # settings function consumes the table and no caller
    # needs it back (the dead-return lesson).
    for skill in skills:
        path = os.path.join(ROOT, ".hermes", "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_yaml_comment_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, ".hermes", "skills"),
              {s["name"] for s in skills})
    hermes_models = load_simple_yaml(
        os.path.join(ADAPTERS, "hermes", "models.yaml"))
    if not hermes_models or not all(
            tier in hermes_models for tier in ("strong", "default",
                                               "fast")):
        print("sync: WARNING — adapters/hermes/models.yaml missing "
              "or tier-incomplete; the .hermes/skills view was "
              "still written (skills carry no model refs).")
