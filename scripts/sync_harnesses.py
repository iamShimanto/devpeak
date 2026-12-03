#!/usr/bin/env python3
"""Sync DevPeak core content into every harness view.

Layout (split 2026-12-02 — this file is the thin orchestrator; the
work lives in sibling modules, imported plainly the way run_evals.py
imports eval_matrix.py — when run as a script the script's own
directory is on sys.path, so plain sibling imports work):
  scripts/sync_common.py      paths, markers, adapter + group tables
  scripts/sync_io.py          file reads/writes, JSON/YAML helpers, prune
  scripts/sync_listings.py    core listings + command indexes
  scripts/sync_markers.py     frontmatter marker + model-tier transforms
  scripts/sync_builders.py    AGENTS.md / GEMINI.md / CLAUDE.md + per-file
                              builders (incl. the AGENTS_TEMPLATE text)
  scripts/sync_views_wave1.py shared, Claude, Gemini, commands, rules,
                              settings, Antigravity, Codex, Qoder, Kimi,
                              Zed views (the blocks of main(), verbatim)
  scripts/sync_views_wave2.py VS Code, Qwen, Trae, Kiro, root-file views
                              (the blocks of main(), verbatim)
  scripts/sync_views_wave3.py CodeBuddy view + settings, Grok
                              view + hooks, OpenClaw view and Pi
                              view + settings (the blocks
                              of main(), verbatim); later Wave 3
                              harnesses land here in landing order
  scripts/sync_views_kilo.py  Kilo Code view + project kilo.jsonc
                              (Wave 4, first harness); later Wave 4
                              harnesses land here in landing order
All public helpers are re-exported here, so `import sync_harnesses`
keeps working exactly as before.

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
  adapters/codebuddy/models.yaml
                              CodeBuddy model names by tier (checked
                              2026-12-02 from the vendor's measured
                              model lists — the list is dynamic per
                              account, see the file)
  adapters/codebuddy/adapter.yaml
                              CodeBuddy adapter notes (docs links,
                              commands dir YES, settings file YES,
                              hook = .codebuddy/settings.json)
  adapters/codebuddy/hooks-settings.json.tmpl
                              template for the generated
                              .codebuddy/settings.json
  adapters/grok/models.yaml  Grok model names by tier (checked
                              2026-12-02 from the official models
                              page — grok-4.7 is the flagship and
                              the coding agent's default; the
                              fast tier is the dedicated coding
                              model grok-build-0.1, see the file)
  adapters/grok/adapter.yaml Grok adapter notes (docs links,
                              commands dir YES per three
                              third-party references — xAI's own
                              docs do not document a project
                              .grok/commands/ dir, see the file;
                              no settings file, hook =
                              .grok/hooks/devpeak.json, model:
                              binding UNVERIFIED)
  adapters/grok/hooks.json.tmpl
                              template for the generated
                              .grok/hooks/devpeak.json
  adapters/openclaw/models.yaml
                              OpenClaw model names by tier (checked
                              2026-12-02 from the OpenClaw docs —
                              Anthropic refs provider/model: strong
                              anthropic/claude-opus-5-5, default
                              anthropic/claude-sonnet-5-5, fast
                              anthropic/claude-haiku-5-5, see the
                              file)
  adapters/openclaw/adapter.yaml
                              OpenClaw adapter notes (docs links,
                              skills dir ONLY — no agents, commands,
                              rules, settings or hook file: agents
                              are config roster entries, commands
                              are skill slash commands, rules reach
                              the agent only as the AGENTS.md roster,
                              the hook runs as a git pre-commit check;
                              model: binding VERIFIED at config level,
                              see the file)
  adapters/pi/models.yaml    Pi model names by tier (checked
                              2026-12-02 from Pi's own catalog
                              pi.dev/models — Anthropic refs
                              provider/modelId: strong
                              anthropic/claude-opus-5.5, default
                              anthropic/claude-sonnet-5.5, fast
                              anthropic/claude-haiku-5.5, see the
                              file)
  adapters/pi/adapter.yaml   Pi adapter notes (docs links, no
                              rules dir — Pi has no native rules
                              mechanism, rules reach it only as
                              the AGENTS.md roster; commands are
                              prompt templates in .pi/prompts/;
                              settings file YES (.pi/settings.json,
                              defaultModel + defaultProvider);
                              hook = a TypeScript extension
                              .pi/extensions/devpeak-secret-scan.ts
                              on tool_call, model: binding
                              VERIFIED from the shipped subagent
                              example's source, see the file)
  adapters/pi/devpeak-secret-scan.ts.tmpl
                              template for the generated
                              .pi/extensions/devpeak-secret-scan.ts
                              (copied verbatim by sync)
  adapters/adal/models.yaml  Adal model names by tier (checked
                              2026-12-02 from AdaL's own models
                              page docs.sylph.ai/getting-started/
                              models — refs are provider-model
                              slugs with a hyphen, NOT
                              provider/model: strong
                              anthropic-claude-opus-5-5, default
                              anthropic-claude-sonnet-5-5, fast
                              openai-gpt-6-luna, see the file)
  adapters/adal/adapter.yaml Adal adapter notes (docs links, no
                              agent file dir, no custom-command
                              dir, no rules dir and no project
                              settings file are documented —
                              skills only in .adal/skills/;
                              AGENTS.md read every turn; hook =
                              a PreToolUse entry in the USER's
                              ~/.adal/settings.json (template
                              adapters/adal/hooks-settings.json.
                              tmpl, merged by hand, NOT
                              generated); model: binding
                              UNVERIFIED — no agent-file surface
                              is documented at all, see the file)
  adapters/adal/hooks-settings.json.tmpl
                              template for the Adal PreToolUse
                              hook in ~/.adal/settings.json
                              (merged by the user by hand — sync
                              writes NO hook file for Adal)
  adapters/hermes/models.yaml
                              Hermes model names by tier (checked
                              2026-12-02 from Hermes's own
                              run-with-Nous-Portal guide
                              hermes-agent.nousresearch.com/docs/
                              guides/run-hermes-with-nous-portal
                              §5 — refs are provider/model slugs
                              with a slash: strong
                              anthropic/claude-opus-4.6, default
                              anthropic/claude-sonnet-4.6, fast
                              deepseek/deepseek-v3.2, see the file)
  adapters/hermes/adapter.yaml
                              Hermes adapter notes (docs links, no
                              agent file dir, no custom-command
                              dir, no rules dir and no project
                              settings file are documented —
                              skills only in .hermes/skills/;
                              AGENTS.md read at session start;
                              hook = a pre_tool_call entry in the
                              USER's ~/.hermes/config.yaml
                              (template adapters/hermes/
                              hooks-config.yaml.tmpl, merged by
                              hand, NOT generated); model: binding
                              UNVERIFIED — no agent-file surface
                              is documented at all, see the file)
  adapters/hermes/hooks-config.yaml.tmpl
                              template for the Hermes pre_tool_call
                              hook in ~/.hermes/config.yaml
                              (merged by the user by hand — sync
                              writes NO hook file for Hermes)
  adapters/kilocode/models.yaml
                              Kilo Code model names by tier
                              (CANDIDATE — see the file: `kilo
                              models anthropic` on the installed
                              7.8.40 returns "Provider not found:
                              anthropic" with no Anthropic key, so
                              the claude-*-5-5 ids are NOT verified
                              against the CLI's catalog; refs are
                              provider/model slugs with a slash:
                              strong anthropic/claude-opus-5-5,
                              default anthropic/claude-sonnet-5-5,
                              fast anthropic/claude-haiku-5-5)
  adapters/kilocode/adapter.yaml
                              Kilo Code adapter notes (docs links,
                              skills + agents + commands + rules +
                              project kilo.jsonc; `name:` is never
                              written — the agent name comes from
                              the filename; `mode: all` on every
                              agent; no `permission:` map is
                              generated; the hook runs as a git
                              pre-commit check — Kilo has NO
                              shell-hook system, the TypeScript
                              plugin is a separate later build;
                              project kilo.jsonc carries NO
                              secrets and NO `{env:...}` — a
                              project file containing one is
                              rejected as a whole)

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
  .codebuddy/skills/<name>/SKILL.md
                              same marker rule as .gemini/, .qoder/,
                              .kimi-code/, .zed/, .qwen/, .trae/ and
                              .kiro/: CodeBuddy's skills doc shows
                              SKILL.md starting with `---`
                              frontmatter carrying name: +
                              description:, so the shared .agents/
                              copy (leading HTML comment) would fail
                              the frontmatter parse. The .codebuddy
                              copy carries the same YAML-comment
                              marker.
  .codebuddy/agents/<name>.md same marker rule, frontmatter
                              model_tier replaced by the resolved
                              CodeBuddy model from
                              adapters/codebuddy/models.yaml
                              (CodeBuddy BINDS a model from the
                              agent's `model:` field, like Qwen,
                              Trae and Kiro — see
                              adapters/codebuddy/adapter.yaml). No
                              skills: injection: the field takes a
                              comma-separated list with no
                              documented glob form, and a 316-name
                              list per agent is unproven against
                              the CLI's parsing limits.
  .codebuddy/commands/<name>.md
                              core command file with the marker as a
                              YAML comment inside the frontmatter —
                              Markdown (CodeBuddy HAS a project-file
                              command mechanism, unlike Kimi/Trae/
                              Kiro); the core frontmatter fields
                              ride along verbatim
  .codebuddy/rules/*.md       frontmatter alwaysApply: true + the
                              generated marker on line 2; the rule
                              text itself is unchanged
  .codebuddy/settings.json    model from adapters/codebuddy/
                              models.yaml (default tier, plain
                              string) + hooks PreToolUse on
                              Write|Edit to
                              scripts/codebuddy_hook_translate.py
                              (timeout 30 s) — the translator maps
                              CodeBuddy's Write / Edit onto the
                              studio-check --qoder-hook event and
                              passes the exit code through (exit 2
                              blocks)
  (no CODEBUDDY.md — CodeBuddy reads AGENTS.md natively when no
  CODEBUDDY.md exists; generating one would shadow it)
  .grok/skills/<name>/SKILL.md
                              same marker rule as .gemini/, .qoder/,
                              .kimi-code/, .zed/, .qwen/, .trae/,
                              .kiro/ and .codebuddy/: Grok's skills
                              doc shows SKILL.md starting with
                              `---` frontmatter carrying name: +
                              description:, so the shared .agents/
                              copy (leading HTML comment) would fail
                              the frontmatter parse. The .grok copy
                              carries the same YAML-comment marker.
                              (Grok accepts `model`, `effort`,
                              `license` and `compatibility` in a
                              SKILL.md and does NOT apply them —
                              the core skill files carry none of
                              those, so nothing is lost.)
  .grok/agents/<name>.md     same marker rule, frontmatter
                              model_tier replaced by the resolved
                              Grok model from
                              adapters/grok/models.yaml. Whether
                              Grok BINDS a model from the agent's
                              `model:` field is UNVERIFIED from the
                              official docs (see
                              adapters/grok/adapter.yaml) — the
                              line is written (the Kimi precedent),
                              the binding is not claimed. No
                              skills: injection: no such field is
                              documented for Grok agent definitions.
  .grok/commands/<name>.md   core command file with the marker as a
                              YAML comment inside the frontmatter —
                              Markdown (Grok HAS a project-file
                              command mechanism on the evidence in
                              adapters/grok/adapter.yaml — three
                              third-party references agreeing on
                              .grok/commands/*.md; xAI's own docs
                              pages document skills-as-commands and
                              user-level ~/.agents/commands/
                              discovery, not this dir); the core
                              frontmatter fields ride along verbatim
  .grok/rules/*.md            plain Markdown with the HTML generated
                              header, the rule text unchanged
                              (Grok STRIPS frontmatter such as
                              globs or alwaysApply rather than
                              applying it, so no alwaysApply
                              builder — the Qoder/Kimi shape)
  .grok/hooks/devpeak.json    one PreToolUse hook, matcher
                              "Write|Edit|write|search_replace",
                              command
                              scripts/grok_hook_translate.py
                              through $GROK_WORKSPACE_ROOT, timeout
                              30 s — the translator maps Grok's
                              Write / Edit / write / search_replace
                              onto the studio-check --qoder-hook
                              event and passes the exit code through
                              (exit 2 blocks). Project hooks require
                              /hooks-trust on first open. No
                              .grok/settings.json — Grok has no
                              project settings file; the session
                              model comes from [models] default in
                              ~/.grok/config.toml, -m/--model,
                              /model, or GROK_DEFAULT_MODEL.
  (no GROK.md — Grok reads AGENTS.md natively; generating one
  would drift from the constitution)
  skills/<name>/SKILL.md      OpenClaw workspace skill root
                              (<workspace>/skills, highest precedence
                              — above <workspace>/.agents/skills):
                              same marker rule as .gemini/, .qoder/,
                              .kimi-code/, .zed/, .qwen/, .trae/,
                              .kiro/, .codebuddy/ and .grok/ —
                              OpenClaw's skill docs show SKILL.md
                              starting with `---` frontmatter
                              carrying name: + description:, the
                              frontmatter must start on line 1, and
                              the parser supports single-line keys
                              only, so the shared .agents/ copy
                              (leading HTML comment) would fail the
                              frontmatter parse and be silently
                              undiscovered. The skills/ copy carries
                              the same YAML-comment marker.
  (no .openclaw/ dir, no agents/commands/rules dirs, no
  OPENCLAW.md, no settings file, no hook file and no
  translator — OpenClaw agents are config roster entries in
  ~/.openclaw/openclaw.json, not files; it has no project-file
  command mechanism (skills ARE the slash commands, and every
  core command's chain names the skills it runs); it has no
  rules directory (AGENTS.md is read natively as the first
  bootstrap file, and the generated AGENTS.md carries the
  rules roster — the full rule text is a recorded gap, see
  adapters/openclaw/adapter.yaml); it has no project settings
  file (config is global); it has no PreToolUse / tool-call
  hook mechanism (internal hooks fire only on gateway
  lifecycle events), so the secret-scan hook runs as a git
  pre-commit check. The tier resolution lives in
  adapters/openclaw/models.yaml for the roster setup — the
  per-agent `model:` binding is VERIFIED at config level,
  but there is no agent file to write it into, so sync
  writes no model: line anywhere.)
  .pi/skills/<name>/SKILL.md  same marker rule as .gemini/, .qoder/,
                              .kimi-code/, .zed/, .qwen/, .trae/,
                              .kiro/, .codebuddy/ and .grok/ — Pi's
                              skills doc shows SKILL.md starting
                              with `---` frontmatter carrying
                              name: + description: (description is
                              REQUIRED — files without it are not
                              loaded), so the shared .agents/ copy
                              (leading HTML comment) would fail the
                              frontmatter parse and be silently
                              undiscovered. The .pi copy carries
                              the same YAML-comment marker.
  .pi/agents/<name>.md        same marker rule, frontmatter
                              model_tier replaced by the resolved
                              Pi model from adapters/pi/models.yaml.
                              The model: line BINDS here — verified
                              from the shipped subagent example's
                              source (index.ts passes the agent
                              file's model: as --model to the child
                              `pi` process; see
                              adapters/pi/adapter.yaml). No
                              skills: injection: no such field is
                              documented for Pi agent files. The
                              view is only live when the subagent
                              example extension (or an equivalent)
                              is installed and the dispatch passes
                              agentScope "project" / "both" — Pi
                              core has no built-in subagent tool.
  .pi/prompts/<name>.md       core command file with the marker as a
                              YAML comment inside the frontmatter —
                              prompt templates (Pi's command
                              mechanism; filename is the command
                              name). The core frontmatter fields
                              ride along verbatim — whether the
                              template loader ignores extra keys is
                              NOT documented (see
                              adapters/pi/adapter.yaml).
  (no .pi/rules/ — Pi has no native rules mechanism; rules
  reach it only as the AGENTS.md roster, exactly like
  OpenClaw. No PI.md — Pi reads AGENTS.md natively.)
  .pi/settings.json            defaultModel + defaultProvider from
                              adapters/pi/models.yaml (default tier
                              — anthropic/claude-sonnet-5.5). The
                              extension is NOT listed in settings
                              (auto-discovered from .pi/extensions/).
  .pi/extensions/devpeak-secret-scan.ts
                              the secret-scan hook as a TypeScript
                              extension (copied verbatim from
                              adapters/pi/devpeak-secret-scan.ts.tmpl):
                              pi.on("tool_call") for write / edit,
                              spawning scripts/pi_hook_translate.py
                              (exit 2 blocks, 25 s timeout). The
                              extension never throws — Pi's
                              fail-safe blocks the tool on a handler
                              error, so the extension is fail-open
                              by design. Project extensions need
                              trust on first open.
  .adal/skills/<name>/SKILL.md
                              same marker rule as .gemini/, .qoder/,
                              .kimi-code/, .zed/, .qwen/, .trae/,
                              .kiro/, .codebuddy/, .grok/ and .pi/ —
                              AdaL skills are "compatible with
                              Claude Code skills" (skills doc:
                              docs.sylph.ai/customize/
                              plugins-and-skills), so the shared
                              .agents/ copy (leading HTML comment)
                              would fail the frontmatter parse and
                              be silently undiscovered. The .adal
                              copy carries the same YAML-comment
                              marker. OPEN ITEM: the skills doc's
                              own example omits the `---` fences —
                              the `---` shape is used here on the
                              Claude Code compatibility evidence
                              (see adapters/adal/adapter.yaml).
  (no .adal/agents/ — no project agent-file dir is
  documented for AdaL; subagents are built-in delegation
  configured with the interactive /subagent command, so
  sync writes no agent files and no model: line anywhere
  (model: binding UNVERIFIED). No .adal/commands/ — no
  custom slash-command dir is documented; the loop runs by
  following the chain in AGENTS.md. No .adal/rules/ —
  AGENTS.md at the workspace root is read every turn. No
  .adal/settings.json — the model persists per project in
  the user's ~/.adal/settings.json. No hook file — AdaL
  loads hooks from ~/.adal/settings.json only, so the hook
  ships as adapters/adal/hooks-settings.json.tmpl, merged
  by hand. No ADAL.md — Adal reads AGENTS.md natively.)
  .hermes/skills/<name>/SKILL.md
                              same marker rule as .gemini/, .qoder/,
                              .kimi-code/, .zed/, .qwen/, .trae/,
                              .kiro/, .codebuddy/, .grok/, .pi/ and
                              .adal/ — Hermes skills are SKILL.md
                              files starting with `---`
                              frontmatter carrying name: +
                              description: (skills doc:
                              hermes-agent.nousresearch.com/docs/
                              user-guide/features/skills, "SKILL.md
                              Format"), and the loader's validator
                              requires `---` as the first bytes,
                              so the shared .agents/ copy (leading
                              HTML comment) would fail the
                              frontmatter parse and be silently
                              undiscovered. The .hermes copy
                              carries the same YAML-comment marker.
                              The view is FLAT
                              (.hermes/skills/<name>/SKILL.md) —
                              the skills doc's "Project-Local
                              Skills" lists the project dirs with
                              NO required category level (skills
                              are addressed by relative path; a
                              category folder is optional nesting)
                              and the core skills carry no
                              category field, so none is invented.
                              OPEN ITEM: project skills need one
                              `hermes skills trust` in the repo
                              before they load (see
                              adapters/hermes/adapter.yaml).
  (no .hermes/agents/ — no project agent-file dir is
  documented for Hermes; subagents are ANONYMOUS
  delegate_task children routed by ONE global setting,
  `delegation.provider` / `delegation.model` in
  ~/.hermes/config.yaml, so sync writes no agent files
  and no model: line anywhere (model: binding
  UNVERIFIED — there is no file to bind in). No
  .hermes/commands/ — no custom slash-command dir is
  documented (custom slash commands come from plugins);
  every installed skill IS a slash command, and the loop
  runs by following the chain in AGENTS.md. No
  .hermes/rules/ — Hermes has no native rules mechanism;
  AGENTS.md at the workspace root is read at session
  start. No .hermes/settings.json — all settings live in
  the user's ~/.hermes/config.yaml. No hook file —
  Hermes loads shell hooks from the `hooks:` block in
  ~/.hermes/config.yaml only, so the hook ships as
  adapters/hermes/hooks-config.yaml.tmpl, merged by hand.
  No HERMES.md — Hermes reads AGENTS.md natively, and a
  `.hermes.md` would OUTRANK it and shadow the
  constitution, so one is never generated.)
  .kilo/skills/<name>/SKILL.md
                              same marker rule as .gemini/, .qoder/,
                              .kimi-code/, .zed/, .qwen/, .trae/,
                              .kiro/, .codebuddy/, .grok/, .pi/,
                              .adal/ and .hermes/ — Kilo implements
                              Agent Skills natively and its
                              frontmatter parse needs `---` on line
                              1, so the shared .agents/ copy
                              (leading HTML comment) would fail the
                              frontmatter parse and be silently
                              undiscovered. PROVED 2026-12-03 with
                              the installed 7.8.40: `kilo debug
                              skill` in the repo listed 0 of the
                              316 core skills from the shared
                              copies, and a discriminating probe
                              showed a .agents/skills/ copy with
                              the header stripped loads while the
                              same copy with the header does not,
                              and a .kilo/skills/ copy with the
                              marker loads. The .kilo copy carries
                              the same YAML-comment marker.
  .kilo/agents/<name>.md      same marker rule, frontmatter
                              model_tier replaced by the resolved
                              Kilo model from
                              adapters/kilocode/models.yaml (Kilo
                              BINDS a model from the agent's
                              `model:` field — see
                              adapters/kilocode/adapter.yaml), the
                              core `name:` line stripped (the name
                              comes from the filename), and
                              `mode: all` after the model: line
                              (every core agent is both selectable
                              and delegable). No `permission:` map
                              is generated (no per-role derivation
                              exists in core/).
  .kilo/commands/<name>.md    workflows (Kilo's slash commands):
                              fresh frontmatter per command —
                              `description` (from core,
                              json.dumps-quoted), `agent` (the
                              FIRST agent: step in the core chain),
                              `model` (tier-resolved — the
                              per-workflow model binding); body =
                              the core command body verbatim (the
                              Chain table + steps). The core
                              frontmatter fields name:/cost:/
                              model_tier:/group: do not ride along.
  .kilo/rules/*.md            plain Markdown with the HTML generated
                              header, the rule text unchanged
                              (Kilo rule files carry NO frontmatter
                              — the Grok shape); every rule is ALSO
                              wired as an `instructions` entry in
                              the project .kilo/kilo.jsonc.
  .kilo/kilo.jsonc            project config, strict JSON: $schema,
                              `model` (the default-tier model),
                              `default_agent: "code"`, `instructions`
                              (one entry per rule file). NO secrets
                              and NO `{env:...}` — a project file
                              containing one is rejected as a whole.
  (no .kilo/plugin/ — the TypeScript secret-scan plugin is a
  separate later build, not a generated file; the hook runs as
  a git pre-commit check. No translator script — Kilo has no
  shell-hook system to translate for. No `.kilocodemodes`
  (legacy — agent-md only). No KILOCODE.md — Kilo reads
  AGENTS.md natively, so there is none.)
  AGENTS.md                    shared constitution; also the Qoder,
                              Kimi, Zed, VS Code / Copilot, Qwen Code,
                              Trae, Kiro, CodeBuddy, Grok, OpenClaw,
                              Pi, Adal and Hermes main file (all
                              thirteen read it natively)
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

import os
import sys

# Re-exports: every public helper other files import still lives here
# (the work moved to the sibling modules below). test_sync.py imports
# with_gemini_marker / with_yaml_comment_marker from this module.
from sync_common import (
    ADAPTERS,
    COMMAND_GROUPS,
    CORE_AGENTS,
    CORE_COMMANDS,
    CORE_HOOK,
    CORE_RULES,
    CORE_SKILLS,
    GENERATED_JSON,
    GENERATED_MD,
    GENERATED_YAML_COMMENT,
    HOOK_COMMAND,
    ROOT,
)
from sync_io import (
    load_json_template,
    load_simple_yaml,
    parse_frontmatter,
    prune_dir,
    read_text,
    with_generated_key,
    write_json,
    write_text,
)
from sync_listings import (
    build_commands_index,
    build_commands_quick_ref,
    grouped_command_bullets,
    list_agents,
    list_commands,
    list_rules,
    list_skills,
    roster_bullets,
)
from sync_markers import (
    add_kiro_resources,
    replace_model_tier,
    with_gemini_marker,
    with_yaml_comment_marker,
)
from sync_builders import (
    AGENTS_TEMPLATE,
    CLAUDE_FALLBACK,
    GEMINI_FALLBACK,
    build_agents_md,
    build_claude_md,
    build_codebuddy_rule,
    build_gemini_command_toml,
    build_gemini_md,
    build_kilo_agent,
    build_kilo_command,
    build_kiro_rule,
    build_trae_rule,
    build_vscode_instruction,
    build_vscode_prompt,
)
from sync_views_wave1 import (
    view_antigravity_hooks,
    view_claude_agents,
    view_claude_settings,
    view_codex_plugin,
    view_command_indexes,
    view_gemini,
    view_gemini_commands,
    view_gemini_settings,
    view_kimi,
    view_qoder,
    view_qoder_settings,
    view_shared_agents,
    view_shared_commands,
    view_shared_rules,
    view_shared_skills,
    view_zed_settings,
    view_zed_skills,
)
from sync_views_wave2 import (
    view_kiro,
    view_kiro_hooks,
    view_qwen,
    view_qwen_settings,
    view_root_files,
    view_trae,
    view_vscode,
    view_vscode_hooks,
)
from sync_views_wave3 import (
    view_adal,
    view_codebuddy,
    view_codebuddy_settings,
    view_grok,
    view_grok_hooks,
    view_hermes,
    view_openclaw,
    view_pi,
    view_pi_settings,
)
from sync_views_kilo import (
    view_kilocode,
    view_kilocode_config,
)

__all__ = [
    "ADAPTERS",
    "AGENTS_TEMPLATE",
    "CLAUDE_FALLBACK",
    "COMMAND_GROUPS",
    "CORE_AGENTS",
    "CORE_COMMANDS",
    "CORE_HOOK",
    "CORE_RULES",
    "CORE_SKILLS",
    "GEMINI_FALLBACK",
    "GENERATED_JSON",
    "GENERATED_MD",
    "GENERATED_YAML_COMMENT",
    "HOOK_COMMAND",
    "ROOT",
    "add_kiro_resources",
    "build_agents_md",
    "build_claude_md",
    "build_codebuddy_rule",
    "build_commands_index",
    "build_commands_quick_ref",
    "build_gemini_command_toml",
    "build_gemini_md",
    "build_kilo_agent",
    "build_kilo_command",
    "build_kiro_rule",
    "build_trae_rule",
    "build_vscode_instruction",
    "build_vscode_prompt",
    "grouped_command_bullets",
    "list_agents",
    "list_commands",
    "list_rules",
    "list_skills",
    "load_json_template",
    "load_simple_yaml",
    "main",
    "parse_frontmatter",
    "prune_dir",
    "read_text",
    "replace_model_tier",
    "roster_bullets",
    "view_adal",
    "view_antigravity_hooks",
    "view_claude_agents",
    "view_claude_settings",
    "view_codebuddy",
    "view_codebuddy_settings",
    "view_codex_plugin",
    "view_command_indexes",
    "view_gemini",
    "view_gemini_commands",
    "view_gemini_settings",
    "view_grok",
    "view_grok_hooks",
    "view_hermes",
    "view_kilocode",
    "view_kilocode_config",
    "view_kimi",
    "view_kiro",
    "view_kiro_hooks",
    "view_openclaw",
    "view_pi",
    "view_pi_settings",
    "view_qoder",
    "view_qoder_settings",
    "view_qwen",
    "view_qwen_settings",
    "view_root_files",
    "view_shared_agents",
    "view_shared_commands",
    "view_shared_rules",
    "view_shared_skills",
    "view_trae",
    "view_vscode",
    "view_vscode_hooks",
    "view_zed_settings",
    "view_zed_skills",
    "with_generated_key",
    "with_gemini_marker",
    "with_yaml_comment_marker",
    "write_json",
    "write_text",
]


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

    view_shared_skills(skills)
    view_claude_agents(agents)
    view_shared_agents(agents)
    gemini_models = view_gemini(agents, skills)
    view_shared_commands(commands)
    view_gemini_commands(commands)
    view_command_indexes(commands)
    view_shared_rules(rules)
    view_claude_settings()
    view_antigravity_hooks()
    view_codex_plugin(agents, skills, commands)
    view_gemini_settings(gemini_models)
    view_qoder(agents, skills, rules, commands)
    view_qoder_settings()
    view_kimi(agents, skills, rules)
    view_zed_skills(skills)
    view_zed_settings()
    view_vscode(agents, skills, rules, commands)
    view_vscode_hooks()
    qwen_models = view_qwen(agents, skills, rules, commands)
    view_qwen_settings(qwen_models)
    view_trae(agents, skills, rules)
    view_kiro(agents, skills, rules)
    view_kiro_hooks()
    codebuddy_models = view_codebuddy(agents, skills, rules, commands)
    view_codebuddy_settings(codebuddy_models)
    view_grok(agents, skills, rules, commands)
    view_grok_hooks()
    view_openclaw(agents, skills, rules, commands)
    pi_models = view_pi(agents, skills, rules, commands)
    view_pi_settings(pi_models)
    view_adal(agents, skills, rules, commands)
    view_hermes(agents, skills, rules, commands)
    kilo_models = view_kilocode(agents, skills, rules, commands)
    view_kilocode_config(kilo_models, rules)
    view_root_files(agents, skills, rules, commands, core_empty)

    print("sync: done — %d agents, %d skills, %d rules, %d commands "
          "from core/ into .claude/, .agents/, .codex-plugin/, .gemini/, "
          ".qoder/, .kimi-code/, .zed/, .github/, .qwen/, .trae/, .kiro/, "
          ".codebuddy/, .grok/, .pi/, .adal/, .hermes/, .kilo/ and skills/ (OpenClaw)"
          % (len(agents), len(skills), len(rules), len(commands)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
