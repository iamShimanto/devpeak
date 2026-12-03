# DevPeak

[![Validate](https://github.com/iamShimanto/devpeak/actions/workflows/validate.yml/badge.svg)](https://github.com/iamShimanto/devpeak/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version 1.0.0](https://img.shields.io/badge/version-1.0.0-blue.svg)](CHANGELOG.md)

DevPeak is an open-source AI development studio: one install turns the
harness you already use into a small software team that plans, builds,
tests, reviews and ships real development work.

You describe a goal in plain language. The studio breaks it into a plan,
writes the code, tests it, reviews it and prepares the release — following
your rules at every step. It works in Claude Code, Codex, Google
Antigravity, Gemini CLI, Qoder, Kimi Code CLI, Zed, VS Code / GitHub Copilot, Qwen Code CLI, Trae, Kiro, CodeBuddy, Grok, OpenClaw, Pi, Adal, Hermes, Kilo Code,
Cursor and OpenCode, from one shared core: agents and skills
are written once in `core/` and adapted per harness, never rewritten per harness.

Coding and development first. Worldwide target, English only in v1.

## Install

Pick the harness you use. Every view is generated from `core/` by
`scripts/sync_harnesses.py`, so clone the repo and copy the view for your
tool into your project — or run the studio from this repo directly.

### Claude Code

Copy `.claude/`, `AGENTS.md` and `CLAUDE.md` into your project root, then
open the project in Claude Code. Skills land in `.claude/skills/`, agents
in `.claude/agents/`, and the secret-scan hook is already wired in
`.claude/settings.json`.

### Codex

Copy `.agents/` and `AGENTS.md` into your project root, then install the
plugin from `.codex-plugin/plugin.json`. Skills live in `.agents/skills/`;
agents in `.agents/agents/`. The secret-scan hook runs as a git
pre-commit check, because Codex has no native hook event for it.

### Google Antigravity

Copy `.agents/` and `AGENTS.md` into your project root. Skills live in
`.agents/skills/`, agents in `.agents/agents/`, rules in `.agents/rules/`,
and the secret-scan hook is wired in `.agents/hooks.json`.

### Gemini CLI

Copy `.gemini/`, `.agents/` and `GEMINI.md` + `AGENTS.md` into your
project root, then open the project in Gemini CLI. Skills live in
`.gemini/skills/`, agents in `.gemini/agents/`, commands as TOML in
`.gemini/commands/`, and the secret-scan hook is already wired in
`.gemini/settings.json` (BeforeTool on `write_file`/`replace`). The
`.agents/` copy carries the canonical command files the TOML prompts
point at. Full steps, auth (API key or Google sign-in) and the
transition caveat: [docs/INSTALL-GEMINI-CLI.md](docs/INSTALL-GEMINI-CLI.md).
No live Gemini run has happened on the studio's own machine yet —
the CLI is installed (0.71.1) but not authenticated there, so the
Gemini rows are adapter-verified, not live-run.

### Qoder

Copy `.qoder/` and `AGENTS.md` into your project root, then open the
project in Qoder CLI. Skills live in `.qoder/skills/`, agents in
`.qoder/agents/`, commands as Markdown in `.qoder/commands/`, rules
in `.qoder/rules/`, and the secret-scan hook is already wired in
`.qoder/settings.json` (PreToolUse on `Write|Edit`, exit 2 blocks).
Qoder reads `AGENTS.md` natively, so there is no separate main file.
Full steps, auth (`qoder login`) and the model tiers (Ultimate /
Auto / Efficient): [docs/INSTALL-QODER.md](docs/INSTALL-QODER.md).
No live Qoder run has happened on the studio's own machine yet —
the CLI is installed (1.1.103) but not logged in there, so the
Qoder rows are adapter-verified, not live-run.

### Kimi Code CLI

Copy `.kimi-code/` and `AGENTS.md` into your project root, then open the project in Kimi Code CLI. Skills live in `.kimi-code/skills/`, agents in `.kimi-code/agents/`, rules in `.kimi-code/rules/`, and there is no commands directory — Kimi Code has no custom slash-command mechanism; skills take on the command role (the 16 commands whose names match a skill run as `/skill:<name>`, the rest by asking the model to follow `.agents/commands/<name>.md`). The secret-scan hook is NOT wired in the project: Kimi Code has no project-level hook file, so the wiring ships as `adapters/kimi/hooks-config.toml.tmpl`, a `[[hooks]]` snippet you append to `~/.kimi-code/config.toml` (PreToolUse on `Write|Edit`, exit 2 blocks). Kimi reads `AGENTS.md` natively, so there is no separate main file.
Full steps, install, auth (`/login` or API key) and the model tiers (k3 / kimi-for-coding / kimi-for-coding-highspeed): [docs/INSTALL-KIMI-CODE.md](docs/INSTALL-KIMI-CODE.md).
**Golden run PASS 2026-12-01** (full loop, loans M1, 43/43 tests) — through LLMSwitch + Step-5-Preview, so it proves harness mechanics, not the Kimi model; proof in `workspace/devpeak-live-tests-proof/wave1-kimi/`.

### Qwen Code CLI

Copy `.qwen/` and `AGENTS.md` into your project root, then open the project in Qwen Code CLI. Skills live in `.qwen/skills/`, agents in `.qwen/agents/`, commands as Markdown in `.qwen/commands/`, rules in `.qwen/rules/`, and the secret-scan hook is already wired in `.qwen/settings.json` (PreToolUse on `write_file|edit|replace`, exit 2 blocks). Qwen reads `AGENTS.md` natively, so there is no separate main file. Unlike Kimi, Qwen binds a model from an agent's `model:` frontmatter field, so the `model:` line sync writes is a real binding here.
Full steps, install, auth (Coding Plan or `--auth-type openai` — the free OAuth tier was discontinued 2026-04-15) and the model tiers (qwen3-coder-plus / qwen3-coder-plus / qwen3-coder-flash): [docs/INSTALL-QWEN-CODE.md](docs/INSTALL-QWEN-CODE.md).
**Golden run LOOP COMPLETE, RELEASE NOT GREEN 2026-12-01–02** (full loop, loans feature, 82/82 tests) — through LLMSwitch + Step-5-Preview, so it proves harness mechanics, not the Qwen model; the review returned NEEDS CHANGES (1 blocking schema bug, reproduced twice) and the changelog records the review gate as NOT green — a fix loop is owed. Proof in `workspace/devpeak-live-tests-proof/wave2-qwen/`.

### Trae

Copy `.trae/` and `AGENTS.md` into your project root, then open the project in Trae. Skills live in `.trae/skills/`, subagents in `.trae/agents/`, rules in `.trae/rules/`, and there is no commands directory and no settings file — Trae commands are IDE-managed in Settings → Commands, and Trae has no project settings file, so the secret-scan hook runs as a git pre-commit check (copy `core/hooks/studio-check.py` to `.git/hooks/pre-commit` plus the `core/hooks/studio_check/` package directory next to it — the shim imports the package from its own directory, so a shim alone cannot run). Trae reads `AGENTS.md` natively, so there is no separate main file. Like Qwen, Trae binds a model from an agent's `model:` frontmatter field, so the `model:` line sync writes is a real binding here — and the subagents Beta toggle ("Enable Subagents Directory") must be on for `.trae/agents/` to load.
Full steps, install, sign-in (a Trae account is required) and the model tiers (gpt-5.4 / Dola-Seed-2.0-Code / gemini-3-flash-solo): [docs/INSTALL-TRAE.md](docs/INSTALL-TRAE.md).
**Golden run BLOCKED, honestly recorded** — Trae is not installed on the studio's build machine and has no individual-plan headless path (the only documented CLI is Enterprise-only), so no loop has run; what is proved is the view (sync drift zero, 3,160/3,160 simulated cells), the frontmatter + model binding, and the pre-commit hook proof. Proof in `workspace/devpeak-live-tests-proof/wave2-trae/`.

### Kiro

Copy `.kiro/` and `AGENTS.md` into your project root, then open the project in Kiro (IDE or CLI). Skills live in `.kiro/skills/`, custom agents in `.kiro/agents/`, steering in `.kiro/steering/`, and the hook in `.kiro/hooks/devpeak.json`, and there is no commands directory and no project settings file — Kiro has no project-file command mechanism (skills ARE the slash commands), and Kiro CLI settings live in `~/.kiro/settings/cli.json`. The hook is a real mechanism here: one PreToolUse hook, matcher `write`, running `scripts/kiro_hook_translate.py` (exit 2 blocks). Kiro reads `AGENTS.md` natively, so there is no separate main file. Like Qwen and Trae, Kiro binds a model from an agent's `model:` frontmatter field, so the `model:` line sync writes is a real binding here — and unlike every other harness, a Kiro custom agent loads neither steering nor skills unless its `resources:` block names them, so sync injects `file://.kiro/steering/**/*.md` + `skill://.kiro/skills/**/SKILL.md` into every generated agent (32-file / 100,000-character cap recorded as a known limit).
Full steps, install, sign-in (a Kiro account or paid-plan API key is required — there is no third-party model path, so LLMSwitch cannot serve it) and the model tiers (claude-opus-5.5 / claude-sonnet-5.5 / claude-haiku-5.5): [docs/INSTALL-KIRO-CODE.md](docs/INSTALL-KIRO-CODE.md).
**Golden run BLOCKED, honestly recorded** — Kiro CLI is not installed on the studio's build machine and needs Sir's go to install plus a Kiro sign-in or paid-plan API key, so no loop has run; what is proved is the view (sync drift zero, 3,476/3,476 simulated cells), the frontmatter + model binding + `resources:` injection, and the hook translator proof. Proof in `workspace/devpeak-live-tests-proof/wave2-kiro/`.

### CodeBuddy

Copy `.codebuddy/` and `AGENTS.md` into your project root, then open the project in CodeBuddy CLI (`codebuddy`, alias `cbc`). Skills live in `.codebuddy/skills/`, subagents in `.codebuddy/agents/`, rules in `.codebuddy/rules/`, commands in `.codebuddy/commands/`, and the hook + model in `.codebuddy/settings.json`. Unlike Kiro and Trae, CodeBuddy HAS a project-file command mechanism — commands run as `/<name>` — and the hook is a real mechanism here: one PreToolUse hook, matcher `Write|Edit`, running `scripts/codebuddy_hook_translate.py` (exit 2 blocks). CodeBuddy reads `AGENTS.md` natively when no `CODEBUDDY.md` exists, so there is no separate main file. Like Qwen, Trae and Kiro, CodeBuddy binds a model from a subagent's `model:` frontmatter field, so the `model:` line sync writes is a real binding here. Sync does NOT inject a `skills:` list into the generated subagents (a 316-name list is unproven against the CLI's parsing limits and no glob form is documented — the main session auto-invokes skills by description anyway).
Full steps, install, sign-in (a Tencent account via `/login` is required; no third-party-model path has been proved on this machine, so a run through LLMSwitch would prove harness mechanics, NOT the CodeBuddy model) and the model tiers (claude-opus-5.5 / claude-sonnet-5.5 / deepseek-v4.1-flash — dynamic per account, re-pick from `/model` at build time): [docs/INSTALL-CODEBUDDY.md](docs/INSTALL-CODEBUDDY.md).
**Golden run BLOCKED, honestly recorded** — CodeBuddy CLI is not installed on the studio's build machine and needs Sir's go naming the exact file to install plus a `/login` sign-in, so no loop has run; what is proved is the view (sync drift zero, 3,792/3,792 simulated cells), the frontmatter + model binding + `alwaysApply: true` rules + commands, and the hook translator proof. Proof in `workspace/devpeak-live-tests-proof/wave3-codebuddy/`.

### Grok

Copy `.grok/` and `AGENTS.md` into your project root, then open the project in Grok Build (`grok`). Skills live in `.grok/skills/`, subagents in `.grok/agents/`, rules in `.grok/rules/`, commands in `.grok/commands/`, and the hook in `.grok/hooks/devpeak.json`. Grok HAS a project-file command mechanism on the evidence in `adapters/grok/adapter.yaml` — three third-party references agreeing on `.grok/commands/*.md` (xAI's own docs pages document skills-as-commands and user-level `~/.agents/commands/` discovery, not this dir) — so commands run as `/<name>`, and the hook is a real mechanism here: one PreToolUse hook, matcher `Write|Edit|write|search_replace`, running `scripts/grok_hook_translate.py` (exit 2 blocks). Project hooks require `/hooks-trust` on first open. Grok reads `AGENTS.md` natively, so there is no `GROK.md`, and Grok has no project settings file — the session model comes from `[models] default` in `~/.grok/config.toml`, `-m`/`--model`, `/model`, or `GROK_DEFAULT_MODEL`. Unlike Qwen, Trae, Kiro and CodeBuddy, whether Grok binds a model from a subagent's `model:` frontmatter field is UNVERIFIED from the official docs — sync writes the line on the Kimi precedent and the binding is flagged unverified everywhere. Rules are plain Markdown with no frontmatter — Grok strips it rather than applying it. Sync does NOT inject a `skills:` list into the generated subagents (no such field is documented for Grok agent definitions — the main session auto-invokes skills by description anyway).
Full steps, install, sign-in (browser OAuth via `grok login`, or `XAI_API_KEY` for CI; no third-party-model path has been proved on this machine, so a run through LLMSwitch would prove harness mechanics, NOT the Grok model) and the model tiers (grok-4.7 / grok-4.7 / grok-build-0.1 — the official models page, checked 2026-12-02; the fast tier's price and context are third-party-reported, re-verify before citing them): [docs/INSTALL-GROK.md](docs/INSTALL-GROK.md).
**Golden run BLOCKED ON SIGN-IN, honestly recorded** — Grok CLI is installed on the studio's build machine (npm `@xai-official/grok` 1.0.98, 2026-12-02 on Sir's go, verified `/usr/bin/grok`) but a headless probe the same day was refused — not signed in — so a browser-OAuth sign-in or `XAI_API_KEY` is still required, and no loop has run; what is proved is the view (sync drift zero, 4,108/4,108 simulated cells), the frontmatter + `model:` line (binding unverified) + plain-Markdown rules + commands, and the hook translator proof. Proof in `workspace/devpeak-live-tests-proof/wave3-grok/`.

### OpenClaw

Copy `skills/` and `AGENTS.md` into your project, then make the project the agent's workspace (`openclaw agents add main --workspace <your-project>` — the default workspace is `~/.openclaw/workspace`). Skills live in `skills/` — the top-level workspace skill root, highest precedence — and nothing else is copied, because OpenClaw has no other file surface: NO agent files (agents are config roster entries in `~/.openclaw/openclaw.json`, created with `openclaw agents add <id> --workspace <dir> --model <provider/model>`), NO commands dir (OpenClaw has no project-file command mechanism — skills ARE the slash commands, user-invocable skills appearing as `/<name>`), NO rules dir (rules reach the agent only as the `AGENTS.md` roster — full rule text is a recorded gap, read from `core/rules/` on demand), NO settings file and NO `.openclaw/` dir (config is global), and NO hook file — OpenClaw has no PreToolUse / tool-call hook mechanism (its internal hooks fire only on gateway lifecycle events), so the secret-scan hook runs as a git pre-commit check, like Trae, Zed and Codex, and there is no translator script. OpenClaw reads `AGENTS.md` natively as the first bootstrap file, so there is no `OPENCLAW.md`. The per-agent `model:` binding IS verified at config level (the multi-agent docs show per-agent models binding — alex → `anthropic/claude-opus-5-5`, mia → `anthropic/claude-haiku-5-5` — and `sessions_spawn` takes a per-spawn `model` override), but there is no agent file to write it into, so sync writes NO agent files and NO `model:` line anywhere — the tier resolution lives in `adapters/openclaw/models.yaml` for the roster setup. The loop runs by following the chain in `AGENTS.md`: every core command is a chain (`agent:<name>` + `skill:<name>` steps) and every skill a chain names exists in `skills/` (command names do NOT match skill names 1:1 — measured 94 of 110 differ — so the chain, not a name match, is what runs). `.openclaw/skills/` is NOT a documented skill root, so no view is written there.
Full steps, install, sign-in (a provider API key, `ANTHROPIC_API_KEY` in `~/.openclaw/.env`, or a Claude CLI login reuse; no third-party-model path has been proved on this machine, so a run through LLMSwitch would prove harness mechanics, NOT the OpenClaw model) and the model tiers (anthropic/claude-opus-5-5 / anthropic/claude-sonnet-5-5 / anthropic/claude-haiku-5-5 — the official docs, checked 2026-12-02; Anthropic is the default provider, refs are always `provider/model`; no prices listed anywhere): [docs/INSTALL-OPENCLAW.md](docs/INSTALL-OPENCLAW.md).
**Golden run BLOCKED, honestly recorded** — OpenClaw is not installed on the studio's build machine and needs Sir's go naming the exact file to install plus a provider API key, so no loop has run; what is proved is the view (sync drift zero, 4,424/4,424 simulated cells), every skill parsing under OpenClaw's frontmatter shape (316/316), every `skill:` ref in every command chain resolving to a dir in `skills/`, and the pre-commit hook proof. Proof in `workspace/devpeak-live-tests-proof/wave3-openclaw/`.

### Pi

Copy `.pi/` and `AGENTS.md` into your project root, then open the project in Pi (`pi`). Skills live in `.pi/skills/`, agents in `.pi/agents/`, prompt templates in `.pi/prompts/`, the settings in `.pi/settings.json`, and the hook as a TypeScript extension in `.pi/extensions/devpeak-secret-scan.ts`. Pi HAS a project-file command mechanism — prompt templates run as `/<name>` — and the hook is a real mechanism here: a `tool_call` extension for `write` / `edit`, running `scripts/pi_hook_translate.py` (exit 2 blocks). Pi reads `AGENTS.md` natively, so there is no `PI.md`, and Pi has no native rules dir — rules reach it only as the `AGENTS.md` roster. Unlike Grok, Pi's per-agent `model:` binding IS verified from the shipped subagent example's source (the agent file's `model:` is passed as `--model` to the child `pi` process), so the `model:` line sync writes is a real binding here — but the agent view is only live when the subagent example extension (or an equivalent) is installed and the dispatch passes `agentScope` `"project"` / `"both"`: Pi core has no built-in subagent tool. The loop runs by invoking the template of the same name, or by following the chain in `AGENTS.md` (command names do NOT match skill names 1:1 — measured 94 of 110 differ — so the chain, not a name match, is what runs). Sync does NOT inject a `skills:` list into the generated agents (no such field is documented for Pi agent files — the subagent inherits the session's skills).
Full steps, install, sign-in (`/login` for a subscription or API key, or provider env vars; no third-party-model path has been proved on this machine, so a run through LLMSwitch would prove harness mechanics, NOT the Pi model) and the model tiers (anthropic/claude-opus-5.5 / anthropic/claude-sonnet-5.5 / anthropic/claude-haiku-5.5 — Pi's own catalog at pi.dev/models, checked 2026-12-02; all three 1M context, $4/$20, $2/$10, $0.10/$0.50 per 1M in/out): [docs/INSTALL-PI.md](docs/INSTALL-PI.md).
**Golden run BLOCKED, honestly recorded** — Pi is not installed on the studio's build machine and needs Sir's go naming the exact file to install plus a `/login` sign-in or provider env vars, so no loop has run; what is proved is the view (sync drift zero, 4,740/4,740 simulated cells), the frontmatter + verified `model:` binding + prompt templates + settings + extension, and the hook translator proof. Proof in `workspace/devpeak-live-tests-proof/wave3-pi/`.

### Adal

Copy `.adal/` and `AGENTS.md` into your project root, then open the project in Adal (`adal`). Skills live in `.adal/skills/` — and nothing else is copied, because Adal has no other file surface: NO agent files (no project agent-file dir is documented — subagents are built-in delegation, configured with the interactive `/subagent` command), NO commands dir (Adal has no documented custom slash-command mechanism — the slash-commands doc lists built-ins only), NO rules dir (rules reach the agent only as the `AGENTS.md` roster, read every turn — full rule text is a recorded gap, read from `core/rules/` on demand), NO settings file (the model persists per project in the user's `~/.adal/settings.json`) and NO hook file — the hook is a PreToolUse entry in the user's `~/.adal/settings.json`, merged by hand from `adapters/adal/hooks-settings.json.tmpl` (Adal loads hooks from user settings only; project/plugin hook scopes are not available), matcher `create_file|replace_by_string|rewrite_file|edit_file`, running `scripts/adal_hook_translate.py` (exit 2 blocks, 25 s engine cap inside the 30 s hook timeout; restart Adal after merging). Adal reads `AGENTS.md` natively, on every turn, so there is no `ADAL.md`. Whether a subagent's model can be pinned per agent is UNVERIFIED — there is no agent-file surface to verify a binding against — so sync writes NO `model:` line anywhere; the tier resolution lives in `adapters/adal/models.yaml` for `/model` and `-m`/`--model`. The loop runs by following the chain in `AGENTS.md`: every core command is a chain (`agent:<name>` + `skill:<name>` steps) and every skill a chain names exists in `.adal/skills/` (command names do NOT match skill names 1:1 — measured 94 of 110 differ, with the repo's own helpers, 2026-12-02 — so the chain, not a name match, is what runs). Skills load on demand when a task matches, or are listed and triggered with `/skills`.
Full steps, install, sign-in (browser OAuth on first run, or `/byoak` keys; no third-party-model path has been proved on this machine, so a run through LLMSwitch would prove harness mechanics, NOT the Adal model) and the model tiers (anthropic-claude-opus-5-5 / anthropic-claude-sonnet-5-5 / openai-gpt-6-luna — AdaL's own models page, checked 2026-12-02; refs are `provider-model` slugs with a hyphen, not `provider/model`; 1M / 1M / 1.1M context; no per-model prices are listed on the models page): [docs/INSTALL-ADAL.md](docs/INSTALL-ADAL.md).
**Golden run BLOCKED, honestly recorded** — Adal CLI is not installed on the studio's build machine and needs Sir's go naming the exact file to install (the native installer from the AdaL site — the npm package is NOT a live route, its own description says AdaL is no longer distributed through npm) plus a browser sign-in or `/byoak` keys, so no loop has run; what is proved is the view (sync drift zero, 5,056/5,056 simulated cells), the frontmatter + tier table + hook template, and the hook translator proof. Proof in `workspace/devpeak-live-tests-proof/wave3-adal/`.

### Hermes

Copy `.hermes/` and `AGENTS.md` into your project root, then open the project in Hermes (`hermes`). Skills live in `.hermes/skills/` — and nothing else is copied, because Hermes has no other file surface: NO agent files (no project agent-file dir is documented — subagents are anonymous `delegate_task` children, routed by one global `delegation.model`), NO commands dir (Hermes has no documented custom slash-command mechanism — custom slash commands come from plugins; every installed skill IS a slash command), NO rules dir (rules reach the agent only as the `AGENTS.md` roster, read at session start — full rule text is a recorded gap, read from `core/rules/` on demand), NO settings file (all settings live in the user's `~/.hermes/config.yaml`) and NO hook file — the hook is a `pre_tool_call` entry in the user's `~/.hermes/config.yaml`, merged by hand from `adapters/hermes/hooks-config.yaml.tmpl` (Hermes loads shell hooks from the profile config.yaml only), matcher `write_file|patch`, running `scripts/hermes_hook_translate.py` (exit 2 blocks, 25 s engine cap inside the 30 s hook timeout; `fail_closed` deliberately NOT set — the studio's translators are fail-open by design; restart / re-open a session after merging, and approve the first-use consent). Hermes reads `AGENTS.md` natively, at session start, so there is no `HERMES.md` — and a `.hermes.md` must NEVER be generated, it outranks `AGENTS.md` and would shadow the constitution. Whether a per-agent model can be pinned is UNVERIFIED — there is no agent-file surface to verify a binding against — so sync writes NO `model:` line anywhere; the tier resolution lives in `adapters/hermes/models.yaml` for `model.default` (session) and `delegation.model` (subagents). The loop runs by following the chain in `AGENTS.md`: every core command is a chain (`agent:<name>` + `skill:<name>` steps) and every skill a chain names exists in `.hermes/skills/` (command names do NOT match skill names 1:1 — measured 94 of 110 differ, with the repo's own helpers, 2026-12-02 — so the chain, not a name match, is what runs). Skills load on demand when a task matches, or are triggered directly as slash commands (`/skill-name`, up to 5 chained). One gate: project skills need one `hermes skills trust` in the repo before they load — without it the skills never load, silently.
Full steps, install, sign-in (Nous Portal OAuth via `hermes setup --portal`, or provider API keys in `~/.hermes/.env`; no third-party-model path has been proved on this machine, so a run through LLMSwitch would prove harness mechanics, NOT the Hermes model) and the model tiers (anthropic/claude-opus-4.6 / anthropic/claude-sonnet-4.6 / deepseek/deepseek-v3.2 — the run-with-Nous-Portal guide §5, checked 2026-12-02; refs are `provider/model` slugs with a slash; no context sizes and no per-model prices are claimed — the Portal pages name no per-model table): [docs/INSTALL-HERMES.md](docs/INSTALL-HERMES.md).
**Golden run BLOCKED, honestly recorded** — Hermes CLI is not installed on the studio's build machine and needs Sir's go naming the exact file to install (the POSIX source installer from the Hermes site — there is no npm package and no PyPI route in the official install guide) plus a Nous Portal sign-in or provider API keys, so no loop has run; what is proved is the view (sync drift zero, 5,372/5,372 simulated cells), the frontmatter + tier table + hook template, and the hook translator proof. Proof in `workspace/devpeak-live-tests-proof/wave3-hermes/`.

### Kilo Code

Copy `.kilo/` and `AGENTS.md` into your project root, then run the project in Kilo (`kilo run --dir <project>`). Skills live in `.kilo/skills/`, agents in `.kilo/agents/`, workflows in `.kilo/commands/`, rules in `.kilo/rules/`, project config in `.kilo/kilo.jsonc` — the fullest view of any harness, because Kilo is the only one with all five surfaces: NO `.kilocodemodes` (legacy extension-modes file — agent-md only), NO `KILOCODE.md` (Kilo reads `AGENTS.md` natively), and NO hook file — Kilo has no shell-hook system, so the secret-scan hook runs as a git pre-commit check, like OpenClaw, Trae, Zed and Codex (a TypeScript plugin is a separate later build). The agent name comes from the filename (no `name:` line — sync strips it); the `model:` line IS the binding, tier-resolved from `adapters/kilocode/models.yaml` (doc-verified — the agent docs + the installed CLI's own `kilo-config` skill show `model:` pinning a specific model in `provider/model` format), and every agent carries `mode: all`. Rules reach Kilo in FULL text (plain Markdown + `instructions` entries in the project kilo.jsonc), not roster-only. Commands are workflows (`/<name>` from the filename). The loop runs by following the chain in `AGENTS.md`: every core command is a chain (`agent:<name>` + `skill:<name>` steps) and every skill a chain names exists in `.kilo/skills/` (command names do NOT match skill names 1:1 — measured 94 of 110 differ, with the repo's own helpers, 2026-12-02 — so the chain, not a name match, is what runs). Skills are discovered by the installed CLI itself (`kilo debug skill`: 317 entries — 316 project skills + the builtin `kilo-config`).
Full steps, install, sign-in (a real provider key, or LLMSwitch via the global `~/.config/kilo/kilo.jsonc` — provider block global ONLY, project config rejects `{env:...}`; the LLMSwitch path is proved at landing — RELAY-OK + file-write PROBE-OK, see PROOF-LOG.md §2) and the model tiers (anthropic/claude-opus-5-5 / anthropic/claude-sonnet-5-5 / anthropic/claude-haiku-5-5 — CANDIDATE, not verified against the CLI's catalog: `kilo models anthropic` returns "Provider not found: anthropic" with no key; refs are `provider/model` slugs with a slash; no context sizes and no per-model prices are claimed): [docs/INSTALL-KILOCODE.md](docs/INSTALL-KILOCODE.md).
**Golden run NOT RUN YET, honestly recorded** — the loop is a separate later step on Sir's go; the CLI IS installed (`@kilocode/cli@7.8.40`, 2026-12-03, verified `~/.local/bin/kilo --version` → 7.8.40); what is proved is the view (sync drift zero, 5,688/5,688 simulated cells), every skill discovered by the installed CLI itself (`kilo debug skill`: 317 entries — 316 project skills + the builtin `kilo-config`), and the pre-commit hook proof. Proof in `workspace/devpeak-live-tests-proof/wave4-kilocode/`.

### Cursor / OpenCode

Copy `.agents/` and `AGENTS.md` into your project root. These harnesses
need no extra files: they read `AGENTS.md` directly and share the
`.agents/` view with Antigravity.

## 5-minute quickstart

Use the MVP proof stack: Next.js + Node, PostgreSQL, pnpm.

1. Install for your harness (above) and open your project.
2. `/start` — say the goal in one sentence, for example "a task tracker
   with login, lists and due dates". The producer asks the stack and
   constraints, then writes the brief.
3. `/brief` — the producer turns the goal into a one-page brief.
4. `/spec` — the technical director turns the brief into a spec: data
   model, API contract, tasks and risks.
5. `/crud` + `/page` — the developers build it task by task, one module at a time:
   route, service, repository, schema and test.
6. `/review` — the code reviewer checks the change for correctness,
   security basics, readability and test coverage.
7. `/release` — the release skill prepares the changelog, version and deploy
   checklist.

That is the whole loop: brief to shipped, in one harness, following the
same rules every time.

## How it is organised

- `core/` — the source of truth, hand-written only. Agents (one file each,
  `model_tier` only, never a harness model name), skills (one folder each
  with `SKILL.md`), commands (one file each in `core/commands/`, chaining
  named agents and skills into one run), rules (always-on standards),
  hooks (one check engine), templates, and stack docs in `core/stacks/`.
- `adapters/` — one thin folder per harness: folder mapping, model names
  and hook wiring. The only place a harness model name may appear.
- `scripts/sync_harnesses.py` — reads `core/` + `adapters/` and generates
  `.claude/`, `.agents/`, `.codex-plugin/`, `AGENTS.md`, `CLAUDE.md`,
  `core/commands/INDEX.md` and `docs/COMMANDS.md`.
- `scripts/validate_core.py` — checks frontmatter, sections, links,
  naming and the no-model-names rule in `core/`.
- `docs/` — install guides per harness, the harness map, workflows and
  FAQ. Start with [docs/getting-started.md](docs/getting-started.md).

Generated views are committed on purpose, so a clone works without
running anything — but nobody edits them by hand. Change `core/`, run
sync, commit both together.

## MVP scope (v0.1.0)

The smallest studio that proves the idea in all three primary harnesses:

- **5 agents:** producer, technical-director, backend-developer,
  frontend-developer, code-reviewer.
- **8 skills:** start, studio-help, project-brief, spec-writer,
  crud-module, build-page, code-review, release.
- **4 rules:** coding-standards, test-standards, security-baseline,
  git-workflow.
- **1 hook:** secret scan only.
- **First stack:** Next.js + Node, proven with one full run from `/start`
  to `/release` on a small CRUD feature, separately in Claude Code, Codex
  and Antigravity.

## Phase 2 — core build workflows

Phase 2 adds the frontend, backend and data build families on top of the
MVP, plus the v6 skill-anatomy standard (every skill now carries
`invoked-by`, a `cost` tier, a skip-excuses table, red flags and a golden
run) and a `rigor` knob in `project.yaml` (`light` by default,
`standard`, `full` as opt-ins).

- **8 more agents (13 total):** frontend-lead, backend-lead, data-lead,
  ui-engineer, form-engineer, api-developer, auth-engineer,
  database-engineer.
- **10 more skills (18 total):** build-component, build-form, state-setup,
  responsive-fix, build-api, auth-setup, file-upload, queue-setup,
  schema-design, migration.
- **3 more rules (7 total):** frontend-code, api-code, database-code.
- **4 more templates (10 total):** component, form, api-endpoint,
  migration.
- **Customisation:** your overrides live in `custom/` — sync never reads
  or writes it, so you can adapt the studio without forking it.

## Phase 3 — stack specialists

Phase 3 adds the stack depth on top of the build families: one lead and
two specialists per stack for Next.js, Node, Python and Go, per-stack
skills, per-stack docs in `core/stacks/`, and the three language rules.

- **12 more agents (25 total):** nextjs-specialist, nextjs-rsc-specialist,
  nextjs-testing-specialist, node-specialist, node-express-specialist,
  node-testing-specialist, python-specialist, python-fastapi-specialist,
  python-django-specialist, go-specialist, go-services-specialist,
  go-cli-specialist.
- **8 more skills (26 total):** nextjs-app-router, nextjs-testing,
  node-api-patterns, node-queues, fastapi-setup, django-orm, go-services,
  go-concurrency.
- **3 more rules (10 total):** typescript-standards, python-standards,
  go-standards.
- **4 stack docs:** `core/stacks/nextjs.md`, `node.md`, `python.md`,
  `go.md` — when to use each stack, its conventions, and its pitfalls.
- **studio-help roster fixed:** it still listed only the MVP roster
  (8 skills, 5 agents, 4 rules) while the studio had already grown past
  it; it now lists the full current roster (38 skills, 36 agents,
  32 rules), as CONTRIBUTING.md already required.

## Phase 4 — quality system

Phase 4 completes the quality layer on top of the build families and
the stacks: the full rule set, a hook engine that checks far more
than secrets, a scanner that checks the studio itself, and an eval
harness that proves every skill's golden run is present.

- **11 more agents (36 total):** quality-director, qa-lead,
  security-lead, test-engineer, e2e-engineer, qa-tester,
  refactor-engineer, performance-engineer, debugger, build-fixer,
  eval-engineer.
- **12 more skills (38 total):** tdd, unit-test, integration-test,
  e2e-test, contract-test, smoke-check, security-review,
  performance-review, bug-fix, refactor, build-fix, root-cause.
- **22 more rules (32 total — the Grand Plan v6 target):**
  cache-code, queue-code, e2e-standards, eval-standards,
  prototype-code, secrets-handling, privacy-baseline, module-structure,
  naming, pr-standards, release-standards, env-and-secrets,
  error-handling, observability, logging-standards, performance-budget,
  seo-baseline, documentation, accessibility-baseline, admin-and-config,
  ai-code, memory-etiquette. (PHP and Rust standards are held back —
  those stacks are not built yet.)
- **Hook engine to 24 checks:** the secret scan plus forbidden
  patterns, module-boundary checks, missing-test checks, oversized
  files, hand-edited generated files, unpinned dependencies, missing
  `.env.example` entries, and memory etiquette. Blocking checks stop
  the write; warnings do not.
- **PeakShield:** `scripts/peak_shield.py` scans the studio itself for
  hidden instructions, unsafe tool requests, over-broad permissions,
  secrets, and licence metadata, with a per-skill provenance record in
  `core/shield/PROVENANCE.md` and three planted-hole fixtures that must
  all be caught. It runs in CI on every PR. See
  [docs/SHIELD.md](docs/SHIELD.md).
- **Eval harness:** `scripts/run_evals.py` checks every skill's
  frontmatter, anatomy, golden run, template and skill references, and
  links, then runs validation, sync-drift, the hook, and PeakShield —
  38/38 skills pass. The eval is static: it proves structure, not a
  live harness run. See [docs/EVALS.md](docs/EVALS.md).
- **4 more templates (14 total):** test-plan, bug-report,
  security-review, performance-budget.
- Proof run: a deliberately flawed feature in a fresh temp repo —
  planted secret, missing test, forbidden pattern, oversized file —
  caught by the hook and the review skills, then fixed to a clean pass.


## Phase 3 remainder — all 10 stacks complete

After Phase 4, the remaining Phase 3 stacks were built: React/Vue, WordPress, PHP/Laravel, React Native, Flutter, and Rust, plus the four deploy specialists the first four stacks were missing.

- **28 more agents (64 total):** 24 stack specialists — 4 roles each (lead, framework, testing, deploy) for React/Vue, WordPress, PHP/Laravel, React Native, Flutter, and Rust — plus nextjs-deploy-specialist, node-deploy-specialist, python-deploy-specialist, and go-deploy-specialist.
- **9 more skills (47 total):** react-patterns, vue-patterns, wordpress-setup, laravel-setup, laravel-queues, react-native-setup, flutter-setup, rust-services, and go-cli (the go-cli-specialist finally has its own skill).
- **2 more rules (34 total):** php-standards and rust-standards, held back in Phase 4 until those stacks existed. Note: the Grand Plan v6 named 32 rules, and Phase 4 already reached 32 without them — adding the two stack rules takes the count to 34, two over the plan target.
- **6 stack docs:** `core/stacks/react-vue.md`, `wordpress.md`, `php-laravel.md`, `react-native.md`, `flutter.md`, `rust.md`.
- **studio-help roster fixed:** it now lists the full current roster (47 skills, 64 agents, 34 rules).
- Proof run: one feature per new stack group in a fresh temp repo, as far as the local toolchains allow — React and Vue rendered server-side and tested for real (Node + npm), the Node and Python deploy checklists exercised against live health endpoints; PHP, WordPress, Flutter, Rust, Go, and Next.js deploy were written only, because those toolchains are not installed here.

The full studio grows from here — 120 agents, 320 skills, 110 commands,
and 34 rules (the Grand Plan v6 named 32; php-standards and rust-standards were added with their stacks) — by adding more files of the same shape,
never by changing the shape. See
[docs/FUTURE-STUDIOS.md](docs/FUTURE-STUDIOS.md).

## Phase 5 — commands, the front door

Phase 5 adds the way a user drives the studio on purpose: 110 slash
commands in 7 groups, each one file in `core/commands/` that chains named
agents and skills into one run and prints what "done" looks like at the
end — no silent runs.

- **14 Start + plan:** `/start`, `/help`, `/brief`, `/brainstorm`, `/spec`,
  `/plan`, `/estimate`, `/tasks`, `/sprint`, `/status`, `/roadmap`,
  `/research`, `/compare`, `/scope`.
- **24 Build:** `/build`, `/page`, `/component`, `/api`, `/crud`, `/module`,
  `/auth`, `/form`, `/schema`, `/migration`, `/seed`, `/mobile`,
  `/ai-feature`, `/integrate`, plus one command per stack group
  (`/nextjs`, `/node`, `/python`, `/go`, `/react-vue`, `/wordpress`,
  `/php-laravel`, `/react-native`, `/flutter`, `/rust`).
- **20 Quality:** `/tdd`, `/test`, `/e2e`, `/review`, `/security-review`,
  `/perf`, `/a11y`, `/smoke`, `/fix`, `/debug`, `/refactor`, `/verify`,
  `/contract`, `/integration`, `/coverage`, `/lint`, `/typecheck`,
  `/regression`, `/flaky`, `/golden`.
- **10 Security:** `/shield`, `/threat`, `/secrets`, `/deps`,
  `/pentest-prep`, `/compliance`, `/audit`, `/privacy`, `/license`,
  `/hardening`.
- **16 Ship:** `/docker`, `/ci`, `/deploy`, `/checklist`, `/release`,
  `/changelog`, `/rollback`, `/health`, `/monitor`, `/incident`,
  `/version`, `/tag`, `/publish`, `/backup`, `/restore`, `/postmortem`.
- **12 Memory + docs:** `/remember`, `/recall`, `/instincts`, `/summary`,
  `/context`, `/readme`, `/docs`, `/api-docs`, `/handover`, `/adr`,
  `/onboarding`, `/faq`.
- **14 Team:** `/team-frontend`, `/team-backend`, `/team-fullstack`,
  `/team-qa`, `/team-devops`, `/team-mobile`, `/team-review`, `/team-ai`,
  `/team-data`, `/team-release`, `/team-security`, `/team-docs`,
  `/team-design`, `/team-oncall`.

Every command documents its chain, its cost tier (`low`/`medium`/`high`),
its model tier (`strong`/`default`/`fast`), and what "done" prints. Every
chain resolves: each `agent:` and `skill:` a command names exists in
`core/` today. Where a command's natural target is a later phase, the file
says so honestly instead of pretending the system exists — `/remember`,
`/recall` and `/instincts` are the front door for Peak Memory (Phase 6)
and record to the session log and memory files until then; `/context`
and `/research` are wired since Phase 8 (see below); `/docker` and
`/ci` front container and pipeline skills that do not exist yet and
verify by hand until they do.

Sync ships commands into every harness view (`.claude/commands/`,
`.agents/commands/`, `.gemini/commands/` as TOML, the Codex plugin manifest), generates
`core/commands/INDEX.md` and the one-page quick reference
[docs/COMMANDS.md](docs/COMMANDS.md), and lists the commands in `AGENTS.md`
and `CLAUDE.md`. The validator checks every command's frontmatter, chain
references and done-checklist, and that the index matches the files on
disk; the eval harness checks all 110 commands the same way it checks the
47 skills. Proof run: a small feature driven end to end in a fresh temp
repo following the command files in order — `/start` → `/brief` → `/spec`
→ `/crud` → `/tdd` → `/review` → `/release` — with the produced code and
tests passing when run.

## Phase 6 — Peak Memory, the studio learns

Phase 6 adds memory: the studio reads what it already knows before it
plans, and writes what happened at the end of every session — so a second
session does not repeat the first session's mistake. All plain files in
the user's own project (`.devpeak/memory/`), never a hosted backend.

- **4 layers:** session memory (one summary file per session: goal,
  decisions, files changed, tests, open risks), project memory (durable
  facts in `facts.md`: stack choices, conventions, past incidents),
  instincts (small, reviewable behaviour rules learned from corrections),
  and memory search (ranked: an approved instinct outranks a session
  record; pending instincts are never returned as rules).
- **8 skills (55 total):** `remember`, `session-summary`,
  `session-handover`, `project-memory`, `memory-search`,
  `instinct-create`, `instinct-review`, `instinct-prune`. The
  context-pack and context-prune skills stay in Phase 8 with the Context
  Engine, by design.
- **2 agents (66 total):** `memory-keeper` (owns the record: summaries,
  facts, handovers, search) and `instinct-reviewer` (judges proposed
  instincts — the user decides, never an agent).
- **Instinct lifecycle:** correction → proposed in `pending/` → the user
  approves, edits, or rejects → `approved/` (a live rule) or `rejected/`
  (kept, with its reason). Nothing becomes an instinct without a recorded
  user approval.
- **Guardrails:** the memory-etiquette rule is always on. No secret,
  credential, or personal detail ever enters a memory file — the hook
  (check 24) blocks it, and `scripts/peak_memory.py` refuses it too.
  Memory never leaves the user's machine.
- **Commands wired:** `/remember`, `/recall`, `/instincts`, and `/summary`
  no longer carry their Phase 5 `Requires` notes — their chains now point
  at the memory crew and the new skills.
- **6 templates (20 total):** session-summary, project-memory, instinct,
  memory-search-result, handover, incident-memory.
- **Validators extended:** `validate_core.py` checks the memory format,
  the instinct schema, the templates, and the worked examples;
  `run_evals.py` runs `peak_memory.py self-test` as a global;
  `peak_shield.py` now scans `core/memory/` and `core/templates/` (305
  files, 0 BLOCK/WARN) with a new memory fixture, all caught.
- Proof run: a two-session simulation in a fresh temp repo — session 1
  deploys by hand copy and serves the old build, the correction becomes
  an approved instinct, session 2 searches memory before planning and
  deploys by git pull instead. Plus: a planted secret in a memory write
  is refused, and an unapproved instinct is never applied. See
  [docs/MEMORY.md](docs/MEMORY.md).

## Phase 7 — PeakShield full, the studio scans itself

- **PeakShield extended (`scripts/peak_shield.py`, stdlib only):** the
  scanner now covers all ten check classes from plan §10 — hidden
  instructions (agents, skills, commands, memory), unsafe pipe-to-shell
  and unsafe credential requests, scope creep, over-broad permissions
  (workflows, plugins, MCP scopes), silent network calls in hooks,
  secrets (via the studio-check hook, never printed back), unsafe
  defaults, MCP secrets in env, and licence metadata. Plus a
  **user-project scan mode**: `peak_shield.py --project <path>` runs
  the same checks on any project directory, which is what `/shield`
  wires to.
- **18 Security skills (73 total):** `threat-model`, `auth-audit`,
  `secrets-audit`, `dependency-audit`, `shield-scan`, `pentest-prep`,
  `compliance-check`, `incident-plan`, `permission-audit`, `mcp-audit`,
  `prompt-injection-review`, `supply-chain-audit`, `licence-audit`,
  `privacy-audit`, `input-validation-audit`, `session-audit`,
  `encryption-audit`, `incident-response`. The skill is the workflow
  that runs the scanner and acts on the result; the scanner is the
  tool it runs.
- **7 security agents (73 total):** `security-director` (owns the threat
  posture, PeakShield policy, release-gate verdicts, exceptions, and
  incident response) plus `security-auditor`, `pentest-engineer`,
  `secrets-engineer`, `dependency-auditor`, `compliance-engineer`,
  `shield-engineer`. The existing `security-lead` stays the policy
  owner one tier below the director.
- **Release gate, made real:** `/release` runs the Shield gate first
  (the gate must be green, or the security-director grants a written,
  dated, owned exception), the release-standards rule states that a
  red Shield result blocks the tag, and CI gains a `release-gate` job
  that runs the scan, the fixture suite, and the provenance check on
  every tag.
- **Provenance, full v6 record:** `core/shield/PROVENANCE.md` now lists
  every skill with author, licence, golden run, static eval, and
  harness limits — generated by `--write-provenance`, checked by
  `--check-provenance`, and enforced by `validate_core.py`. The install
  guides say to check provenance **before** installing.
- **Fixtures (15 checks):** 9 planted-hole fixtures (one per check
  class), 5 clean fixtures (one clean file per check class, so a new
  check that fires on clean files fails the suite), and the
  runtime-generated secret — all caught, none printed back. Fixtures
  stay excluded from the studio's own self-scan by design.
- **Commands wired:** `/shield`, `/threat`, `/secrets`, `/deps`,
  `/pentest-prep`, `/compliance` no longer carry their Phase 5 generic
  chains — each now chains the security crew and the new skills.
  `/release` gains the Shield gate. No new commands in this phase.
- **Validators extended:** `validate_core.py` checks the 18-skill
  Security family, the 7-agent security roster, provenance
  completeness, and the release gate wiring; `run_evals.py` runs the
  fixture suite and the provenance check as globals, plus a per-skill
  provenance coverage check.
- Proof run: a fresh temp project with 4 planted holes of different
  classes (hidden instruction in a skill file, write-all workflow
  permissions, a secret in config, unsafe MCP defaults plus a token in
  env) — the `--project` scan flags all 4 files (4 BLOCK, 1 WARN),
  exit 1, with file + line + reason and no secret value printed. Fix
  all four, re-scan clean (0 BLOCK, 0 WARN), exit 0 — the release gate
  refuses on red and passes on green. The studio's own scan stays
  clean (330 files, 0 BLOCK/WARN). See [docs/SHIELD.md](docs/SHIELD.md).

## Phase 8 — Context Engine + Research

- **Context Engine (`core/context/POLICY.md` + `scripts/peak_context.py`,
  stdlib only):** three rules — load less (descriptions first,
  roughly 40–60 tokens, full skills only on a match), keep what
  matters (decisions, contracts, test results pinned; exploration
  filed and retrieved on demand), measure it (every golden run
  records the context it used). Packs live as plain files under
  `.devpeak/context/packs/`, with a budget (default 4,000 tokens)
  the build refuses to exceed. A full skill has a 2,000-token budget
  for its load; only `studio-help` exceeds it, honestly, because it
  lists the whole roster — its sections are loaded through
  context-retrieve instead of whole. The CI report lists the top
  users and flags what is over budget.
- **5 context skills (94 total):** `context-pack`, `context-prune`,
  `context-measure`, `context-pin`, `context-retrieve`. A prune
  never removes a pinned item — the tool checks the pinned list
  before and after — and never deletes a filed file.
- **Research system (`core/rules/research-standards.md` +
  `scripts/peak_research.py`, stdlib only):** research first, code
  second. The Plan stage must cite current official documentation,
  version-checked at build time, before implementation starts. The
  research-first gate is a refusal, not a warning: a spec whose
  unfamiliar items lack a citation (source URL + version + date
  checked) is refused, and a citation older than 90 days is stale.
- **16 Research skills (94 total):** `research-first`, `docs-check`,
  `compare-options`, `source-verify`, `api-explore`,
  `benchmark-scan`, `changelog-scan`, `license-check`,
  `dependency-scan`, `pattern-scan`, `upgrade-scan`, `docs-gap`,
  `example-scan`, `cost-scan`, `compatibility-scan`,
  `evidence-pack`. `license-check` compares candidate licences
  before adopting one; `licence-audit` (Phase 7) scans what the
  project already ships — the two name each other so the line stays
  visible.
- **3 agents (76 total):** `research-lead` (strong; owns the
  evidence standard and the gate), `researcher` (does the checking),
  `context-engineer` (owns the Context Engine: packs, pins, pruning,
  metrics, budgets).
- **1 rule (35 total):** `research-standards` — the gate, what counts
  as a citation, staleness, gaps, ownership. The `eval-standards`
  rule now says every golden run records its context, and the hook
  warns when a skill's golden run has no `Context:` line (check 25).
- **10 templates (30 total):** research-brief, docs-check-report,
  compare-options, source-verify-report, benchmark-scan,
  changelog-scan, context-pack, research-handover, evidence-pack,
  research-report.
- **Commands wired:** `/context` (context-engineer + the context
  skills) and `/research` (research-lead + research-first +
  docs-check + evidence-pack) no longer carry their Phase 5
  `Requires` notes. `/compare` chains `compare-options`; `/spec`
  and `/plan` carry the research-first gate; `/golden` records the
  context used. No new commands in this phase.
- **Validators extended:** `validate_core.py` checks the Research
  and context families, the roster, the context format, the gate
  wiring, and the licence-check/licence-audit line; `run_evals.py`
  runs both new self-tests as globals and checks
  `scripts/context-metrics.json` covers all 94 skills and matches
  what `measure` produces now; the hook grows to 25 checks.
- Proof run: the same golden runs, measured both ways — the old way
  (full skills + whole files pasted) vs the new way (descriptions +
  pack) — 4,059 tokens down to 393, a 90.3% saving, for the same PASS
  (research-first + docs-check + evidence-pack, evals 94/94 + 110/110);
  a spec with no citation is refused by the gate, a stale citation is
  refused naming the entry (183 days old), and a pruned pack keeps
  every pinned item (3/3) while the filed entry is dropped and the
  filed file stays on disk. See [docs/CONTEXT-ENGINE.md](docs/CONTEXT-ENGINE.md) and
  [docs/RESEARCH.md](docs/RESEARCH.md).

## Phase 9 — Ship and operate

- **Ship and operate family — 24 skills (117 total):** `docker-setup`,
  `ci-setup`, `deploy`, `deploy-checklist`, `env-audit`,
  `logging-setup`, `health-check`, `rollback-plan`, `release` (the
  release-preparation skill, already there — the family counts it,
  it is not duplicated), `kubernetes-setup`, `monitoring-setup`,
  `backup-plan`, `restore-runbook`, `on-call-handover`, `postmortem`,
  `incident-comms`, `deploy-verification`, `release-rollout`,
  `version-tag`, `secrets-rotation`, `cost-monitor`, `uptime-slo`,
  `load-test`, `disaster-recovery`. The operate-side incident skills
  are the runbook, comms, and postmortem; `incident-plan` and
  `incident-response` stay in the Security family and are not counted
  twice. `release` prepares (checklist, changelog, version, rollout
  note, rollback note); `release-rollout` moves the version to users
  in stages, on green signals, never on a timer — the two name each
  other so the line stays visible.
- **8 agents (84 total):** `devops-engineer` (owns the path from a
  reviewed change to a running service), `docker-engineer`,
  `ci-engineer`, `kubernetes-engineer`, `monitoring-engineer`,
  `incident-engineer`, `cost-engineer`, `support-engineer`.
- **14 templates (44 total):** dockerfile, docker-compose,
  ci-workflow, nginx-config, deploy-checklist, rollback-plan,
  health-check, monitoring-dashboard, incident-runbook, release-notes,
  env-audit, logging-config, backup-restore, on-call-handover.
- **The tool (`scripts/peak_ship.py`, stdlib only):** deploys one
  version of a small service into versioned release directories
  under `.devpeak/ship/`, switches the `current` link, starts the
  service, and proves it with a health check on 127.0.0.1. A deploy
  whose health check fails rolls back to the previous version
  automatically, then reports the failure. `self-test` proves the
  whole flow in a fresh temp dir: good version deploys, bad version
  fails health and rolls back on its own, fixed version deploys,
  manual rollback returns to the good version.
- **Commands wired:** `/docker` (docker-engineer + docker-setup +
  health-check) and `/ci` (ci-engineer + ci-setup) no longer carry
  their Phase 5 `Requires` notes — no command fronts a later phase
  now. `/deploy`, `/rollback`, `/health`, `/monitor`, `/incident`,
  `/backup`, `/restore`, `/version`, `/tag`, `/checklist`,
  `/postmortem`, `/publish` chain the new crew and skills;
  `/release` gains the rollout step and keeps the Shield gate. No new
  commands in this phase.
- **Validators extended:** `validate_core.py` checks the Ship family,
  the roster, the templates, the tool, and the command wiring, plus
  the release/release-rollout line; `run_evals.py` runs the Peak Ship
  self-test as a global; CI gains a Peak Ship step. Provenance covers
  all 153 skills; context metrics cover all 153 skills, top user
  `studio-help` at 9,434 tokens — the one honest over-budget skill,
  it lists the whole roster.
- Proof run: an example app deployed end to end using only the
  studio's own checklists, skills, and templates — good version
  live and healthy, bad version deployed and rolled back by its
  failed health check, fixed version live, manual rollback back to
  the good version, every step proven by the health endpoint naming
  the live version. Docker and Kubernetes are not available on this
  VM, so the container and cluster skills are written and statically
  validated, not executed against a real runtime — the proof uses
  `peak_ship.py` as the local equivalent, and says so. See
  [docs/SHIP.md](docs/SHIP.md).

## Phase 10 — Mobile + AI depth

- **Mobile family — 16 skills (153 total):** `mobile-screen`,
  `mobile-nav`, `mobile-state`, `mobile-forms`, `mobile-api-client`,
  `offline-sync`, `push-setup`, `mobile-notifications`, `deep-links`,
  `store-listing`, `app-release`, `mobile-testing`,
  `mobile-accessibility`, `mobile-performance`, `mobile-theming`,
  `mobile-error-states`. The family is the cross-platform workflow
  (screens, nav, offline, push, store, release, deep links); the
  stack deep-dives stay in their stacks — `react-native-setup` and
  `flutter-setup` are the stack skills, and the React Native /
  Flutter specialists are the mobile crew, so no separate
  mobile-engineer is created.
- **AI and LLM family — 20 skills (153 total):** `llm-feature`,
  `llm-endpoint`, `llm-streaming`, `llm-caching`, `prompt-design`,
  `prompt-versioning`, `rag-setup`, `rag-chunking`, `rag-retrieval`,
  `agent-build`, `agent-tools`, `agent-handoff`, `eval-set`,
  `model-compare`, `model-fallback`, `cost-audit-ai`, `guardrails`,
  `ai-privacy`, `ai-telemetry`, `ai-incident`. `guardrails` is the
  runtime guardrail design for a shipped feature — distinct from
  `prompt-injection-review` (Phase 7 Security), which scans prompts
  for injection; the two name each other so the line stays visible.
  `eval-set` writes the eval set a feature is judged against, before
  the feature is built.
- **6 agents (90 total):** `llm-engineer` (strong; owns the LLM
  feature end to end), `rag-engineer`, `prompt-engineer`,
  `agent-engineer` (strong; owns the agents, their tools, and their
  stop rules), `product-analyst`, `growth-engineer`.
- **22 templates (66 total):** mobile screens (12) — mobile-screen,
  mobile-navigation-map, mobile-offline-sync-plan,
  mobile-push-notification, mobile-store-listing,
  mobile-app-release-checklist, mobile-deep-link-map,
  mobile-error-states, mobile-form, mobile-theme, mobile-api-client,
  mobile-test-plan; AI features (10) — llm-feature-spec, rag-pipeline,
  prompt-template, eval-set, guardrail-policy, model-comparison,
  ai-cost-budget, agent-spec, ai-incident-runbook,
  llm-endpoint-contract.
- **The tool (`scripts/peak_rag.py`, stdlib only):** honest local
  retrieval over plain files — chunking at the document's joints
  (headings and paragraph breaks), TF-IDF with a
  light stemmer, number-word normalisation (`five` matches `5`),
  and a heading boost; HTML comments are skipped at chunk time, so
  boilerplate never outranks content. `index` builds
  `.devpeak/rag/index.json`, `ask` prints ranked chunks with file,
  line, score, and snippet, `eval` runs an eval set (questions with
  expected source files) and exits 1 on any failure. A question the
  documents cannot answer returns nothing — the answer is "I do not
  know", never an invented answer. `self-test` proves the flow in a
  fresh temp dir. The default eval set
  (`core/ai/rag-eval-set.json`) asks ten questions about the studio's
  own docs.
- **Commands wired:** `/mobile` (stack specialists + mobile-screen,
  mobile-nav, mobile-state, mobile-testing), `/ai-feature`
  (llm-engineer + llm-feature, prompt-design, eval-set, guardrails,
  llm-endpoint), `/golden` (eval-set for AI and RAG skills),
  `/team-mobile` (mobile-nav, offline-sync, mobile-testing),
  `/team-ai` (llm-engineer + prompt-design, eval-set, guardrails,
  llm-endpoint). No new commands in this phase.
- **Validators extended:** `validate_core.py` checks both families,
  the AI + product roster, the templates, the RAG tool and its eval
  set, the guardrails / prompt-injection-review line, and the command
  wiring — and refuses a `mobile-engineer` agent, so the family
  never gains a second owner; `run_evals.py` runs the Peak RAG
  self-test and the RAG eval over the studio's own docs as globals;
  CI gains both Peak RAG steps. Provenance covers all 153 skills;
  context metrics cover all 153 skills, top user `studio-help` at
  9,434 tokens — the one honest over-budget skill, it lists the
  whole roster.
- Proof run (fresh temp repos, `/tmp/devpeak-phase10-proof/`): one
  mobile app feature and one RAG feature, both with evals green. The
  mobile feature is a loans list screen with navigation map and
  offline-sync plan, built from the studio's own skills and
  templates — its logic (four screen states, screen-local filter,
  plain-word error messages, offline queue draining in order once
  each, failed write staying queued, last-write-wins conflict) is
  executed with Node: `node --test` 10/10 pass. The `.tsx` screen
  file is written-only — no React Native toolchain exists on this
  machine, so it is not executed or typechecked, and the proof says
  so. The RAG feature indexes three loans docs with `peak_rag.py`
  and runs its eval set 3/3 green, with an unanswerable question
  returning "I do not know"; the studio-docs eval set runs 10/10.
  Evals: 153/153 skills + 110/110 commands, 15 globals PASS. See
  [docs/MOBILE.md](docs/MOBILE.md) and [docs/AI.md](docs/AI.md).

## Phase 11 — Security + compliance depth

- **Security family complete — 20 skills (155 total):** the 18
  from Phase 7, plus `pentest-run` and `supply-chain-sign` — the
  two genuine gaps the depth work exposed. `pentest-run` runs the
  executable pentest: boot the server and run the scripted
  black-box checks (auth, ownership, input safety, headers,
  cookies) with a pass/fail per check; `supply-chain-sign` signs
  and verifies the shipped content (hash manifest over every skill
  file and every example file). The family is still one family
  with executable depth, not two families: `pentest-prep` points
  at `pentest-run`, `compliance-check` points at the automated
  review, `supply-chain-audit` points at signing, and
  `threat-model` points at the executable threat-model format.
  No new agents in this phase — the Phase 7 security crew owns
  the depth.
- **4 templates (70 total):** threat-model, pentest-runbook,
  compliance-report, supply-chain-record — each with when-to-use
  and when-not-to-use notes.
- **The tool (`scripts/peak_security.py`, stdlib only):**
  `review --example <name>` runs the full security review for
  one example (Shield scan, studio-check, threat-model parse,
  data-handling note, pentest where the example has a server);
  `review-all` runs all 12 examples plus the studio-level signing
  check and exits 1 if any check fails; `pentest --example
  <name>` boots the server and runs the scripted black-box checks
  from the example's `PENTEST-TARGETS.json` (login, protected
  routes with and without a token, mutating routes without a
  token, the ownership flow, one injection-style probe, security
  headers); `sign` writes the hash manifest
  (`core/shield/SIGNATURES.json`) over every skill file and every
  example file, and `verify` re-hashes the tree and fails on any
  missing, changed, or extra file — an integrity manifest, not a
  cryptographic signature with a private key, and the file says
  so. `self-test` proves the tool in a fresh temp dir (10 checks:
  a clean example passes; duplicate check ids are all counted; a
  planted secret, an over-broad workflow permission, and an
  auth-disabled server each fail the review naming the check; sign
  then verify passes; verify fails on a tampered file).
- **The 12 worked examples (`examples/`, 12 total):**
  saas-starter, api-only, landing-page, ecommerce, realtime-chat,
  ai-chatbot, mobile-app, blog-cms, dashboard, marketplace,
  booking, portfolio. Each is small but real — code plus a README
  (what it demonstrates, which skills and commands built it, a
  `## Data` section) plus a THREAT-MODEL.md. Nine have a Node
  server (stdlib only, no dependencies, ports 37101–37109); two
  are static pages with no backend; mobile-app's screens are
  written-only (no React Native toolchain on this machine) and
  its offline queue and deep-link logic are executed. Every
  example passes the Shield scan and the security review.
- **The compliance checklist (`core/shield/compliance-checklist.md`,
  C1–C10):** shield-clean, env-documented, threat-model-complete,
  data-handling-documented, auth-enforced, ownership-enforced,
  input-safe, headers-and-cookies, signing-verified
  (studio-level), dependencies-audited. Each check is PASS, FAIL,
  or N/A with a reason; nothing is assumed met. What it does not
  cover is stated in the checklist itself: no live external
  pentest, no known-vulnerable-version audit (the examples carry
  no dependencies), no named-regulation claim.
- **Commands wired:** `/pentest-prep` chains `skill:pentest-run`
  (the scripted pentest runs after the test pack);
  `/compliance` chains `agent:shield-engineer` (the automated
  review is the evidence); `/shield` chains
  `agent:security-auditor` (the full security review);
  `/deps` chains `skill:supply-chain-sign` (sign after the audit,
  verify before the release); `/security-review` chains
  `skill:threat-model` (the change must hold against its threat
  model). No new commands in this phase.
- **Validators extended:** `validate_core.py` checks the two new
  skills, the depth templates, the 12 examples (each with README,
  THREAT-MODEL.md, package.json, and a `## Data` section), the
  depth links between the old and new skills, and the command
  wiring; `run_evals.py` runs the Peak Security self-test and
  `review-all` as globals; CI sets Node up before the eval step
  (the review boots Node servers) and gains the security-review
  and supply-chain-verify steps in both the validate job and the
  release gate. The validator itself grew past 1,000 lines, so
  the family rosters moved to `scripts/validate_data.py` (pure
  data, no logic) and the validator is 951 lines again. The
  hook caught two real issues in this phase's own work: a literal
  fake secret in the self-test (now built at runtime with
  `secrets.token_hex`) and the oversized validator. Provenance
  covers all 155 skills; context metrics cover all 155 skills
  (`pentest-run` 1,154 tokens, `supply-chain-sign` 1,075 tokens);
  top user `studio-help` at 9,501 tokens — the one honest
  over-budget skill, it lists the whole roster.
- Proof run (fresh temp repos, `/tmp/devpeak-phase11-proof/`): the
  full Shield + security review pass on all 12 examples — 12/12
  PASS, with the scripted pentest green on all 9 server examples
  and 84 example tests passing (9 + 7 + 6 + 7 + 7 + 6 + 7 + 6 + 7
  + 5 + 4 + 13). A planted-hole test on a copy of saas-starter
  (a secret, an over-broad permission, an unauthenticated
  endpoint) fails the review naming all three, and passes again
  after the fix. Evals: 155/155 skills + 110/110 commands, 17
  globals PASS. See [docs/SECURITY.md](docs/SECURITY.md).

## Phase 12 — Docs, growth, integrations

Phase 12 makes the studio document itself, grow on purpose, and
connect to the world — and finishes the template library to 180
starting points. See [docs/DOCS.md](docs/DOCS.md) for the full user
guide and the template index.

- **Docs and handover family — 16 skills (191 total):** `readme`,
  `api-docs`, `changelog`, `user-guide`, `handover-doc`, `doc-sync`,
  `adr-writer`, `runbook`, `doc-review`, `doc-structure`,
  `migration-guide`, `tutorial-writer`, `release-notes-writer`,
  `contribution-guide`, `glossary-writer`, `support-docs`. The lines
  that matter: `changelog` writes this project's changelog while
  `changelog-scan` reads an upstream one; `handover-doc` is the
  maintainer handover while `session-handover` is the next-session
  note; `runbook` covers any operation while `restore-runbook` and
  `incident-runbook` are the two named cases.
- **Growth and product family — 12 skills (191 total):**
  `analytics-setup`, `seo-audit`, `landing-optimise`, `pricing-page`,
  `onboarding-flow`, `feedback-loop`, `funnel-analysis`,
  `experiment-design`, `retention-plan`, `launch-checklist`,
  `competitor-watch`, `activation-metric`. Measure first, change one
  thing, record the result.
- **Integrations family — 8 skills (191 total):**
  `payment-integrate`, `maps-integrate`, `storage-integrate`,
  `oauth-integrate`, `webhook-consume`, `api-client-gen`,
  `email-integrate`, `search-integrate`. One provider at a time,
  proved against the provider's test mode or sandbox.
- **5 agents (95 total):** `technical-writer` (fast; owns the
  project's docs), `api-documenter` (fast; owns the API reference),
  `scaffolder` (fast; builds the starting shape), `prototyper`
  (default; proves ideas with working things), `estimator` (default;
  turns a spec into an estimate). The Docs + process roster is now
  complete: the researcher was already there, and the
  technical-director owns ADRs.
- **Templates — 180 in 13 groups:** briefs + specs 14, ADRs +
  contracts 12, modules + endpoints 24, components + forms 22,
  data + migrations 14, mobile screens 12, AI features 10, tests +
  evals 16, Docker + CI + nginx 14, docs + release 16, security +
  incidents 10, memory + instincts 6, research + reports 10. Every
  template carries when-to-use and when-not-to-use notes, and each
  one is a genuinely distinct starting point — no near-duplicates
  were written to reach the count.
- **Commands wired:** `/readme` (technical-writer + readme +
  doc-review), `/docs` (technical-writer + doc-structure + doc-sync
  + doc-review), `/api-docs` (api-documenter + api-docs +
  doc-review), `/handover` (producer + handover-doc), `/adr`
  (technical-director + adr-writer), `/onboarding`
  (technical-writer + contribution-guide + onboarding-flow), `/faq`
  (technical-writer + support-docs). No new commands in this phase.
- **Validators extended:** `validate_core.py` checks the three
  families, the Docs + process roster, the template groups at
  target, the command wirings, and the distinction lines;
  `run_evals.py` runs the per-skill evals and a template-coverage
  global; CI checks the template count on every run. Provenance
  covers all 191 skills; context metrics cover all 191 skills, top
  user `studio-help` at 10,642 tokens — the one honest over-budget
  skill, it lists the whole roster.
- **Docs:** this section, `docs/DOCS.md` (the docs system user
  guide + the full 180-template index), WORKFLOWS.md Phase 12
  section, getting-started `/readme` example, studio-help roster
  lists 191 skills and 95 agents. Two stale docs were fixed along
  the way: getting-started §3 still said "153 skills after Phase
  10" and carried a duplicated closing line in §2.
- Proof run: the stranger test — a loans list endpoint shipped
  following only the public docs (README + getting-started + docs/ +
  templates, no builder notes): brief → spec → endpoint spec →
  test plan → module (route + service + repository + schema + test)
  → **8/8 tests green**, endpoint proved live (page 1 returns
  L-001/L-002, page 2 returns L-003/L-004, page_size 99 clamps to
  50 with `clamped: true`, page_size 0 returns 400 naming the
  parameter), README written from the readme template with every
  command in it green from a clean run. The doc checks passed too:
  getting-started's 191-skill count matches the repo, all relative
  .md links in docs/ + README resolve, every template path the
  docs name exists, and Shield `--project` is clean on the
  stranger's project. Two gaps were found by the read-through
  before the run and fixed in the repo (the §3 count and the §2
  duplicate line); the run itself found no further gap. The evals
  caught one more regression this phase: the RAG eval over the
  studio's own docs fell to 8/10 after the new docs landed — the
  install guides' "Try it" chunks outranked getting-started §2,
  whose intro shared one 70-token chunk with the loop list. Fixed
  without touching the retriever: a "### The loop" sub-heading in
  getting-started §2, so the quickstart intro is its own short
  chunk, and one eval question reworded to ask what HARNESS-MAP.md
  actually answers (which folders the generated views live in).
  RAG eval back to 10/10. The question fix follows the Phase 10
  rule — fix the retrieval or the question, never the expected
  answer. Evals: 191/191 skills + 110/110 commands, 18 globals PASS.

## Phase 13 — Evals at scale

Phase 13 turns the evals into a system and publishes the honest
count: what exists, what is missing, and what the plan never named.
See [docs/EVALS.md](docs/EVALS.md) for how evals work,
[docs/COVERAGE.md](docs/COVERAGE.md) for the coverage audit, and
[docs/EVAL-REPORT.md](docs/EVAL-REPORT.md) for the published report
— generated from a real run, never hand-written.

Current: 123 agents, 316 skills, 35 rules, 110 commands, 180 templates.

- **Coverage audit (new):** `scripts/coverage.py` generates
  `core/skills/INDEX.md`, `core/agents/INDEX.md` and
  `docs/COVERAGE.md` from the plan's §7 roster and §8 families.
  True numbers: 196 of 320 skills (61.2%, counting the 10 Team
  views as commands), 124 skills still missing (42 named in the
  plan, 82 unnamed slots), 91 of 120 agent seats present. The
  missing skills are Phase 2 remainder work, scheduled after Phase
  14 — they are not built here and not claimed here. Two honest
  findings: Ship is 22 of 24, not 24 of 24 (the plan names
  `backup-plan` under Data and `load-test` under Quality testing);
  the Prototype family is empty (0 of 12). The audit also caught
  its own bug in the same phase: the totals line said "29 named"
  (the agent missing count, copied across) and one family printed
  "-1 unnamed slots" — both fixed, and the audit now computes the
  split instead of hard-coding it.
- **Golden-run matrix (new):** `scripts/run_evals.py` writes
  `scripts/eval-matrix.json` — every skill × Claude Code, Codex
  and Antigravity, with cost tier, context tokens and measured
  time per cell. The rows are labelled simulated: each cell proves
  the skill reaches the harness view intact, not a live harness
  run (no live harness exists on this machine — Codex CLI is not
  logged in, Claude Code and Antigravity CLIs are absent).
  191/191 skills static-PASS, 573/573 harness cells PASS.
- **Context budgets enforced (new):** a skill over the 2,000-token
  full-load budget now FAILS the eval run, unless it is listed in
  `scripts/context-budget-exceptions.json` with its reason and its
  measured token count — and a stale exception fails too. The only
  exception is `studio-help` (14,363 tokens — it lists the whole
  roster; its sections load through `context-retrieve` instead of
  whole).
- **Studio tests (new):** `studio-tests/` — 971 checks, 0 fail,
  run by `python3 studio-tests/run_tests.py` (also in CI). One
  check per item: core structure (240), golden runs (191),
  consistency (105), sync (43), the hook engine (52), PeakShield
  (20), Peak Memory (11), the context flows and budget gate (198),
  commands (111). Each assertion lives in exactly one test file.
- **Removal log (new):** `core/shield/REMOVAL-LOG.md` — the
  two-loss rule, published. It starts empty: no skill lost its
  eval twice in this phase (the 31 golden-run label normalisations
  were edits, not losses).
- **World-best scoreboard (new):** `docs/EVAL-REPORT.md` carries
  the plan §16 scoreboard with honest statuses — parity simulated
  only, coverage 196/320 red, install timings and head-to-head not
  yet measured (Phase 14), adoption not yet measured, cost honesty
  green (per-skill costs + the removal log).
- **Hook check 20 extended:** the hand-edited-generated-file check
  now knows the second generator — a file carrying the coverage.py
  marker is genuinely generated, but only at the three paths
  coverage.py writes; anywhere else it is still a generated file
  in the wrong place. The eval-report generator's marker is
  registered the same way.

## Phase 14 — Polish + Grand v1.0 release

Phase 14 is the release phase: fresh-install proof, cleaned examples,
community files, and the v1.0.0 tag — with the scope stated plainly
instead of rounded up. See [docs/FRESH-INSTALL.md](docs/FRESH-INSTALL.md)
for the install proof, [docs/HEAD-TO-HEAD.md](docs/HEAD-TO-HEAD.md) for
the rival comparison, [docs/GOOD-FIRST-ISSUES.md](docs/GOOD-FIRST-ISSUES.md)
for the first-contributor list, and [docs/ANNOUNCEMENT.md](docs/ANNOUNCEMENT.md)
for the release announcement (draft — not published anywhere yet).

- **Fresh-install test (new):** `scripts/fresh_install_test.py`
  clones the repo into a fresh temp dir, runs the full gate inside
  the clone (validate, sync drift, 990 studio tests, eval harness,
  report check, Shield, coverage audit), then installs each harness
  view into a fresh empty project the way this README says to.
  Measured on 1 Dec 2026: clone 4.5 s, gate 54.2 s, all four
  installs PASS (Claude Code 0.4 s, Codex 1.0 s, Antigravity 0.3 s,
  Cursor/OpenCode 0.3 s) against the 5-minute budget. The results
  are committed (`scripts/fresh-install-results.json`,
  `docs/FRESH-INSTALL.md`); `validate_core.py` checks the record
  exists, passed, and matches a fresh render. What it is not: a
  live harness run — the harness rows test the generated views, not
  a run through a harness. The clone is local, not over the network.
- **A real bug the test caught (fixed):** the Codex pre-commit
  install was a silent no-op. Git runs hooks with stdin from
  /dev/null, and the hook with no files and nothing on stdin
  checked 0 files and exited 0 — so the documented install
  (`cp core/hooks/studio-check.py .git/hooks/pre-commit` plus
  `cp -r core/hooks/studio_check .git/hooks/studio_check`) passed
  every commit. The hook now falls back to the staged files
  (`git diff --cached --name-only`) in that case: a staged secret
  blocks, a staged clean file passes, nothing staged passes with 0
  files checked. Three new hook tests cover it (test_hooks 52 →
  55). The installed-hook layout for Claude Code / Antigravity —
  the hook command assumes the studio repo — is still open, and is
  recorded as good-first-issue 10 instead of being left silent.
- **Examples cleaned:** all 12 re-run fresh (84 tests, 0 fail;
  `review-all` 12/12 PASS). Every server README now names its
  `GET /health` check (`{"ok":true,"version":"0.1.0"}`); root `/`
  has no route and answers 404 by design, except blog-cms (blog
  home page) and dashboard (dashboard page). The two static pages
  name their `python3 -m http.server` command (both verified HTTP
  200). New [examples/README.md](examples/README.md) index.
- **Community files (new):** `.github/ISSUE_TEMPLATE/` (bug report,
  feature request, skill proposal — each asks for the proof, not
  just the wish), `.github/PULL_REQUEST_TEMPLATE.md`,
  `CODE_OF_CONDUCT.md`, `docs/GOOD-FIRST-ISSUES.md` (11 real gaps,
  each with its files and its definition of done), and a
  Discussions pointer in `CONTRIBUTING.md` for questions and ideas.
- **Head-to-head published (new):** `docs/HEAD-TO-HEAD.md` —
  DevPeak vs ECC and the Game Studios lineage on development depth,
  parity, install time and proof per skill. Star counts checked
  live on 1 Dec 2026 (ECC 314,005; Game Studios 41,645; the
  Antigravity port 27; DevPeak 0). DevPeak loses the adoption row
  outright and says so.
- **Scoreboard now:** parity SIMULATED (573/573 cells), test suite
  GREEN (990 checks, 0 fail), install MEASURED, coverage RED
  (91/120 agents, 196/320 skills, 110/110 commands, 35/32 rules),
  head-to-head PUBLISHED, adoption NOT YET MEASURED, cost honesty
  GREEN. See `docs/EVAL-REPORT.md`.
- **The scope, stated plainly:** v1.0.0 ships 95 agents and 191
  skills (196 of the planned 320, counting Team views as
  commands). The systems are complete — Memory, Shield, Context
  Engine, Research, Ship, evals at scale, 180 templates — but the
  roster is partial: the missing ~124 skills are Phase 2 remainder
  work (Prototype is 0/12) plus unbuilt families, scheduled after
  this release. The v1.0.0 tag is created locally; whether v1.0.0
  ships as-is or waits for the remainder is a decision for the
  maintainer, recorded in the announcement and the changelog, not
  assumed here.

## Phase 2 remainder — slice 1: Prototype family (12 skills)

The first slice of the Phase 2 remainder finishes the least-built
family: Prototype and explore, 0/12 → 12/12. Current: 95 agents,
203 skills, 35 rules, 110 commands, 180 templates. Coverage:
208 of 320 (65.0%), 112 skills still missing (36 named in the
plan, 76 unnamed slots).

- **The 12 skills:** the 6 the plan names — prototype, spike,
  poc-to-production, cut-scope, mvp-scope, experiment — plus the
  6 slots the plan leaves unnamed ("+ 6 more"), named in this
  slice: wireframe, clickable-prototype, stub-api,
  prototype-review, demo-prototype, prototype-measure. No new
  agents (the prototyper already exists in the Docs + process
  roster) and no new commands (the plan names none for this
  family).
- **Validators extended:** `validate_core.py` gains
  `check_prototype()` — the 12 skills, the prototyper agent, and
  the distinction lines between near neighbours (prototype vs
  spike, experiment vs experiment-design, cut-scope vs mvp-scope,
  wireframe vs clickable-prototype, prototype-review vs
  code-review, prototype-measure vs experiment and
  context-measure). The coverage audit regenerates with the
  family at 12/12. `studio-help` lists all 12 in the roster
  (203 skills) and grew to 11,109 tokens — still the one
  context-budget exception, its recorded token count updated in
  `scripts/context-budget-exceptions.json`.
- **Proof run:** a clickable loans prototype built following only
  the 12 new skills, in a fresh temp repo (proof log + project
  saved under `workspace/devpeak-live-tests-proof/
  phase2-slice1-prototype/`): floor → wireframe → stub API →
  clickable flow → measurement → review → gate → demo. The
  verifier (`verify.js`, stdlib Node) ran **13/13 checks green
  on the first run** — every link leads somewhere, the stub
  answers the contract (5 loans, not-found error), the apply
  form reaches the confirmation, no backend anywhere. Two
  honest limits are recorded in the proof itself: the
  stranger-timing criterion was proved mechanically, not by a
  timed human run (still owed before the rebuild), and the
  email-first experiment lost on step count (2 vs 1) with no
  real users, so no preference is claimed. The
  poc-to-production gate on the prototype itself returned
  rebuild properly, NOT ship — every gate failed, as it should.
  Evals: 203/203 skills + 110/110 commands, all globals PASS;
  studio tests 1014/1014.

## Phase 2 remainder — slice 2: Build backend family (24 skills)

The second slice finishes the biggest remaining gap: Build backend,
6/30 → 30/30. Current: 101 agents, 227 skills, 35 rules,
110 commands, 180 templates. Coverage: 232 of 320 (72.5%),
88 skills still missing (29 named in the plan, 59 unnamed slots).

- **The 24 skills:** the 7 the plan names that were still missing —
  rbac-setup, email-setup, cache-setup, search-setup,
  realtime-setup, webhook-setup, billing-setup — plus the 17 slots
  the plan leaves unnamed ("+ 18 more", one already filled by
  node-queues), named in this slice: api-versioning, rate-limit,
  pagination, error-handling, request-validation, service-layer,
  repository-pattern, middleware, background-worker, cron-job,
  event-handler, graphql-api, websocket-api, dto-design, cache-layer,
  connection-pool, api-gateway. The plan's 9 backend agents are now
  all present — the 6 that were missing (payments-engineer,
  queue-engineer, realtime-engineer, search-engineer,
  email-engineer, file-engineer) were built in this slice. No new
  commands (the plan names none for this family; /api, /crud and
  /auth already cover it).
- **Validators extended:** `validate_core.py` gains
  `check_build_backend()` — the 30 skills, the 9 agents, and 24
  distinction lines between near neighbours (rbac-setup vs
  auth-setup, email-setup vs email-integrate, cache-setup vs
  cache-layer, search-setup vs search-integrate, realtime-setup vs
  websocket-api, webhook-setup vs webhook-consume, billing-setup
  vs payment-integrate, and the rest). The coverage audit
  regenerates with the family at 30/30. `studio-help` lists all
  24 skills and all 6 agents and grew to 11,730 tokens — still
  the one context-budget exception, its recorded count updated.
- **The budget gate bit, and pruning won:** 4 of the new skills
  came in over the 2,000-token budget on first measurement
  (dto-design 2,052, cache-layer 2,022, connection-pool 2,134,
  api-gateway 2,124). All four were pruned to at/under budget
  (1,998 / 1,998 / 2,000 / 1,999) instead of excepted — the
  exception stays reserved for studio-help alone. Every Context
  line matches `peak_context.py measure` exactly (24/24).
- **Proof run:** a loans API built following only the 24 new
  skills, in a fresh temp repo (proof log + project saved under
  `workspace/devpeak-live-tests-proof/phase2-slice2-backend/`):
  versioned routes, RBAC, validation, one error shape,
  pagination with clamp, rate limiting, service + repository +
  DTO, cache with invalidation, a 2-connection pool, search,
  signed webhooks with retries, email outbox, interest-first
  billing, events feeding a worker, a once-a-day cron job, a
  one-shape GraphQL executor, a real websocket status channel,
  and an API gateway at the edge. The suite ran **16/16 checks
  green in under a second** — and the run caught three real
  bugs in the proof code itself (a wrong monthly-payment
  expectation, the gateway not versioning at the edge, and a
  process that lingered on unclosed sockets), all fixed and
  recorded in the proof log. Honest limits are recorded there
  too: the database is fake behind real pool discipline, mail
  and webhooks never leave the machine, GraphQL covers one
  query shape, and the websocket server does text frames only.
  Evals: 227/227 skills + 110/110 commands, all globals PASS;
  studio tests 1074/1074.

## Phase 2 remainder — slice 3: Build frontend family (23 skills + 4 agents)

The third slice finishes the second-biggest remaining gap: Build
frontend, 5/28 → 28/28. Current: 105 agents, 250 skills, 35 rules,
110 commands, 180 templates. Coverage: 255 of 320 (79.7%),
65 skills still missing (22 named in the plan, 43 unnamed slots).

- **The 23 skills:** the 7 the plan names that were still missing —
  a11y-check (audit a finished page for accessibility: WCAG,
  keyboard path, screen-reader labels, contrast, focus order),
  animation-pass (one motion pass over finished UI: transitions,
  micro-interactions, reduced-motion support, performance),
  design-system (the project's tokens, component rules, usage docs,
  versioning — one shared visual language), design-to-code
  (translate an approved design into working code, flagging what
  has no component), i18n-ready (strings out of code, locale
  routing, date/number/currency formatting, RTL readiness),
  seo-page (on-page SEO: title, meta, canonical, Open Graph,
  structured data, verified in a real render), theme-setup (the
  theme tokens every page reads) — plus the 16 slots the plan leaves
  unnamed ("+ 23 more", 5 already filled), named in this slice and
  recorded as slice-named, never as plan-named:
  component-library, form-validation, client-routing,
  data-fetching, loading-states, error-states, navigation,
  data-table, modal-dialog, dark-mode, image-optimise, font-setup,
  css-architecture, toast-notifications, charts-ui,
  keyboard-navigation. The plan's 7 frontend agents are now all
  present — the 4 that were missing (ux-engineer,
  design-system-engineer, animation-engineer, state-engineer) were
  built in this slice. No new commands (the plan names none for
  this family). Each skill states its distinction from its near
  neighbour in its own file; `validate_core.py` gains
  `check_build_frontend()` enforcing all 44 distinction lines.
  Every Context line matches `peak_context.py measure` exactly
  (23/23) — none of the new skills came in over the 2,000-token
  budget, though two sit within 4 tokens of it (error-states 1999,
  keyboard-navigation 1996), so any later edit re-measures first.
  `studio-help` lists all 23 skills and all 4 agents and grew
  11,730 → 12,262 tokens — still the one budget exception, its
  recorded count updated.
- **Proof run:** a loans dashboard built following only the 23 new
  skills, in a fresh temp repo (Node 24 stdlib only, no
  dependencies) and rendered in a real browser
  (chrome-headless-shell 159.0.8154.6): 6 loan rows with BDT
  amounts and due dates, sortable/filterable/paginated table, dark
  mode with no flash on load, error state with Retry, chart with a
  data-table fallback, skeleton loading, modal dialog, toasts.
  Contract tests 8/8 green; rendered checks 13/13 green,
  including document scrollWidth 375 ≤ innerWidth 390 at 390px.
  The run caught three real bugs in the proof code itself (a dialog
  made always-visible by `display: flex` beating `[hidden]` — the
  DOM checks passed and only the screenshot caught it; the page
  620px wide at 390px because `align-items: flex-start` sized
  `main` to its content's max-content; overflow on the table
  element itself not containing its anonymous table box in Chrome),
  all fixed and recorded in the proof log, with the honest limits
  (framework-free, so the Next.js parts are exercised as
  equivalents, not a Next.js build; fake API behind the real
  table contract; i18n structural with one locale). Proof saved at
  `workspace/devpeak-live-tests-proof/phase2-slice3-frontend/`.
  Evals: 250/250 skills + 110/110 commands, all globals PASS;
  studio tests 1128/1128.

## Phase 2 remainder — slice 4: Start and plan family (18 skills, no new agents)

The fourth slice finishes the biggest remaining gap: Start and plan,
4/22 → 22/22. Current: 105 agents, 268 skills, 35 rules,
110 commands, 180 templates. Coverage: 273 of 320 (85.3%),
47 skills still missing (12 named in the plan, 35 unnamed slots).

- **The 18 skills:** the 10 the plan names that were still missing —
  brainstorm (two or three approaches with honest trade-offs, one
  recommendation, the user's pick recorded), discovery (learn the
  problem from the people who feel it before fixing the goal),
  feasibility (technical, data, access, cost, time — a GO, NO-GO, or
  GO-IF verdict with the blocking question named), estimate (a size
  per milestone with its uncertainty and what would move it),
  task-breakdown (one-job tasks in build order, each with inputs,
  outputs, and a done-checklist), sprint-plan (fill one sprint
  within capacity: in, waiting, and the done line), sprint-status
  (done, in flight, blocked, next — every claim cited), roadmap
  (themes in order with dependencies and change-triggers),
  risk-register (the living list of what could go wrong, with
  likelihood, impact, owner, mitigation, and trigger),
  stakeholder-map (every stakeholder with interest, influence,
  decisions, and comms) —
  plus the 8 slots the plan leaves unnamed ("+ 8 more"), named in
  this slice and recorded as slice-named, never as plan-named:
  milestone-plan, dependency-map, assumption-log, capacity-plan,
  backlog-groom, sprint-retro, success-criteria, kickoff. No new
  agents: the plan names no agent group for this family — producer,
  technical-director, and estimator already exist and serve it. The
  plan's 14 Start + plan commands all existed; 8 of them are now
  wired to their skills (/brainstorm, /estimate, /tasks, /roadmap,
  /sprint, /status, /scope, /plan — the last now chains
  milestone-plan, task-breakdown, and dependency-map). No new
  commands invented. Each skill states its distinction from its near
  neighbour in its own file; `validate_core.py` gains
  `check_start_plan()` enforcing all 37 distinction lines. Every
  Context line matches `peak_context.py measure` exactly (18/18) —
  none came in over the 2,000-token budget (the largest is 1,249),
  so no pruning was needed. `studio-help` lists all 18 skills and
  grew 12,262 → 12,747 tokens — still the one budget exception, its
  recorded count updated.
- **Proof run:** the full Start-and-plan loop run on a fresh feature
  (monthly statements for the loans app) in a fresh temp repo, using
  only the new skills — discovery → brainstorm → feasibility →
  success-criteria → stakeholder-map → kickoff → brief → spec →
  roadmap → milestone-plan → estimate → task-breakdown →
  dependency-map → assumption-log → risk-register → capacity-plan →
  backlog-groom → sprint-plan — then one sprint task executed end to
  end: the statement-data service (`statementRows`, Node 24 stdlib
  only) with **8/8 tests green**, including the float trap the
  fixtures were designed to catch (10010 × 9% / 12 = 75.075, which a
  naive round gives as 75.07 — the service returns 75.08, half-up).
  Sprint-status verdict "on track"; milestone M1 met. Proof saved at
  `workspace/devpeak-live-tests-proof/phase2-slice4-start-plan/`.
  Honest limits are recorded in the proof log: a one-person run (no
  team in the kickoff or retro), risk R1 not retired (the accountant
  has not confirmed the rounding against the real spreadsheet), M2/M3
  planned but not built, no live harness run. Evals: 268/268 skills
  + 110/110 commands, all globals PASS; studio tests 1164/1164.

## Phase 2 remainder — slice 5: Data family (17 skills + 5 agents)

The fifth slice finishes the Data family: 3/20 → 20/20.
Current: 110 agents, 285 skills, 35 rules, 110 commands, 180
templates. Coverage: 290 of 320 (90.6%), 30 skills still missing
(5 named in the plan, 25 unnamed slots).

- **The 17 skills:** the 7 the plan names that were still missing —
  seed-data (small, realistic, idempotent seed data from the data
  model), query-optimise (read the plan, fix the query or the
  index, prove the improvement with measured timings),
  data-import (one real external file into the tables, with a dry
  run, validation, and counts reconciled), data-export (a named
  extract with format, scope, counts, and personal data handled),
  index-audit (the indexes a workload actually uses, the ones it
  never touches, and the ones missing), etl-pipeline (a repeatable
  nightly load with schedule, failure handling, and a reconciliation
  that proves every row moved), data-quality (the rules a dataset
  must pass before it is trusted, with a verdict that blocks use) —
  plus the 10 slots the plan leaves unnamed ("+ 10 more"), named in
  this slice and recorded as slice-named, never as plan-named:
  schema-review, query-plan, data-dictionary, audit-log,
  soft-delete, multi-tenant-data, data-retention,
  replication-setup, data-partition, data-anonymise. **The 5
  agents:** the plan's Data group, all missing until now —
  cache-engineer, migration-engineer, analytics-engineer,
  etl-engineer, backup-engineer (database-engineer already
  existed). The plan names no new commands for this family; /backup
  is now owned by backup-engineer instead of devops-engineer, and
  /seed now chains seed-data instead of migration. No new commands
  invented. Each skill states its distinction from its near
  neighbour in its own file; `validate_core.py` gains
  `check_data()` enforcing all 49 distinction lines. Every Context
  line matches `peak_context.py measure` exactly (17/17) — none
  came in over the 2,000-token budget (the largest is 1,799), so no
  pruning was needed. `studio-help` lists all 17 skills and all 5
  agents and grew 12,747 → 13,319 tokens — still the one budget
  exception, its recorded count updated. Its own Context line said
  ~11,109, stale since at least Phase 13 — corrected to ~13,319
  in the same step.
- **Proof run:** the whole Data loop run on a real local
  PostgreSQL 16 (`slice5_loans`, 480,005 loans) — migration 001
  applied, rolled back, and re-applied; the seed run twice with
  identical counts (3 borrowers, 5 loans); a data-quality check
  that caught 3 planted bad rows (1 NULL due_date, 1 negative
  amount, 1 dangling borrower) and passed clean after the fix,
  after which migration 002 added the borrower foreign key and a
  dangling insert was refused by the database; an index audit on
  480,000 loans that found the overdue query doing a parallel
  sequential scan (58.2 ms) and fixed it with one composite index
  (0.45 ms, ~130× faster, 312 overdue rows); an export + import
  round-trip that preserved all 480,005 rows; a 1,200-row partner
  import reconciled exactly (1,184 created, 12 duplicates skipped,
  4 rejected — and a second run created 0 rows); a nightly ETL load
  of 12,400 payments into 124 branch-day totals, re-run loading 0
  new rows, with the sums reconciled to the taka (32,227,200 =
  32,227,200); an audit-log trigger that recorded the actor and the
  before/after of a status change and refused an UPDATE against the
  log itself; soft-delete hiding, restoring, and purging a loan;
  three multi-tenant leak tests returning 0 rows; a retention purge
  (1,290 → 50 activity logs); a monthly partition of payments with
  pruning proved by the plan; an anonymised copy with zero real
  phones, national IDs, or emails surviving; a pg_dump backup
  restored with identical counts (480,006 loans); and a streaming
  standby on port 5433 (state `streaming`, async) that served reads
  (480,006 loans) and, after the primary was stopped, promoted in
  4 seconds and accepted a write. Proof saved at
  `workspace/devpeak-live-tests-proof/phase2-slice5-data/`. Evals:
  285/285 skills + 110/110 commands, all globals PASS; studio
  tests 1208/1208.

## Phase 2 remainder — slice 6: Quality testing family (17 skills, no new agents)

The sixth slice finishes the Quality testing family: 7/24 → 24/24.
Current: 110 agents, 302 skills, 35 rules, 110 commands, 180
templates. Coverage: 307 of 320 (95.9%), 13 skills still missing
(2 named in the plan, 11 unnamed slots).

- **The 17 skills:** the 3 the plan names that were still missing —
  visual-regression (screenshot and pixel-diff testing: baselines,
  thresholds, masked regions, reviewed before any baseline moves),
  mutation-test (seed small faults and prove the suite kills them —
  a mutation score, not a coverage number), flaky-fix (triage,
  quarantine, and fix tests that pass and fail on the same code) —
  plus the 14 slots the plan leaves unnamed ("+ 14 more"), named in
  this slice and recorded as slice-named, never as plan-named:
  coverage-gate, test-data, snapshot-test, property-test, api-test,
  performance-test, accessibility-test, regression-test,
  test-isolation, test-review, chaos-test, database-test,
  mock-strategy, acceptance-test. No new agents (the plan names no
  agent group for this family — the Quality group of 9 already
  exists in full and serves it). The plan's Quality commands all
  existed; /flaky now chains flaky-fix and /regression now chains
  regression-test. No new commands invented. Each skill states its
  distinction from its near neighbour in its own file;
  `validate_core.py` gains `check_quality_testing()` enforcing all
  37 distinction lines. Every Context line matches
  `peak_context.py measure` exactly (17/17) — none came in over the
  2,000-token budget (largest 1,797), so no pruning was needed.
  `studio-help` lists all 17 skills and grew 13,319 → 13,957 tokens
  — still the one budget exception, its recorded count updated.
- **Proof run:** a small loans feature built in a fresh temp repo
  using only the new skills (Node 24 stdlib only) — a deliberately
  flaky test that failed 4 of 20 runs on unchanged code, quarantined
  and fixed to 50/50 green; a mutation pass over the loans service
  with 18/19 mutants killed at first, the survivor killed by a new
  test, final 19/19 (100%, 0 survivors); a visual-regression check
  in chrome-headless-shell where an unchanged re-capture diffed at
  exactly 0.0000% on both viewports while a +24 px filter-bar shift
  diffed 12.1907% (1440 px) and 22.3028% (390 px); a coverage gate
  (80 lines / 75 branches / 80 functions) that failed at 74.21%
  lines on unit tests alone and passed the full suite at 99.61% /
  97.84% / 100%; and a contract check 24/24 green against a written
  contract. Whole suite 98/98 green. Two real bugs found and fixed
  along the way (a shared mutable store that made contract tests
  order-dependent, and a p95 budget judged under parallel load).
  Proof saved at
  `workspace/devpeak-live-tests-proof/phase2-slice6-quality-testing/`.
  Evals: 302/302 skills + 110/110 commands, all globals PASS;
  studio tests 1242/1242.

## Phase 2 remainder — slice 7: Quality review family (11 skills, no new agents)

The seventh slice finishes the Quality review family: 7/18 → 18/18.
Current: 110 agents, 313 skills, 35 rules, 110 commands, 180
templates. Coverage: 318 of 320 (99.4%), 2 skills still missing
(1 named in the plan — `nextjs-upgrade`, with an extra holding the
seat — and 1 unnamed Ship slot).

- **The 11 skills:** the 1 the plan names that was still missing —
  tech-debt (the register of known shortcuts — what was cut, what it
  costs every week, and what to pay down first) — plus the 10 slots
  the plan leaves unnamed ("+ 10 more"), named in this slice and
  recorded as slice-named, never as plan-named: api-review, ui-review,
  dependency-review, migration-review, config-review, logging-review,
  error-handling-review, dead-code-review, design-review,
  review-response. No new agents (the plan names no agent group for
  this family — the Quality group of 9 already exists in full and
  serves it). The plan's Quality commands all existed; none chains a
  slice-7 skill — /review stays per-change (code-review) and tech-debt
  is a register, not a per-change step. No new commands invented. Each
  skill states its distinction from its near neighbour in its own
  file; `validate_core.py` gains `check_quality_review()` enforcing
  all 33 distinction lines. Every Context line matches
  `peak_context.py measure` exactly (11/11) — none came in over the
  2,000-token budget (largest 1,726), so no pruning was needed.
  `studio-help` lists all 11 skills and grew 13,957 → 14,363 tokens
  — still the one budget exception, its recorded count updated.
- **Proof run:** a full review loop on a real loans feature in a fresh
  temp repo using only the new skills (Node 24 stdlib only) — a code
  review that found 31 findings (13 blocking, 12 major, 6 minor) with
  file and line references, including a float trap reproduced for real
  (10010 at 9% over 12 months computed as 75.07499999999999, naive
  rounding gave 75.07 not 75.08); a tech-debt register of 10 items
  (17 hours a week interest, 47 hours principal, 5 sprints to clear);
  an author response answering all 31 (29 fixed, 1 pushed back with a
  reason — design v2 changed the spacing token — 1 deferred with an
  owner and a date); and a re-review to APPROVED with no new findings.
  The suite went 0/12 on the flawed code to 12/12 on the fixed code;
  the migration was proven on a real PostgreSQL 16 (the flawed one
  failed with "column contains null values", the two-step fix applied
  and its down migration undid it); the page was rendered in
  chrome-headless-shell (before: "Submit" button, no empty state;
  after: "Create loan", empty state rendering "No loans yet."). Three
  real bugs found and fixed along the way (the float trap first did
  not reproduce — the computation order matters; `node --test test/`
  is not a valid invocation; PostgreSQL was gone from the VM after a
  restart and had to be reinstalled). Proof saved at
  `workspace/devpeak-live-tests-proof/phase2-slice7-quality-review/`.
  Evals: 313/313 skills + 110/110 commands, all globals PASS;
  studio tests 1264/1264.

## Phase 2 remainder — slice 8: Ship family (3 skills, no new agents) — the remainder is complete

The eighth and final slice finishes the Ship family: 22/24 → 24/24.
Current: 110 agents, 316 skills, 35 rules, 110 commands, 180
templates. Coverage: 320 of 320 (100.0%), 0 skills missing — the
Phase 2 remainder is complete.

- **The 3 skills:** the 2 slots the plan leaves unnamed ("+ 2 more"),
  named in this slice and recorded as slice-named, never as
  plan-named: canary-deploy (release to a small share first and let
  its own signals decide whether it spreads — the shares, the bake
  window, and the stop line) and feature-flag (ship behaviour behind
  a flag so it can be switched on, rolled out, and killed without a
  deploy — the flag, its audiences, and its removal date); plus the
  plan-named nextjs-upgrade (move one Next.js app to a newer
  framework version and prove nothing changed — the changelog read,
  the codemods, the breaking fixes, and the green build), which was
  missing while an extra held its seat. The seat is resolved in the
  coverage audit and recorded here: go-cli moves to the extra family
  (it stays on disk, evaluated and synced, and simply stops counting
  toward the 320) — the plan names 4 Stack deep-dives + 12 unnamed
  slots = 16 while the family held 3 named + 13 unnamed fills, so
  exactly one unnamed fill was surplus and the plan gives no way to
  identify it by name; go-cli is the call because Go is the only
  stack holding three deep-dives while the other nine hold one or
  two, it was the third Go deep-dive added, and building a CLI tool
  is a general build artefact rather than a framework deep-dive in
  the plan's own terms. One-line reversal if that call is wrong. No
  new agents (the plan names no agent group for this family — the 8
  Ship agents from Phase 9 already exist and serve it). The plan's
  Ship commands all existed; none chains a slice-8 skill — /release
  and /publish both chain release-rollout, which plans the stages,
  while canary-deploy runs one stage and feature-flag switches
  behaviour inside a version. No new commands invented. Each skill
  states its distinction from its near neighbour in its own file;
  `validate_core.py` gains `check_ship_remainder()` enforcing all 12
  distinction lines. Every Context line matches
  `peak_context.py measure` exactly (3/3) — none came in over the
  2,000-token budget (canary-deploy 1,813, feature-flag 1,654,
  nextjs-upgrade 1,822), so no pruning was needed. `studio-help`
  lists all 3 skills and grew 14,363 → 14,477 tokens — still the one
  budget exception, its recorded count updated.
- **The coverage arithmetic fix:** the totals line once read "2
  missing (1 named, 1 unnamed)" while Ship had 2 unnamed slots open
  — the old line subtracted ALL plan-named missing skills from the
  toward-320 gap, even ones whose family was already at target. A
  plan-named skill missing in a family BELOW target is one of the
  gap; one missing in a family AT target is not (an extra holds its
  seat), and the two are now counted and reported separately in both
  `coverage.py` and `eval_report.py`, so the numbers can never
  disagree again.
- **Proof run:** a full ship loop on a real loans service in a fresh
  temp repo using only the new skills (Node 24 stdlib only) — a
  versioned release through peak_ship.py (0.3.0 deployed healthy,
  0.4.0 deployed healthy, rollback to 0.3.0, health naming 0.3.0
  after each step); a canary in two stages (1%: 100,000 requests,
  canary 2/1,000 = 0.20% inside the 0.5% line, stable 0/99,000, so
  promote; 5%: 40,000 requests, canary 20/2,000 = 1.00% past the
  line, so STOP, and 200/200 requests back on 0.3.0 after the stop);
  a feature flag through its whole loop (dark deploy 20 renders 0
  errors, 12 staff on the new page 0 errors, 10%: 100 flag-on renders
  with 3 failures at 3.00% past the line and 900 flag-off renders 0
  failures, kill in 1 ms with one config write and no deploy or
  restart — same process, then the defect fixed as 0.4.1, 50%: 500
  flag-on 0 failures, 100%: 1,000 flag-on 0 failures, removal date
  2026-12-31); and a real Next.js upgrade (16.3.3 → 16.4.0: changelog
  read first with 0 breaking lines, React 19.2.0 satisfying the
  target peer range, no codemod applying, build + 3/3 tests green
  before and after, staging health answering
  `{"status":"healthy","next":"16.4.0"}`). Six real bugs found and
  fixed along the way (a 1,000-borrower space the 100,000-request
  drive outgrew, a quadratic borrower lookup, `require` in an ES
  module, a wrong state-file path, arrival-count canary routing that
  is racy under concurrency, and error responses that carried no flag
  header — plus a `node --test` hang from an npx-spawned server).
  Proof saved at
  `workspace/devpeak-live-tests-proof/phase2-slice8-ship/`.
  Evals: 316/316 skills + 110/110 commands, all globals PASS;
  studio tests 1270/1270 (test_golden 313 → 316, test_context
  320 → 323).

## Contributing

One job per agent, numbered steps per skill, a test for every addition,
and never hand-edit a generated file. Run sync and validate before every
pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Security

Never commit secrets — the hook blocks them, and the rule is absolute.
To report a vulnerability, see [SECURITY.md](SECURITY.md).

## Licence

MIT. See [LICENSE](LICENSE).
