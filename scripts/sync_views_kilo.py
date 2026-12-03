"""Kilo Code view for the sync_harnesses split.

New 2026-12-03 (Wave 4, first harness). Same pattern as the Wave 1/2/3
view siblings: one function per view surface, called from
scripts/sync_harnesses.py main().

Stdlib only.
"""

import os

from sync_builders import build_kilo_agent, build_kilo_command
from sync_common import ADAPTERS, GENERATED_MD, ROOT
from sync_io import (
    load_simple_yaml,
    parse_frontmatter,
    prune_dir,
    with_generated_key,
    write_json,
    write_text,
)
from sync_markers import with_yaml_comment_marker


def view_kilocode(agents, skills, rules, commands):
    # --- skills + agents + commands + rules: Kilo view (.kilo/) ---
    # Same marker rule as .gemini/, .qoder/, .kimi-code/, .zed/,
    # .qwen/, .trae/, .kiro/, .codebuddy/, .grok/, .pi/, .adal/ and
    # .hermes/ (see with_yaml_comment_marker): Kilo implements Agent
    # Skills natively (SKILL.md with YAML frontmatter + Markdown
    # body), and its frontmatter parse needs `---` on line 1 — so
    # the shared .agents/ copies (leading HTML comment) would fail
    # the parse and be silently undiscovered. PROVED 2026-12-03 with
    # the installed 7.8.40: `kilo debug skill` in the repo listed 0
    # of the 316 core skills (only the builtin kilo-config skill);
    # a discriminating probe in a scratch project then showed a
    # .agents/skills/ copy WITH the HTML header is NOT discovered,
    # the same skill with the header stripped IS discovered, and a
    # .kilo/skills/ copy with the YAML-comment marker IS discovered
    # — so the view carries its own .kilo/skills/ copies. Skills,
    # agents and commands get the YAML-comment marker; the files
    # still start with `---`. Agents are .kilo/agents/<name>.md with
    # the core `name:` line stripped (the name comes from the
    # filename), `model_tier:` replaced by the resolved Kilo model
    # (the binding — Kilo pins a model per agent in provider/model
    # format) and `mode: all` after it (build_kilo_agent); no
    # `permission:` map is generated (see adapters/kilocode/
    # adapter.yaml). Commands are .kilo/commands/<name>.md
    # workflows with fresh frontmatter (description + agent + model
    # — build_kilo_command); the core frontmatter fields name:/
    # cost:/model_tier:/group: do not ride along. Rules are plain
    # Markdown with no frontmatter — they carry the HTML header
    # like the shared view (the Grok shape), with the rule text
    # unchanged — and are ALSO wired as `instructions` entries in
    # the project .kilo/kilo.jsonc (view_kilocode_config). Kilo
    # reads AGENTS.md natively at the project root, so there is no
    # KILOCODE.md — generating one would drift from the
    # constitution. There is NO .kilo/plugin/ yet (the TypeScript
    # secret-scan plugin is a separate later build) and NO
    # translator script (Kilo has no shell-hook system to
    # translate for) — the hook runs as a git pre-commit check
    # (hook_mode kilo-precommit). Legacy `.kilocodemodes` is NOT
    # generated (agent-md only). Returns the tier table: the
    # config function needs the default tier for the model.
    for skill in skills:
        path = os.path.join(ROOT, ".kilo", "skills", skill["name"],
                            "SKILL.md")
        write_text(path, with_yaml_comment_marker(skill["text"]))
    prune_dir(os.path.join(ROOT, ".kilo", "skills"),
              {s["name"] for s in skills})
    kilo_models = load_simple_yaml(
        os.path.join(ADAPTERS, "kilocode", "models.yaml"))
    if agents and not kilo_models:
        print("sync: WARNING — adapters/kilocode/models.yaml missing or "
              "empty; no .kilo/agents files written.")
    for agent in agents:
        model = kilo_models.get(agent["tier"])
        if not model:
            print("sync: WARNING — no Kilo model for tier %r (agent "
                  "%s); skipped .kilo/agents/%s"
                  % (agent["tier"], agent["name"], agent["file"]))
            continue
        path = os.path.join(ROOT, ".kilo", "agents", agent["file"])
        write_text(path, build_kilo_agent(agent["text"], model))
    prune_dir(os.path.join(ROOT, ".kilo", "agents"),
              {a["file"] for a in agents if a["tier"] in kilo_models})
    written_commands = set()
    for command in commands:
        fm, _body = parse_frontmatter(command["text"])
        model = kilo_models.get(fm.get("model_tier", ""))
        if not model:
            print("sync: WARNING — no Kilo model for tier %r (command "
                  "%s); skipped .kilo/commands/%s"
                  % (fm.get("model_tier", ""), command["name"],
                     command["file"]))
            continue
        path = os.path.join(ROOT, ".kilo", "commands",
                            command["file"])
        write_text(path, build_kilo_command(command, model))
        written_commands.add(command["file"])
    prune_dir(os.path.join(ROOT, ".kilo", "commands"), written_commands)
    for rule in rules:
        path = os.path.join(ROOT, ".kilo", "rules", rule["file"])
        write_text(path, GENERATED_MD + "\n" + rule["text"])
    prune_dir(os.path.join(ROOT, ".kilo", "rules"),
              {r["file"] for r in rules})
    return kilo_models


def view_kilocode_config(kilo_models, rules):
    # --- .kilo/kilo.jsonc: project config ---
    # Shape follows the installed CLI's own bundled kilo-config
    # skill (the authoritative config reference on 7.8.40):
    # $schema, `model` (the default-tier model from
    # adapters/kilocode/models.yaml — Kilo refs are always
    # provider/model), `default_agent: "code"` (Kilo's own
    # built-in default primary agent), `instructions` (one entry
    # per rule file, .kilo/rules/<name>.md — relative paths
    # resolve against the project root, proved with `kilo debug
    # config` on 7.8.40). Written as STRICT JSON (a valid JSONC
    # subset) via write_json, with the $generated marker first:
    # `kilo debug config` accepts the $generated key silently
    # (proved 2026-12-03 — exit 0, no error or warning, the
    # key is stripped from the resolved output). NO secrets and
    # NO `{env:...}` anywhere in the file — a project kilo.jsonc
    # containing any `{env:...}` reference is REJECTED as a
    # whole (its model and permission rules silently stop
    # applying), so provider config lives ONLY in the global
    # ~/.config/kilo/kilo.jsonc (see adapters/kilocode/
    # adapter.yaml). No `permission:` block either (a
    # user-level choice, not derivable from core/). The model
    # key is omitted when the default tier is unresolvable
    # (an empty-string model would be an invalid ref) — the
    # warning names the gap instead of writing a lie.
    config = {"$schema": "https://app.kilo.ai/config.json"}
    default_model = kilo_models.get("default", "") if kilo_models \
        else ""
    if default_model:
        config["model"] = default_model
    else:
        print("sync: WARNING — adapters/kilocode/models.yaml has no "
              "default tier; .kilo/kilo.jsonc written without a "
              "model.")
    config["default_agent"] = "code"
    config["instructions"] = [".kilo/rules/%s" % rule["file"]
                              for rule in rules]
    write_json(os.path.join(ROOT, ".kilo", "kilo.jsonc"),
               with_generated_key(config))
