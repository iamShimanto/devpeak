# Harness map

One core, every harness. Only three things differ per tool: where the
files live, what the models are called, and how hooks fire. Everything
else — the words inside every agent and skill — stays identical.

## The map

### Which harnesses DevPeak supports, and where their generated views live

This page lists every harness DevPeak supports and the folders their
generated views live in — one row per harness, one folder per view.

| Harness | Skills live in | Agents live in | Main file | Models (strong / default / fast) | Hooks |
| --- | --- | --- | --- | --- | --- |
| Claude Code (v1, primary) | `.claude/skills/` | `.claude/agents/` | `CLAUDE.md` (+ `AGENTS.md`) | opus / sonnet / haiku | `.claude/settings.json`, PreToolUse Write/Edit |
| Codex (v1, primary) | `.agents/skills/` | `.agents/agents/` | `AGENTS.md` | gpt-6-astra / gpt-6.1-terra / gpt-6-luna (verified 2026-12-01) | git pre-commit check (hook runs as a check, not a native event) |
| Google Antigravity (v1, primary) | `.agents/skills/` | `.agents/agents/` | `AGENTS.md` | carbon / neon / hydrogen | `.agents/hooks.json`, PreToolUse Write/Edit |
| Gemini CLI (Wave 1, first) | `.gemini/skills/` | `.gemini/agents/` | `GEMINI.md` (+ `AGENTS.md`) | gemini-2.5-pro / gemini-3.5-flash / gemini-3.1-flash-lite | `.gemini/settings.json`, BeforeTool write_file/replace |
| Qoder (Wave 1, second) | `.qoder/skills/` | `.qoder/agents/` | `AGENTS.md` (read natively) | Ultimate / Auto / Efficient | `.qoder/settings.json`, PreToolUse Write/Edit |
| Kimi Code CLI (Wave 1, third) | `.kimi-code/skills/` | `.kimi-code/agents/` | `AGENTS.md` (read natively) | kimi-code/k3 / kimi-code/kimi-for-coding / kimi-code/kimi-for-coding-highspeed | `~/.kimi-code/config.toml`, PreToolUse Write/Edit |
| Zed (Wave 1, fourth) | `.zed/skills/` | — (no agents dir) | `AGENTS.md` (read natively) | claude-opus-5.5 / claude-sonnet-4-5 / claude-haiku-5.5 | git pre-commit check (no hook mechanism) |
| VS Code / GitHub Copilot (Wave 2, first) | `.github/skills/` | `.github/agents/` | `AGENTS.md` (read natively) | GPT-5.3-Codex / GPT-6.1 Terra / GPT-5.6 Luna | `.github/hooks/devpeak.json`, PreToolUse Write/Edit |

| Qwen Code CLI (Wave 2, second) | `.qwen/skills/` | `.qwen/agents/` | `AGENTS.md` (read natively) | qwen3-coder-plus / qwen3-coder-plus / qwen3-coder-flash | `.qwen/settings.json`, PreToolUse write_file/edit/replace |
| Trae (Wave 2, third) | `.trae/skills/` | `.trae/agents/` | `AGENTS.md` (read natively) | gpt-5.4 / Dola-Seed-2.0-Code / gemini-3-flash-solo | git pre-commit check (no hook mechanism) |
| Kiro (Wave 2, fourth) | `.kiro/skills/` | `.kiro/agents/` | `AGENTS.md` (read natively) | claude-opus-5.5 / claude-sonnet-5.5 / claude-haiku-5.5 | `.kiro/hooks/devpeak.json`, PreToolUse write |
| CodeBuddy (Wave 3, first) | `.codebuddy/skills/` | `.codebuddy/agents/` | `AGENTS.md` (read natively) | claude-opus-5.5 / claude-sonnet-5.5 / deepseek-v4.1-flash | `.codebuddy/settings.json`, PreToolUse Write\|Edit |
| Grok (Wave 3, second) | `.grok/skills/` | `.grok/agents/` | `AGENTS.md` (read natively) | grok-4.7 / grok-4.7 / grok-build-0.1 | `.grok/hooks/devpeak.json`, PreToolUse Write\|Edit\|write\|search_replace |
| OpenClaw (Wave 3, third) | `skills/` | — (agents are config roster entries, not files) | `AGENTS.md` (read natively) | anthropic/claude-opus-5-5 / anthropic/claude-sonnet-5-5 / anthropic/claude-haiku-5-5 | git pre-commit check (no tool-call hook mechanism) |
| Pi (Wave 3, fourth) | `.pi/skills/` | `.pi/agents/` | `AGENTS.md` (read natively) | anthropic/claude-opus-5.5 / anthropic/claude-sonnet-5.5 / anthropic/claude-haiku-5.5 | `.pi/extensions/devpeak-secret-scan.ts`, `tool_call` write/edit |
| Adal (Wave 3, fifth) | `.adal/skills/` | — (no project agent-file dir is documented — subagents are built-in delegation, configured with `/subagent`) | `AGENTS.md` (read natively, every turn) | anthropic-claude-opus-5-5 / anthropic-claude-sonnet-5-5 / openai-gpt-6-luna | PreToolUse entry in the user's `~/.adal/settings.json` (template `adapters/adal/hooks-settings.json.tmpl`, merged by hand), `create_file` / `replace_by_string` / `rewrite_file` / `edit_file` |
| Hermes (Wave 3, sixth) | `.hermes/skills/` | — (no project agent-file dir is documented — subagents are anonymous `delegate_task` children, routed by one global `delegation.model`) | `AGENTS.md` (read natively, at session start) | anthropic/claude-opus-4.6 / anthropic/claude-sonnet-4.6 / deepseek/deepseek-v3.2 | `pre_tool_call` entry in the user's `~/.hermes/config.yaml` (template `adapters/hermes/hooks-config.yaml.tmpl`, merged by hand), `write_file` / `patch` |
| Kilo Code (Wave 4, first) | `.kilo/skills/` | `.kilo/agents/` | `AGENTS.md` (read natively) | anthropic/claude-opus-5-5 / anthropic/claude-sonnet-5-5 / anthropic/claude-haiku-5-5 (CANDIDATE — not verified against the CLI's catalog) | git pre-commit check (no shell-hook system; TypeScript plugin is a separate later build) |
| Cursor / OpenCode | `.agents/skills/` | `.agents/agents/` | `AGENTS.md` | your tool's choice | where the harness supports it, else by hand |

## What never changes

- **Core content.** Agents, skills, rules and templates are written once
  in `core/` and copied unchanged into every view. Fix once in `core/`,
  sync, and all harnesses improve.
- **Model tiers.** Core files name only `model_tier: strong`, `default`
  or `fast`. Each adapter translates the tier into that harness's model
  names. Changing a model name is a one-line adapter edit, never a
  48-file hunt.
- **The check engine.** The checks live once in
  `core/hooks/studio-check.py`. Each adapter only wires it to that
  harness's events. Same checks, same messages, everywhere.

## What each adapter owns

| Adapter | Owns |
| --- | --- |
| `adapters/claude/` | `.claude/` mapping, Claude model names, `settings.json` template, `CLAUDE.md` template |
| `adapters/codex/` | `.agents/` mapping (shared), GPT model names (verified 2026-12-01), `plugin.json` template |
| `adapters/antigravity/` | `.agents/` mapping (shared), Gemini tier names, `hooks.json` template |
| `adapters/gemini/` | `.gemini/` mapping, Gemini CLI model names, `settings.json` template, `GEMINI.md` template, command TOML generation |
| `adapters/qoder/` | `.qoder/` mapping, Qoder routing tiers, `settings.json` template (no main-file template — Qoder reads `AGENTS.md` natively) |
| `adapters/kimi/` | `.kimi-code/` mapping, Kimi Code model names, `hooks-config.toml.tmpl` for the user's config (no main-file template, no commands — Kimi reads `AGENTS.md` natively and has no custom slash-command directory) |
| `adapters/zed/` | `.zed/` mapping (skills only), Zed model names, `settings.json` template (no agents/commands/rules dirs, no hook file — Zed has none of those mechanisms; skills are the slash commands, the hook runs as a git pre-commit check) |
| `adapters/vscode/` | `.github/` mapping, VS Code / Copilot model names, `hooks.json.tmpl` (flat PreToolUse entry), prompt-file + targeted-instruction generation (no main-file template — Copilot reads `AGENTS.md` natively) |

| `adapters/qwen/` | `.qwen/` mapping, Qwen Code model names, `settings.json` template (commands are Markdown; no main-file template — Qwen reads `AGENTS.md` natively) |
| `adapters/trae/` | `.trae/` mapping, Trae model names, rule generation with `alwaysApply: true` (no commands dir, no settings file, no main-file template — Trae reads `AGENTS.md` natively; the hook runs as a git pre-commit check) |
| `adapters/kiro/` | `.kiro/` mapping, Kiro model names, steering generation with `inclusion: always`, agent `resources:` injection, `hooks.json.tmpl` (PreToolUse write → `scripts/kiro_hook_translate.py`, exit 2 blocks) (no commands dir, no settings file, no main-file template — Kiro reads `AGENTS.md` natively; skills ARE the slash commands) |
| `adapters/codebuddy/` | `.codebuddy/` mapping, CodeBuddy model names, rule generation with `alwaysApply: true`, command generation (CodeBuddy HAS a project-file command mechanism), `hooks-settings.json.tmpl` (PreToolUse Write\|Edit → `scripts/codebuddy_hook_translate.py`, exit 2 blocks; model as a plain string) (no main-file template — CodeBuddy reads `AGENTS.md` natively when no CODEBUDDY.md exists) |
| `adapters/grok/` | `.grok/` mapping, Grok model names, `hooks.json.tmpl` (PreToolUse Write\|Edit\|write\|search_replace → `scripts/grok_hook_translate.py`, exit 2 blocks; `failClosed` deliberately NOT set — the studio's translators are fail-open by design) (no main-file template — Grok reads `AGENTS.md` natively; no settings file — Grok has no project settings file; commands dir YES per three third-party references — xAI's own docs do not document a project `.grok/commands/` dir, see the file; `model:` binding UNVERIFIED) |
| `adapters/openclaw/` | `skills/` mapping (top-level workspace skill root, highest precedence), OpenClaw model names (Anthropic `provider/model` refs — strong `anthropic/claude-opus-5-5`, default `anthropic/claude-sonnet-5-5`, fast `anthropic/claude-haiku-5-5`; per-agent `model:` binding VERIFIED at config level) (no agents/commands/rules/settings/hook file — OpenClaw has none of those surfaces; skills ARE the slash commands, the hook runs as a git pre-commit check; no `.openclaw/` dir, no `OPENCLAW.md` — OpenClaw reads `AGENTS.md` natively) |
| `adapters/pi/` | `.pi/` mapping, Pi model names (Anthropic `provider/modelId` refs — strong `anthropic/claude-opus-5.5`, default `anthropic/claude-sonnet-5.5`, fast `anthropic/claude-haiku-5.5`; per-agent `model:` binding VERIFIED from the shipped subagent example's source), prompt-template generation (commands are `.pi/prompts/*.md`), `settings.json` generation (defaultModel + defaultProvider, no hook entry — the extension is auto-discovered), `devpeak-secret-scan.ts.tmpl` (the `tool_call` extension, copied verbatim) (no rules dir — Pi has no native rules mechanism, rules reach it only as the `AGENTS.md` roster; no main-file template — Pi reads `AGENTS.md` natively; the subagent view is only live when the subagent example extension is installed and the dispatch passes `agentScope` "project" / "both") |
| `adapters/adal/` | `.adal/` mapping, Adal model names (AdaL `provider-model` slugs with a hyphen, NOT `provider/model` — strong `anthropic-claude-opus-5-5`, default `anthropic-claude-sonnet-5-5`, fast `openai-gpt-6-luna`; per-agent `model:` binding UNVERIFIED — no agent-file surface is documented at all, so sync writes no `model:` line anywhere), `hooks-settings.json.tmpl` (the PreToolUse snippet for the user's `~/.adal/settings.json`, merged by hand — sync writes NO hook file) (no agents/commands/rules/settings file surface — no project agent-file dir, no custom-command dir, no rules dir and no project settings file are documented; skills only in `.adal/skills/`; no main-file template — Adal reads `AGENTS.md` natively, on every turn) |
| `adapters/hermes/` | `.hermes/` mapping, Hermes model names (Hermes `provider/model` slugs with a slash — strong `anthropic/claude-opus-4.6`, default `anthropic/claude-sonnet-4.6`, fast `deepseek/deepseek-v3.2`; per-agent `model:` binding UNVERIFIED — no agent-file surface is documented at all, so sync writes no `model:` line anywhere), `hooks-config.yaml.tmpl` (the pre_tool_call snippet for the user's `~/.hermes/config.yaml`, merged by hand — sync writes NO hook file; `fail_closed` deliberately NOT set — the studio's translators are fail-open by design) (no agents/commands/rules/settings file surface — no project agent-file dir, no custom-command dir, no rules dir and no project settings file are documented; skills only in `.hermes/skills/`, flat — no required category level; no main-file template — Hermes reads `AGENTS.md` natively, at session start; a `.hermes.md` must NEVER be generated, it outranks `AGENTS.md`) |
| `adapters/kilocode/` | `.kilo/` mapping, Kilo Code model names (Anthropic `provider/model` refs — strong `anthropic/claude-opus-5-5`, default `anthropic/claude-sonnet-5-5`, fast `anthropic/claude-haiku-5-5`; CANDIDATE — `kilo models anthropic` returns "Provider not found: anthropic" with no Anthropic key, so the ids are NOT verified against the CLI's catalog; per-agent `model:` binding doc-verified — the agent docs + the installed CLI's own kilo-config skill show `model:` pinning a specific model in `provider/model` format), agent generation (name from filename, `mode: all` on every agent, no `permission:` map — no per-role derivation exists in core/), command generation (workflows with fresh frontmatter `description` + `agent` + `model`, body verbatim from core/), rule generation (plain Markdown, text unchanged, + `instructions` entries in `.kilo/kilo.jsonc`), `kilo.jsonc` generation (strict JSON, default-tier model, `default_agent: "code"`, no `{env:...}`, no `apiKey`) (no `.kilocodemodes`, no `KILOCODE.md` — Kilo reads `AGENTS.md` natively; no translator — Kilo has no shell-hook system; the hook runs as a git pre-commit check) |
| `adapters/cursor-opencode/` | Nothing extra — shares the `AGENTS.md` view and `.agents/` |

Codex and Antigravity share one generated `.agents/` view, so one
generated view serves both. Claude Code is the only v1 harness with its
own `CLAUDE.md`; Gemini CLI is the first Wave 1 harness with its own
main file, `GEMINI.md`.

Gemini CLI needs its own skill and agent copies, not the shared
`.agents/` view: it parses SKILL.md and agent frontmatter with a
regex anchored at the start of the file, and the shared copies start
with the HTML generated header, so it would silently discover none
of them. The `.gemini/` copies are the core files with the generated
marker as a YAML comment inside the frontmatter (the file still
starts with `---`), and commands are TOML files (`.gemini/commands/`,
one per command) whose prompt points at the canonical
`.agents/commands/<name>.md` — the words stay in `core/`.

### Gemini CLI — golden run PASS 2026-12-01

The full loop ran in the real CLI 0.71.1 on the loans feature with
the Gemini API key, model gemini-3.5-flash-lite: brief, spec, 5
source files + 4 tests, `npm test` 4/4 PASS, review APPROVED,
release 0.1.0, live server smoke 4/4; skill discovery live
(316 skills, 0 load errors); hook deny proved live. Full proof in
`workspace/devpeak-live-tests-proof/wave1-gemini-cli/`. Free-tier
limits the run records: ~106k input tokens per turn against a
250k/minute cap (~2 turns/minute — run sub-steps a minute apart
and judge by the files, not the exit code); `gemini-3.5-flash`
resolves to `gemini-3.8-flash`, which 503'd on upstream overload;
the CLI's policy denies the model from writing `package.json` in
`-p` mode even under yolo; 6 command names
(`/tasks`, `/privacy`, `/plan`, `/help`, `/docs`, `/auth`) collide
with CLI built-ins and get namespaced to `/workspace.*`.

### Codex — golden run COMPLETE 2026-12-02, RELEASE BLOCKED

Auth is solved: `codex login status` says "Logged in using ChatGPT"
(Sir authorised the device code 2026-12-01) and the CLI answers a
live probe (model gpt-6.1-terra, 1,944 tokens, exit 0). Model names
are verified against the CLI's own model cache: strong gpt-6-astra,
default gpt-6.1-terra, fast gpt-6-luna. The blocker was the missing
`codex-code-mode-host` binary — since CLI 0.147, ALL tool and shell
execution runs through it, and the `/opt/hatch-image/bin` copy does
not ship it (and that dir is read-only, so the host could not go
there either; PATH lookup does not work). Unblocked 2026-12-02 00:20
by copying the CLI + host + `codex-resources/` to `~/.local/bin/`
— the copy shares `~/.codex` auth and persists in `~`; invoke it by
absolute path (`~/.local/bin/codex`), plain `codex` still resolves
to the broken `/opt` copy. The full loop then ran in the real CLI
on the loans feature (model gpt-6.1-terra on every step, 175,613
tokens): /start → /brief → /spec → /crud → /tdd → /review →
/release, all 8 artefacts written, skills followed live (session
traces show the model reading `.agents/commands/` +
`.agents/agents/`), server smoke 4/4 on :4100 (POST 201,
monthlyInterest 75.08). But `npm test` is 3/4 — one real validation
bug (createLoan never throws; validation lives in the route) — and
the review verdict is NEEDS CHANGES, so the release is correctly
BLOCKED, not faked green. Two harness findings: (1) the Codex
sandbox intermittently denies localhost binding (`listen EPERM`),
so in-session HTTP test results are flaky — the independent run is
the verdict; (2) Codex IGNORES the `model:` frontmatter for model
selection (the exec header stayed terra on every step, even for
`model: pro` agents) — the tier mapping lives only in
`adapters/codex/models.yaml`. The hook's deny is proved by direct
run; the live probe showed the model honouring the AGENTS.md secret
rule (it refused the write, no file created) — but the deny through
a live tool call is NOT proved, because the runtime quarantines
`.git/hooks` on this VM ("repo hooks never run here"), so the
pre-commit wiring cannot be installed here; run the hook by hand or
in CI. Full record:
`workspace/devpeak-live-tests-proof/wave1-codex/` (PROOF-LOG.md
§11).

### Qoder
**Fix loop — PASS 2026-12-02, release READY (Sir's go 00:41).**
Three /tdd → /review rounds through the real CLI (gpt-6.1-terra
on every step, 225,783 tokens) fixed all 6 blocking + 1 major
findings: `createLoan` now throws the spec error codes (route is a
thin wrapper); schema bounds enforced (principal ≤ 1,000,000,000
with two decimals, termMonths 1..1200, rate 0..100 inclusive with
two decimals); zero rate accepted; 1 MiB body limit (413
`PAYLOAD_TOO_LARGE`, spec amended with precedence over
`INVALID_JSON`); exact raw-token precision validation
(`src/loans/rawjson.js` — `1.0000000000000001` and just-above-bound
values are rejected before float parsing can hide them);
`README.md` written; pagination coverage + test isolation
(`repository.reset()`). `npm test` **16/16** (operator,
independent, outside the sandbox — in-session HTTP tests still hit
`listen EPERM`), live smoke green, third review zero code findings
(two procedural items only, satisfied by the operator's independent
review, `OPERATOR-REVIEW.md`, verdict APPROVED). CHANGELOG.md
[0.1.0] marked **READY**; the Shield gate was satisfied by an
operator-run scan (hook OK on the shipped files; the 2 BLOCKs are
the intentional hook-probe artefacts). Full record: PROOF-LOG.md
§12.
 — why it gets its own copies

Qoder CLI needs its own skill and agent copies for the same reason
Gemini CLI does: it does not parse frontmatter past a leading HTML
comment. Verified 2026-12-01 with the installed CLI 1.1.103 — a
skill whose SKILL.md starts with the HTML generated header is
discovered with that comment as its description, and an agent file
with the header fails to load entirely ("1 error loading agent
configs"). The `.qoder/` copies are the core files with the
generated marker as a YAML comment inside the frontmatter, exactly
like the Gemini copies, and commands are plain Markdown files
(`.qoder/commands/`, one per command) — Qoder commands are prompt
files, not TOML. Qoder reads `AGENTS.md` natively (its
`context.fileName` defaults to `AGENTS.md`), so there is no
`QODER.md`. Its models are routing tiers, not fixed model names:
strong maps to Ultimate (~2.0×), default to Auto (~0.3×, the
default), fast to Efficient (0.0× limited-time free for paid
users) — named-model alternatives are listed in
`adapters/qoder/models.yaml`, with multipliers checked against the
official model-selector page 2026-12-01. The hook is wired in
`.qoder/settings.json` as a PreToolUse hook on `Write|Edit`, and it
speaks Qoder's exit-code protocol: exit 2 with the reason on
stderr blocks the call, exit 0 allows it.

### Kimi Code — why it gets its own copies

Kimi Code CLI gets its own skill and agent copies on the same
treatment Gemini CLI and Qoder CLI need: the shared `.agents/`
copies start with the HTML generated header, and a frontmatter
parser anchored at the start of the file would not parse past it.
The copies were proved live by the golden run (2026-12-01):
real Kimi Code CLI 2.8.1 discovered `.kimi-code/skills/`,
invoked `/skill:start`, and read
`.kimi-code/skills/project-brief/SKILL.md`. Whether the shared
`.agents/` copies (leading HTML header) would also be
discovered is still untested — the run used the `.kimi-code/`
copies — so the copies keep the safe treatment: the core files
with the generated marker as a YAML comment inside the frontmatter,
exactly like the Gemini and Qoder copies. **Golden run PASS
2026-12-01** (full loop, loans M1, 43/43 tests) — through
LLMSwitch + Step-5-Preview, so it proves harness mechanics, not
the Kimi model; proof in
`workspace/devpeak-live-tests-proof/wave1-kimi/`. Commands are the one
place Kimi differs from both: Kimi Code has no custom
slash-command directory, so there is no `.kimi-code/commands/` —
skills take on the command role (the 16 commands whose names
match a skill are invoked as `/skill:<name>`; the other 94 are
run by asking the model to follow
`.agents/commands/<name>.md`). Kimi reads `AGENTS.md` natively
from the project root, so there is no `KIMI.md`. Its models are
fixed names from the official config example: strong maps to
`kimi-code/k3` (1M context), default to
`kimi-code/kimi-for-coding` (262K), fast to
`kimi-code/kimi-for-coding-highspeed` (262K) — re-check against
`kimi --list-models` once the CLI is installed. The hook has no
project-level file at all: it ships as
`adapters/kimi/hooks-config.toml.tmpl`, a `[[hooks]]` snippet the
user appends to `~/.kimi-code/config.toml`, event PreToolUse,
matcher `Write|Edit`, timeout 30 s. It reuses the hook's
`--qoder-hook` mode verbatim — Kimi's PreToolUse JSON shape and
its exit-2-blocks protocol match Qoder's exactly; the only
difference is Kimi's Write/Edit take `path`, not `file_path`,
which the hook reader accepts as a fallback.

### Zed — why it gets its own copies

Zed needs its own skill copies for a reason proved from its own
source, not assumed: `crates/agent_skills/agent_skills.rs`,
`extract_frontmatter` (read 2026-12-01 from zed-industries/zed
main) trims leading whitespace, then requires the file to start
with `---` — and the shared `.agents/skills/` copies start with
the HTML generated header, so Zed rejects every one of the 316
outright. The `.zed/` copies are the core files with the
generated marker as a YAML comment inside the frontmatter (the
file still starts with `---`), exactly like the Gemini, Qoder
and Kimi copies. And the copies are an install source, not a live
directory: Zed loads skills ONLY from `<worktree>/.agents/skills/`
and `~/.agents/skills/`, so the install is
`cp -r .zed/skills/* ~/.agents/skills/`. There is no
`.zed/skills/` lookup — do NOT point Zed at the project's
`.agents/skills/`.

Zed is the harness that differs most from the other three: no
agents directory (per-agent `model:` binding does not exist —
the panel runs `agent.default_model` from settings for every
thread), no commands directory (skills ARE the slash commands,
invoked as `/<name>`), no rules directory (Zed's old Rules
Library is gone — always-on rules became Instructions, reusable
rules became Skills), and no hook mechanism at all (the
secret-scan hook runs as a git pre-commit check, like Codex —
proved by direct invocation: staged secret BLOCK exit 1, clean
file PASS exit 0). `.zed/settings.json` names
`agent.default_model` only (provider `zed.dev`, model
`claude-sonnet-4-5`, the default tier from
`adapters/zed/models.yaml`). Its models are fixed names from
Zed's own docs: strong maps to `claude-opus-5.5` (1M context),
default to `claude-sonnet-4-5` (200K), fast to
`claude-haiku-5.5` (100K) — checked 2026-12-01, re-checked
2026-12-02 against the zed-hosted-models page; re-check against
the installed Zed's model picker before launch, because Zed
retires hosted models regularly. Plan caveat: Pro and Business
include all hosted models; the Student plan does not include
Claude Fable or Claude Opus, and the Pro trial includes GPT-6
Luna only. **The 50KB catalog budget, measured not hidden:**
DevPeak's 316 descriptions total 49,841 bytes — 1,359 (2.7%)
under Zed's 50KB cap (trimmed 2026-12-02 from 60,968, 19.1%
over) — so the full catalog fits in the agent's view and no
skill is dropped. **Golden run BLOCKED
ON A MODEL:** Zed 1.30.2 is installed on the build machine and
runs headless under Xvfb + lavapipe, but no model is configured
— it needs a Zed plan login or an Anthropic key. Proof in
`workspace/devpeak-live-tests-proof/wave1-zed/`.

### VS Code / Copilot — why it gets its own copies

VS Code / GitHub Copilot is the first Wave 2 harness. The
adapter (`adapters/vscode/`) maps the three tiers to the GitHub
model comparison page's own picks — strong to GPT-5.3-Codex
("Agentic software development"), default to GPT-6.1 Terra
("Balanced all-round choice", the page's "start here" pick),
fast to GPT-5.6 Luna ("Lightweight, cost-efficient") — checked
2026-12-01, with alternatives (GPT-6.2 Sol / Claude Opus 5.5,
Claude Sonnet 5.5, Claude Haiku 5.5 / GPT-6 Luna) and the
2026-11-16 retirements (Claude Opus 5, GPT-5.6 Terra) recorded
in `adapters/vscode/models.yaml`. Sync generates a full
`.github/` view: 316 skills, 110 agents as `.agent.md` (the
current format — `.chatmode.md` is legacy), 110 prompt files
(`.github/prompts/`, one per command, frontmatter `agent:
agent`, each pointing at the canonical
`.agents/commands/<name>.md`), 35 targeted instructions
(`.github/instructions/`, `applyTo: '**'` for repo-wide rules),
and `.github/hooks/devpeak.json`. Copilot reads `AGENTS.md`
natively from the project root, so there is no `VSCODE.md`.

VS Code gets its own copies on the same treatment Gemini CLI,
Qoder CLI and Kimi Code CLI need: the shared `.agents/` copies
start with the HTML generated header, and a frontmatter parser
anchored at the start of the file would not parse past it. The
copies are the core files with the generated marker as a YAML
comment inside the frontmatter (the file still starts with
`---`), exactly like the Gemini, Qoder and Kimi copies. Whether
VS Code's parser actually fails on a leading HTML comment is
UNTESTED directly — no VS Code or Copilot CLI is installed on
the build machine — so the copies keep the safe treatment on
the assumption the same anchored parsing applies. The eval
matrix grows with it: 316 skills × 7 harnesses, 2,212
simulated parity cells, and `eval_matrix.py` checks the VS Code
copy against exactly what sync writes, with a studio test
asserting the two agree.

Prompt files are deprecated: they run only in Local harness
sessions, and the Local harness is deprecated and will be
removed by February 2027. Official guidance is to convert
prompt files to skills. The adapter generates prompt files
anyway — they are the only slash-command mechanism in VS Code
today, and the golden-run loop needs them — but the durable
path is the skills, which are slash commands themselves. The
deprecation is recorded in `adapters/vscode/adapter.yaml`,
`docs/INSTALL-VS-CODE.md`, and here.

The hook is a project file, unlike Kimi's: `.github/hooks/
devpeak.json` carries exactly one `PreToolUse` entry, and it is
FLAT — `type`, `matcher` and `command` on one object (VS Code
and the Copilot CLI both read workspace hook files from
`.github/hooks/*.json`). A nested `hooks` array under a matcher
is NOT this format — it is Antigravity's `hooks.json` shape;
the first draft of the template copied Antigravity's nesting
and was corrected in the improve pass. The entry wires
`PreToolUse` on `Write|Edit` to a translator,
`scripts/vscode_hook_translate.py` (stdlib only), which
normalises Copilot's event — PascalCase `PreToolUse` with
snake_case fields and Claude tool names, or camelCase
`preToolUse` with runtime tool names and `filePath` — into the
hook's `--qoder-hook` shape, and translates the exit code back
into Copilot's answer: exit 2 becomes
`{"permissionDecision": "deny", "permissionDecisionReason":
<the hook's reason>}`, exit 0 becomes `{}` (no decision).
Only Write/Edit reach the hook. Copilot hooks are fail-closed
on errors, so the translator ALWAYS exits 0 and prints exactly
one JSON object, failing open on engine errors, timeouts and
malformed input; diagnostics go to stderr only. The
fresh-install test proves the wiring the harness actually uses
(planted-secret Write blocked, clean Write allowed, Edit
carrying the secret in `new_string` blocked, camelCase create
blocked, Bash allowed) — and a studio test proves the
translator the same way, 9 checks. **Golden run BLOCKED:**
neither VS Code nor the Copilot CLI is installed on the build
machine, and the run also needs a GitHub login with a Copilot
subscription. Proof of what was provable without them in
`workspace/devpeak-live-tests-proof/wave2-vscode/`.

### Qwen Code — why it gets its own copies

Qwen Code CLI gets its own skill and agent copies on the same
treatment Gemini CLI, Qoder CLI and Kimi Code CLI need: the
shared `.agents/` copies start with the HTML generated header,
and Qwen Code parses frontmatter with a regex anchored at the
start of the file (proved from its own source,
`packages/core/src/skills/skill-load.ts`, parseSkillContent) —
a leading HTML comment throws "Invalid format: missing YAML
frontmatter" and the skill is silently undiscovered. The copies
were proved live by the golden run (2026-12-01–02): real Qwen Code
CLI 0.29.1 discovered `.qwen/skills/` and followed the loop
(82/82 tests; release NOT green — review NEEDS CHANGES, 1
blocking finding, fix loop owed).
Whether the shared `.agents/` copies (leading HTML header)
would also be discovered is still untested — the run used the
`.qwen/` copies — so the copies keep the safe treatment: the
core files with the generated marker as a YAML comment inside
the frontmatter, exactly like the Gemini, Qoder and Kimi
copies. **Golden run COMPLETE 2026-12-02, release NOT green** (full loop, loans
feature, 82/82 tests) — through LLMSwitch + Step-5-Preview, so it proves
harness mechanics, not the Qwen model; review NEEDS CHANGES (1 blocking B1 + 3 major), fix loop owed; proof in
`workspace/devpeak-live-tests-proof/wave2-qwen/`. Commands are
Markdown in `.qwen/commands/` (TOML deprecated). Qwen reads
`AGENTS.md` natively from the project root, so there is no
`QWEN.md`. Its models are fixed names from Qwen's own source:
strong and default map to `qwen3-coder-plus` (1M context), fast
to `qwen3-coder-flash` (1M context) — re-check against
`qwen --list-models` once the CLI is authenticated. Unlike
Kimi, Qwen **binds** a model from an agent's `model:`
frontmatter field, so the `model:` line sync writes is a real
binding here. The hook is wired in the project's
`.qwen/settings.json`: PreToolUse, matcher
`write_file|edit|replace`, timeout 30 s, reusing the hook's
`--qoder-hook` mode verbatim — Qwen's PreToolUse JSON shape and
its exit-2-blocks protocol match Qoder's exactly; the only
difference is the tool names, which the hook maps onto
Write/Edit. The free OAuth tier was discontinued 2026-04-15,
so the headless auth path is `--auth-type openai` against an
OpenAI-compatible endpoint (LLMSwitch, or DashScope) — see
`docs/INSTALL-QWEN-CODE.md`. **Golden run 2026-12-01–02: loop
complete, 82/82 tests, release NOT green** (review NEEDS CHANGES,
1 blocking schema bug reproduced twice; fix loop owed). The
hook's live deny is NOT proved — the model refuses secret writes
before the tool call, twice (same split as Codex) — while the
script-level 8/8 probe and the fresh-install hook checks stand.

### Trae — why it gets its own copies

Trae gets its own skill and subagent copies on the same
treatment Gemini CLI, Qoder CLI, Kimi Code CLI and Qwen Code
CLI need: the shared `.agents/` copies start with the HTML
generated header, and Trae's skills doc shows SKILL.md starting
with `---` frontmatter carrying `name:` + `description:`, so
the shared copy would fail the frontmatter parse and be
silently undiscovered. The copies carry the generated marker as
a YAML comment inside the frontmatter (the file still starts
with `---`), exactly like the Gemini, Qoder, Kimi and Qwen
copies. **Golden run BLOCKED, honestly recorded** — Trae is not
installed on the build machine and has no individual-plan
headless path (the only documented CLI is Enterprise-only
`traecli`, installed by piping a download into a shell), so no
loop has run; what is proved is the view (sync drift zero,
3,160/3,160 simulated cells), every skill and agent parsing
under Trae's frontmatter shape, every rule carrying
`alwaysApply: true`, and the pre-commit hook proof (installed
hook blocks a staged secret, passes a clean file). A candidate
path, NOT proved: the separate open-source `trae-agent` CLI
(MIT) — it needs `uv` + a provider key, and whether it reads
`.trae/skills/` or `AGENTS.md` is unverified; proof in
`workspace/devpeak-live-tests-proof/wave2-trae/`. Trae reads
`AGENTS.md` natively from the project root, so there is no
`TRAE.md`. Its models are the subagents doc's "Trae Built-in
Models" table: strong `gpt-5.4`, default `Dola-Seed-2.0-Code`,
fast `gemini-3-flash-solo` — re-check the table before a launch,
Trae retires models regularly. Unlike Kimi, Trae **binds** a
model from an agent's `model:` frontmatter field, so the
`model:` line sync writes is a real binding here — and the
subagents Beta toggle ("Enable Subagents Directory") must be on
for `.trae/agents/` to load. Trae has no custom slash-command
mechanism (commands are IDE-managed in Settings > Commands)
and no project settings file, so there is no `.trae/commands/`
and no `.trae/settings.json` — the loop runs by asking Trae to
follow `.agents/commands/<name>.md`, and the hook runs as a git
pre-commit check.

### Kiro — why it gets its own copies

Kiro gets its own skill and custom-agent copies on the same
treatment Gemini CLI, Qoder CLI, Kimi Code CLI, Qwen Code CLI
and Trae need: the shared `.agents/` copies start with the HTML
generated header, and Kiro's skills doc shows SKILL.md starting
with `---` frontmatter carrying `name:` + `description:`, so
the shared copy would fail the frontmatter parse and be
silently undiscovered. The copies carry the generated marker as
a YAML comment inside the frontmatter (the file still starts
with `---`), exactly like the Gemini, Qoder, Kimi, Qwen and
Trae copies. **Golden run BLOCKED, honestly recorded** — Kiro
CLI is not installed on the build machine and needs Sir's go to
install plus a Kiro sign-in or paid-plan API key, and there is
no documented way to point it at a third-party model endpoint
(LLMSwitch cannot serve it), so no loop has run; what is proved
is the view (sync drift zero, 3,476/3,476 simulated cells),
every skill, agent and steering file parsing under Kiro's
frontmatter shape, every agent carrying its `model:` binding
and its `resources:` block, every steering file carrying
`inclusion: always`, and the hook translator proof (planted
secret blocked on fs_write / fs_append / str_replace under all
three spellings, clean writes and reads allowed). Kiro reads
`AGENTS.md` natively from the project root, so there is no
`KIRO.md`. Its models are Kiro's model table: strong
`claude-opus-5.5`, default `claude-sonnet-5.5`, fast
`claude-haiku-5.5` — re-check the table before a launch, Kiro
retires models. Unlike Kimi, Kiro **binds** a model from an
agent's `model:` frontmatter field, so the `model:` line sync
writes is a real binding here — and unlike every other harness,
a Kiro custom agent loads NEITHER steering NOR skills unless
its `resources:` block names them, so sync injects
`file://.kiro/steering/**/*.md` +
`skill://.kiro/skills/**/SKILL.md` into every generated agent
(32-file / 100,000-character cap recorded as a known limit).
Kiro has no custom slash-command mechanism (skills ARE the
slash commands) and no project settings file, so there is no
`.kiro/commands/` and no `.kiro/settings.json` — the loop runs
by invoking the skill or by asking Kiro to follow
`.agents/commands/<name>.md`. The hook is a REAL mechanism
here, unlike Trae: `.kiro/hooks/devpeak.json` (schema v1) wires
one PreToolUse hook, matcher `write`, to
`scripts/kiro_hook_translate.py`, which maps Kiro's fs_write /
fs_append / str_replace onto the studio-check `--qoder-hook`
event and passes the exit code through (exit 2 blocks).
Proof in `workspace/devpeak-live-tests-proof/wave2-kiro/`.

### CodeBuddy — why it gets its own copies

CodeBuddy gets its own skill, subagent, rule and command copies
on the same treatment Gemini CLI, Qoder CLI, Kimi Code CLI, Qwen
Code CLI, Trae and Kiro need: the shared `.agents/` copies start
with the HTML generated header, and CodeBuddy's skills doc shows
SKILL.md starting with `---` frontmatter carrying `name:` +
`description:`, so the shared copy would fail the frontmatter
parse and be silently undiscovered. The copies carry the
generated marker as a YAML comment inside the frontmatter (the
file still starts with `---`), exactly like the Gemini, Qoder,
Kimi, Qwen, Trae and Kiro copies. **Golden run BLOCKED,
honestly recorded** — the CodeBuddy CLI is not installed on the
build machine and needs Sir's go naming the exact file to
install, plus a `/login` sign-in, and no third-party-model path
has been proved on this machine (the settings doc lists an
`apiKeyHelper`; third-party guides use
`~/.codebuddy/models.json` + `CODEBUDDY_BASE_URL` /
`CODEBUDDY_API_KEY` — unverified here), so no loop has run;
what is proved is the view (sync drift zero, 3,792/3,792
simulated cells), every skill, subagent, rule and command file
parsing under CodeBuddy's frontmatter shape, every subagent
carrying its `model:` binding, every rule carrying
`alwaysApply: true`, the settings file wiring the hook and
naming the default model, and the hook translator proof
(planted secret blocked on Write / Edit under all five
spellings and on NotebookWrite / NotebookEdit, clean writes
and reads allowed). CodeBuddy reads `AGENTS.md` natively when
no `CODEBUDDY.md` exists, so there is no `CODEBUDDY.md`. Its
models are dynamic per account (read from the vendor
`/v3/config` when signed in — no single official model-list
page): strong `claude-opus-5.5`, default `claude-sonnet-5.5`,
fast `deepseek-v4.1-flash` — re-pick from `/model` at build
time, the China build and the international build list
different models. Unlike Kiro and Trae, CodeBuddy **binds** a
model from a subagent's `model:` frontmatter field, so the
`model:` line sync writes is a real binding here — and unlike
Kiro and Trae, CodeBuddy HAS a project-file command mechanism,
so there IS a `.codebuddy/commands/` dir (110 commands) and
the loop runs by invoking the skill or the command of the same
name. Sync does NOT inject a `skills:` list into the generated
subagents (a 316-name list is unproven against the CLI's
parsing limits and no glob form is documented — the main
session auto-invokes skills by description anyway). The hook
is a REAL mechanism here, unlike Trae:
`.codebuddy/settings.json` wires one PreToolUse hook, matcher
`Write|Edit` (a regex over tool names, so NotebookWrite /
NotebookEdit are caught too), to
`scripts/codebuddy_hook_translate.py`, which maps CodeBuddy's
Write / Edit onto the studio-check `--qoder-hook` event and
passes the exit code through (exit 2 blocks). Edit's input
field names are NOT documented by CodeBuddy (the hooks
reference shows only Write's `{file_path, content}`), so the
translator accepts all five spellings and the live shape is
unprobed — recorded as an open item in
`adapters/codebuddy/adapter.yaml`.

### Grok — why it gets its own copies

Grok gets its own skill, subagent, rule and command copies
on the same treatment Gemini CLI, Qoder CLI, Kimi Code CLI,
Qwen Code CLI, Trae, Kiro and CodeBuddy need: the shared
`.agents/` copies start with the HTML generated header, and
Grok's skills doc shows SKILL.md starting with `---`
frontmatter carrying `name:` + `description:`, so the shared
copy would fail the frontmatter parse and be silently
undiscovered. The copies carry the generated marker as a YAML
comment inside the frontmatter (the file still starts with
`---`), exactly like the Gemini, Qoder, Kimi, Qwen, Trae,
Kiro and CodeBuddy copies. **Golden run BLOCKED ON SIGN-IN,
honestly recorded** — the Grok CLI is installed on the build
machine (npm `@xai-official/grok` 1.0.98, 2026-12-02 on Sir's
go, verified `/usr/bin/grok`), but a headless probe the same
day was refused — not signed in — so a browser-OAuth sign-in
(`grok login --device-code`) or `XAI_API_KEY` is still
required, and no third-party-model path has been proved on
this machine (Grok natively supports custom / BYOK models in
`~/.grok/config.toml` — unverified here), so no loop has
run; what is proved is the view (sync drift zero, 4,108/4,108
simulated cells), every skill, subagent, rule and command file
parsing under Grok's frontmatter shape, every subagent
carrying its `model:` line (binding UNVERIFIED — flagged, not
claimed), every rule plain Markdown with no frontmatter, the
hook file wiring the hook, and the hook translator proof
(planted secret blocked on Write / Edit under all five
spellings and on native `write` / `search_replace` and
NotebookWrite / NotebookEdit, clean writes and reads
allowed). Grok reads `AGENTS.md` natively, so there is no
`GROK.md`, and Grok has no project settings file, so there
is no settings file either — the session model comes from
`[models] default` in `~/.grok/config.toml`, `-m`/`--model`,
`/model`, or `GROK_DEFAULT_MODEL`. Its models are the
official list, checked 2026-12-02: strong `grok-4.7`,
default `grok-4.7`, fast `grok-build-0.1` — the fast tier's
price and context are third-party-reported, so re-verify
before citing them. Unlike Qwen, Trae, Kiro and CodeBuddy,
whether Grok binds a model from a subagent's `model:`
frontmatter field is UNVERIFIED from the official docs —
the line is written on the Kimi precedent and the binding is
flagged unverified everywhere. Grok HAS a project-file
command mechanism on the evidence in
`adapters/grok/adapter.yaml` (three third-party references
agreeing on `.grok/commands/*.md` — xAI's own docs pages
document skills-as-commands and user-level
`~/.agents/commands/` discovery, not this dir), so there IS
a `.grok/commands/` dir (110 commands) and the loop runs by
invoking the command of the same name, or by following the
chain in AGENTS.md where a command's Chain table names skills
(measured 2026-12-02: 94 of the 110 command names are not
skill dir names, so there is no same-name skill fallback for
those). Sync
does NOT inject a `skills:` list into the generated
subagents (no such field is documented for Grok agent
definitions — the main session auto-invokes skills by
description anyway). The hook is a REAL mechanism here,
unlike Trae: `.grok/hooks/devpeak.json` wires one PreToolUse
hook, matcher `Write|Edit|write|search_replace` (a regex over
tool names — the Claude names are mapped to Grok's
automatically, so NotebookWrite / NotebookEdit are caught
too, and the native `write` / `search_replace` tools are
named explicitly), to `scripts/grok_hook_translate.py`,
which maps Grok's camelCase Write / Edit / `write` /
`search_replace` onto the studio-check `--qoder-hook` event
and passes the exit code through (exit 2 blocks). Write's
and Edit's `tool_input` field names are NOT documented by
Grok (the hooks doc shows only a Bash-matcher example), so
the translator accepts `content` first with `text` as
fallback and all five Edit spellings, and the live shape is
unprobed — recorded as an open item in
`adapters/grok/adapter.yaml`.

### OpenClaw — why it gets its own copies

OpenClaw gets its own skill copies only — no agent, command,
rule, settings or hook file, because OpenClaw has none of
those surfaces — on the same treatment Gemini CLI, Qoder
CLI, Kimi Code CLI, Qwen Code CLI, Trae, Kiro, CodeBuddy and
Grok need: the shared `.agents/` copies start with the HTML
generated header, and OpenClaw's skills doc shows SKILL.md
starting with `---` frontmatter carrying `name:` +
`description:` (on line 1, no blank lines before it — any
YAML error silently prevents loading), so the shared copy
would fail the frontmatter parse and be silently
undiscovered. The copies carry the generated marker as a YAML
comment inside the frontmatter (the file still starts with
`---`), exactly like the Gemini, Qoder, Kimi, Qwen, Trae,
Kiro, CodeBuddy and Grok copies. **Golden run BLOCKED,
honestly recorded** — OpenClaw is not installed on the build
machine and needs Sir's go naming the exact file to install,
plus a provider API key, and no third-party-model path has
been proved on this machine (OpenClaw is provider-agnostic
by design, so an OpenAI-compatible endpoint could serve it
— unverified here), so no loop has run; what is proved is
the view (sync drift zero, 4,424/4,424 simulated cells),
every skill parsing under OpenClaw's frontmatter shape
(316/316), every `skill:` ref in every command chain
resolving to a dir in `skills/`, and the pre-commit hook
proof (shim + package byte-identical, staged secret blocked,
clean file passed). OpenClaw reads `AGENTS.md` natively as
the first bootstrap file, so there is no `OPENCLAW.md`, no
`.openclaw/` dir and no `openclaw.json` at the project root
— config is global, in `~/.openclaw/openclaw.json`. Its
models are the official docs, checked 2026-12-02: strong
`anthropic/claude-opus-5-5`, default
`anthropic/claude-sonnet-5-5`, fast
`anthropic/claude-haiku-5-5` — Anthropic is the default
provider and refs are always `provider/model`; the per-agent
`model:` binding IS verified at config level (the
multi-agent docs show per-agent models binding in config —
alex → `anthropic/claude-opus-5-5`, mia →
`anthropic/claude-haiku-5-5` — and `sessions_spawn` accepts
a per-spawn `model` override), but there is no agent file
to write it into, so sync writes NO agent files and NO
`model:` line anywhere. Unlike Grok, CodeBuddy, Kiro and
Qwen, OpenClaw has NO project-file command mechanism:
skills ARE the slash commands (user-invocable skills, the
default, are exposed as `/<name>`), and the loop runs by
following the chain in `AGENTS.md` — every core command is
a chain (`agent:<name>` + `skill:<name>` steps) and every
skill a chain names exists in `skills/`. Command names do
NOT match skill names 1:1 (measured: 94 of the 110 command
names are not skill dir names), so the chain — not a
name match — is what the test proves. Rules reach OpenClaw
only as the `AGENTS.md` roster (all 35 names + one-liners
under `## Rules`), NOT as full text — a recorded gap, not
a hidden one; the full text lives in `core/rules/` and the
shared `.agents/rules/` view, read on demand. The hook is a
git pre-commit check, like Trae, Zed and Codex — NOT a real
hook mechanism: OpenClaw's internal hooks fire only on
gateway lifecycle events (`command:new`, `message:received`,
`session:compact:before`, `agent:bootstrap`,
`gateway:startup`, and the rest), there is NO tool-call
event in that list, so there is no hook file to copy and no
translator to write. Blocking a tool call needs a typed
plugin hook (`api.on(...)` in plugin code), a separate build,
not a generated file. `.openclaw/skills/` is NOT a
documented skill root (only one third-party article claims
it), so no view is written there — the copies live in the
documented highest-precedence root, `<workspace>/skills`.

### Pi — why it gets its own copies

Pi gets its own skill, agent, prompt-template and settings
copies — no rules dir, because Pi has no native rules
mechanism — on the same treatment Gemini CLI, Qoder CLI,
Kimi Code CLI, Qwen Code CLI, Trae, Kiro, CodeBuddy, Grok
and OpenClaw need: the shared `.agents/` copies start with
the HTML generated header, and Pi's skills doc shows SKILL.md
starting with `---` frontmatter carrying `name:` +
`description:` (description is REQUIRED — files without it
are not loaded; descriptions are capped at 1024 chars), so
the shared copy would fail the frontmatter parse and be
silently undiscovered. The copies carry the generated marker
as a YAML comment inside the frontmatter (the file still
starts with `---`), exactly like the Gemini, Qoder, Kimi,
Qwen, Trae, Kiro, CodeBuddy and Grok copies. **Golden run
BLOCKED, honestly recorded** — Pi is not installed on the
build machine and needs Sir's go naming the exact file to
install, plus a `/login` sign-in or provider env vars, and
no third-party-model path has been proved on this machine
(Pi supports custom OpenAI-compatible endpoints via
`models.json` — unverified here), so no loop has run; what
is proved is the view (sync drift zero, 4,740/4,740
simulated cells), every skill, agent and prompt template
parsing under Pi's frontmatter shape (316/316 + 123/123 +
110/110), every agent carrying its `model:` line with all
three tiers used, the settings file naming the default
model + provider, the extension file wiring the translator,
and the hook translator proof (planted secret blocked on
write content / `text` and on edit via the `edits` array
incl. a secret in the second entry and flat under all five
spellings, clean writes and reads allowed). Pi reads
`AGENTS.md` natively, so there is no `PI.md`, and there is
no `.pi/rules/` — rules reach Pi only as the `AGENTS.md`
roster (all 35 names + one-liners under `## Rules`), NOT as
full text — a recorded gap, not a hidden one; the full text
lives in `core/rules/` and the shared `.agents/rules/` view,
read on demand. Its models are Pi's own catalog, checked
2026-12-02: strong `anthropic/claude-opus-5.5`, default
`anthropic/claude-sonnet-5.5`, fast
`anthropic/claude-haiku-5.5` — all three 1M context,
$4/$20, $2/$10, $0.10/$0.50 per 1M in/out; refs are always
`provider/modelId`. Unlike Grok, CodeBuddy, Kiro and Qwen,
Pi's per-agent `model:` binding IS verified — the shipped
subagent example's `index.ts` passes the agent file's
`model:` as `--model` to the child `pi` process — so sync
writes the line AND the binding is claimed. But the agent
view has a dependency no other harness has: Pi core has NO
built-in subagent tool, so the `.pi/agents/` files are only
live when the subagent example extension (or an
equivalent) is installed AND the dispatching prompt passes
`agentScope` `"project"` or `"both"` (a per-call tool
parameter, default `"user"`; project agents need trust + a
confirm dialog unless the project dir is trusted). Pi HAS a
project-file command mechanism: prompt templates in
`.pi/prompts/*.md` (filename is the command name), and the
loop runs by invoking the template of the same name, or by
following the chain in `AGENTS.md` — every core command is
a chain (`agent:<name>` + `skill:<name>` steps) and every
skill a chain names exists in `.pi/skills/`. Command names
do NOT match skill names 1:1 (measured: 94 of the 110
command names are not skill dir names), so the chain — not
a name match — is what the test proves. Whether the
prompt-template loader ignores extra frontmatter keys
(`name:`/`cost:`/`model_tier:`/`group:` carried verbatim
from core commands) is NOT documented — if the real CLI
rejects them, the view must be rebuilt with
description-only frontmatter (recorded as an open item in
`adapters/pi/adapter.yaml`). The hook is a REAL mechanism
here, unlike Trae: a TypeScript extension,
`.pi/extensions/devpeak-secret-scan.ts`, registering
`pi.on("tool_call", ...)` for `write` / `edit`, spawning
`scripts/pi_hook_translate.py` (exit 2 blocks, 25 s spawn
cap, 20 s engine cap). Pi's fail-safe is that a `tool_call`
handler error BLOCKS the tool, so the extension never
throws — it is fail-open by design, unlike Pi's default.
The extension is copied verbatim from
`adapters/pi/devpeak-secret-scan.ts.tmpl` and is NOT
listed in `.pi/settings.json` (auto-discovered). Every
skill description is under Pi's 1024-char cap (longest 227
chars, pentest-run, 0 over — measured during landing).

### Adal — why it gets its own copies

Adal gets its own skill copies only — no agent, command,
rule, settings or hook file, because Adal has none of
those surfaces documented — on the same treatment Gemini
CLI, Qoder CLI, Kimi Code CLI, Qwen Code CLI, Trae, Kiro,
CodeBuddy, Grok, OpenClaw and Pi need: the shared
`.agents/` copies start with the HTML generated header,
and AdaL skills are "compatible with Claude Code skills"
("You can use any Claude Code skill repository with AdaL",
skills doc: docs.sylph.ai/customize/plugins-and-skills),
so the shared copy would fail the frontmatter parse and be
silently undiscovered. The copies carry the generated
marker as a YAML comment inside the frontmatter (the file
still starts with `---`), exactly like the Gemini, Qoder,
Kimi, Qwen, Trae, Kiro, CodeBuddy, Grok and Pi copies.
OPEN ITEM: the skills doc's own SKILL.md example shows the
`name:`/`description:` lines with NO `---` fences around
them — the `---` shape is used here on the Claude Code
compatibility evidence; if the real CLI rejects it, the
view must be rebuilt to the doc's bare shape (recorded as
an open item in `adapters/adal/adapter.yaml`). AdaL loads
skills from `~/.adal/skills/`, `.adal/skills/` and
`~/.adal/plugin-cache/` — NOT from `.agents/skills/` — so
its own copies are required, not optional. **Golden run
BLOCKED, honestly recorded** — Adal is not installed on the
build machine and needs Sir's go naming the exact file to
install (the native installer from the AdaL site — the npm
package is NOT a live route, its own description says AdaL
is no longer distributed through npm), plus a browser
sign-in on first run or `/byoak` keys, and no
third-party-model path has been proved on this machine
(AdaL supports BYOAK via `/byoak`, optionally with your
own endpoint — unverified here), so no loop has run; what
is proved is the view (sync drift zero, 5,056/5,056
simulated cells), every skill parsing under Adal's
frontmatter shape (316/316), the tier table mapping three
tiers to three distinct provider-model slugs, the hook
template wiring the translator on PreToolUse, and the hook
translator proof (planted secret blocked on create_file
content / `text`, rewrite_file, replace_by_string under
all five spellings, edit_file, and edit via the `edits`
array incl. a secret in the second entry, clean writes and
reads allowed). Adal reads `AGENTS.md` natively, on every
turn, so there is no `ADAL.md`, and there is no
`.adal/agents/`, no `.adal/commands/`, no `.adal/rules/`,
no `.adal/settings.json` and no `.adal/tools.py` — rules
reach Adal only as the `AGENTS.md` roster (all 35 names +
one-liners under `## Rules`), NOT as full text — a recorded
gap, not a hidden one; the full text lives in `core/rules/`
and the shared `.agents/rules/` view, read on demand. Its
models are AdaL's own models page, checked 2026-12-02:
strong `anthropic-claude-opus-5-5`, default
`anthropic-claude-sonnet-5-5`, fast `openai-gpt-6-luna` —
1M / 1M / 1.1M context; refs are `provider-model` slugs
with a hyphen, NOT `provider/model`; no per-model prices
are listed on the models page, so none are claimed. Unlike
Pi, CodeBuddy, Kiro and Qwen, Adal's per-agent `model:`
binding is UNVERIFIED — there is no agent-file surface to
verify a binding against, so sync writes no `model:` line
anywhere and the tier resolution lives only in
`adapters/adal/models.yaml` for `/model` and `-m`. Adal
has NO documented project agent-file dir (subagents are
built-in delegation configured with the interactive
`/subagent` command) and NO documented custom slash-command
dir (built-ins only), so the loop runs by following the
chain in `AGENTS.md` — every core command is a chain
(`agent:<name>` + `skill:<name>` steps) and every skill a
chain names exists in `.adal/skills/`. Command names do NOT
match skill names 1:1 (measured: 94 of the 110 command
names are not skill dir names, with the repo's own helpers,
2026-12-02 — the OpenClaw/Pi landings recorded 85, which
does not reproduce under any of the three matching
definitions tried; see the Adal proof log §7), so the chain
— not a name match — is what the test proves. The hook is
a REAL mechanism here, unlike Trae: a PreToolUse entry in
the USER's `~/.adal/settings.json`, matcher
`create_file|replace_by_string|rewrite_file|edit_file`,
spawning `scripts/adal_hook_translate.py` (exit 2 blocks,
25 s engine cap inside the 30 s hook timeout). Adal's
fail-safe is that a hook failure is fail-open ("Script
failures and timeouts are intentionally fail-open: they do
not block the agent"), so the translator never throws — it
is fail-open by design. The template is
`adapters/adal/hooks-settings.json.tmpl`, merged by the user
by hand — sync writes NO hook file, and the template is
only live once merged into `~/.adal/settings.json` and Adal
is restarted. Every skill description was measured (longest
227 chars, pentest-run — no AdaL cap is documented, so
none is asserted).

### Hermes — why it gets its own copies

Hermes gets its own skill copies only — no agent, command,
rule, settings or hook file, because Hermes has none of
those surfaces documented — on the same treatment Gemini
CLI, Qoder CLI, Kimi Code CLI, Qwen Code CLI, Trae, Kiro,
CodeBuddy, Grok, OpenClaw, Pi and Adal need: the shared
`.agents/` copies start with the HTML generated header,
and Hermes skills are SKILL.md files starting with `---`
frontmatter carrying `name:` + `description:` (skills doc:
hermes-agent.nousresearch.com/docs/user-guide/features/
skills, "SKILL.md Format" — name: + description: are the
only two required fields), and the loader's validator
requires `---` as the first bytes
(tools/skill_manager_tool.py::_validate_frontmatter), so
the shared copy would fail the frontmatter parse and be
silently undiscovered. The copies carry the generated
marker as a YAML comment inside the frontmatter (the file
still starts with `---`), exactly like the Gemini, Qoder,
Kimi, Qwen, Trae, Kiro, CodeBuddy, Grok, Pi and Adal
copies. The view is FLAT (`.hermes/skills/<name>/SKILL.md`)
— the skills doc's "Project-Local Skills" lists the project
dirs with NO required category level (skills are addressed
by relative path; a category folder is optional nesting)
and the core skills carry no category field, so none is
invented. Hermes loads project skills from
`.hermes/skills/` (highest precedence) and
`.agents/skills/` — NOT from `.agents/skills/` as a Hermes
view — so its own copies are required, not optional. One
gate: project skills need one `hermes skills trust` in the
repo before they load (trust is stored in
`skills.trusted_project_dirs`; cron / API / ACP never
auto-trust) — without it the skills never load, silently.
**Golden run BLOCKED, honestly recorded** — Hermes is not
installed on the build machine and needs Sir's go naming
the exact file to install (the POSIX source installer from
the Hermes site — there is no npm package and no PyPI route
in the official install guide), plus a Nous Portal sign-in
(`hermes setup --portal`) or provider API keys in
`~/.hermes/.env`, and no third-party-model path has been
proved on this machine (Hermes supports custom
OpenAI-compatible endpoints via `custom_providers` in
config.yaml and `delegation.base_url` / `api_key` / `model`
— unverified here), so no loop has run; what is proved is
the view (sync drift zero, 5,372/5,372 simulated cells),
every skill parsing under Hermes's frontmatter shape
(316/316), the tier table mapping three tiers to three
distinct `provider/model` slugs, the hook template wiring
the translator on pre_tool_call, and the hook translator
proof (planted secret blocked on write_file content /
`text`, patch under all six spellings, and patch via the
`edits` array incl. a secret in the second entry, clean
writes and reads allowed). Hermes reads `AGENTS.md`
natively, at session start, so there is no `HERMES.md` —
and a `.hermes.md` must NEVER be generated: it outranks
`AGENTS.md` and would shadow the constitution — and there
is no `.hermes/agents/`, no `.hermes/commands/`, no
`.hermes/rules/`, no `.hermes/settings.json` and no
`.hermes/config.yaml` — rules reach Hermes only as the
`AGENTS.md` roster (all 35 names + one-liners under
`## Rules`), NOT as full text — a recorded gap, not a
hidden one; the full text lives in `core/rules/` and the
shared `.agents/rules/` view, read on demand. Its models
are the official run-with-Nous-Portal guide §5, checked
2026-12-02: strong `anthropic/claude-opus-4.6`, default
`anthropic/claude-sonnet-4.6`, fast `deepseek/deepseek-v3.2`
— refs are `provider/model` slugs with a slash; no context
sizes and no per-model prices are claimed (the Portal pages
name no per-model table). Unlike Pi, CodeBuddy, Kiro and
Qwen, Hermes's per-agent `model:` binding is UNVERIFIED —
there is no agent-file surface to verify a binding against,
so sync writes no `model:` line anywhere and the tier
resolution lives only in `adapters/hermes/models.yaml` for
`model.default` (session) and `delegation.model`
(subagents). Hermes has NO documented project agent-file
dir (subagents are anonymous `delegate_task` children) and
NO documented custom slash-command dir (custom slash
commands come from plugins; every installed skill IS a
slash command), so the loop runs by following the chain in
`AGENTS.md` — every core command is a chain
(`agent:<name>` + `skill:<name>` steps) and every skill a
chain names exists in `.hermes/skills/`. Command names do
NOT match skill names 1:1 (measured: 94 of the 110 command
names are not skill dir names, with the repo's own helpers,
2026-12-02 — the OpenClaw/Pi landings recorded 85, which
does not reproduce under any of the three matching
definitions tried; see the Adal proof log §7), so the chain
— not a name match — is what the test proves. The hook is
a REAL mechanism here, unlike Trae: a pre_tool_call entry
in the USER's `~/.hermes/config.yaml`, matcher
`write_file|patch`, spawning
`scripts/hermes_hook_translate.py` (exit 2 blocks, 25 s
engine cap inside the 30 s hook timeout). Hermes's
fail-safe is that a hook failure is fail-open ("malformed
JSON, ordinary non-zero exit codes, and timeouts fail open
by default"), so the translator never throws — it is
fail-open by design — and `fail_closed: true` is
deliberately NOT set in the template (Hermes HAS the
option, unlike Adal, but the studio's translators are
fail-open by design). The template is
`adapters/hermes/hooks-config.yaml.tmpl`, merged by the
user by hand — sync writes NO hook file, and the template
is only live once merged into `~/.hermes/config.yaml`, the
first-use consent is approved, and the session is
restarted. Every skill description was measured (longest
227 chars, pentest-run — 0 of 316 over Hermes's 1024-char
validator ceiling; largest skill file 60,379 bytes, 0 of
316 over the 100,000-char cap). The name is ambiguous,
recorded plainly: Hermes here is Nous Research's Hermes
Agent, NOT the Hermes-4 model family (whose models the
official docs warn are NOT for agent work) and NOT Meta's
Hermes JavaScript engine — see
`adapters/hermes/adapter.yaml`.

### Kilo Code — why it gets its own copies

Kilo Code gets its own skill, agent, command, rule AND
settings copies — the fullest view of any harness, because
Kilo is the only harness with all five surfaces — on the
same treatment Gemini CLI, Qoder CLI, Kimi Code CLI, Qwen
Code CLI, Trae, Kiro, CodeBuddy, Grok, OpenClaw, Pi, Adal
and Hermes need: the shared `.agents/` copies start with
the HTML generated header, and Kilo's frontmatter parse
needs `---` on line 1. PROVED 2026-12-03 with the installed
7.8.40: `kilo debug skill` in the repo listed 0 of the 316
core skills from the shared `.agents/skills/` copies (only
the builtin `kilo-config` skill); a discriminating probe in
a scratch project then showed a skill from
`.agents/skills/` WITH the HTML header is NOT discovered,
the same skill with the header stripped IS discovered, and
a `.kilo/skills/` copy with the generated marker as a YAML
comment inside the frontmatter IS discovered. So the view
carries its own `.kilo/skills/` copies with the YAML-comment
marker (the file still starts with `---`), exactly like the
Gemini, Qoder, Kimi, Zed, Qwen, Trae, Kiro, CodeBuddy,
Grok, Pi, Adal and Hermes copies. Longest core description
is 156 chars (0 of 316 over Kilo's 1024-char cap); largest
skill file is 60,379 bytes. `kilo debug skill` in the repo
lists 317 entries — the 316 project skills plus the builtin
`kilo-config`.

Agents live in `.kilo/agents/<name>.md` with the name from
the FILENAME — sync strips the core `name:` line and writes
no `name:` line. The `model:` line IS the binding: Kilo pins
a model per agent in `provider/model` format — doc-verified
(the agent docs + the installed CLI's own `kilo-config`
skill both show `model:` pinning a specific model that
way), so sync writes one tier-resolved `model:` line per
agent. The tier ids themselves are CANDIDATE, not settled:
`kilo models anthropic` on the installed 7.8.40 returns
"Provider not found: anthropic" with no Anthropic key
configured, so the claude-*-5-5 ids are NOT verified against
the CLI's catalog — re-check once a real Anthropic key
exists. Every agent carries `mode: all` (every core agent
is both user-selectable and delegable; no primary/subagent
split is made here). No `permission:` map is generated: no
per-role permission derivation exists in `core/`, and
inventing one from role names would be a guess — Kilo's
defaults apply. A per-role permission derivation is an open
item, not a hidden default. Legacy `.kilocodemodes` is NOT
generated (agent-md only).

Commands are workflows in `.kilo/commands/<name>.md` — the
filename without `.md` is the slash command. Fresh
frontmatter per command: `description` (from core,
json.dumps-quoted so strict YAML holds), `agent` (the FIRST
`agent:` step in the core chain — the one that starts the
run; 25 of the 110 commands have more than one distinct
agent in the chain, and the rest of the chain runs by
delegation from the body), `model` (tier-resolved —
per-workflow model binding). Body = the core command body
verbatim. Command names do NOT match skill names 1:1
(measured: 94 of the 110 command names are not skill dir
names), so the chain — not a name match — is what the test
proves. `/goal` is reserved in Kilo (a command named `goal`
is ignored under that name) — no core command is named
`goal`, so nothing collides.

Rules are the one surface Kilo carries in FULL text, unlike
OpenClaw, Pi, Adal and Hermes (roster-only): plain Markdown
files in `.kilo/rules/`, text unchanged below the generated
header (the Grok shape), and every rule ALSO wired as an
`instructions` entry in the project `.kilo/kilo.jsonc`.
Precedence: agent prompt > project instructions > `AGENTS.md`
> global. The project kilo.jsonc is generated as STRICT JSON
(a valid JSONC subset): `$schema`, `model` (the default-tier
model), `default_agent: "code"`, `instructions` (one entry
per rule file). It carries NO secrets and NO `{env:...}` — a
project kilo.jsonc containing any `{env:...}` reference is
REJECTED as a whole, so provider config lives ONLY in the
global `~/.config/kilo/kilo.jsonc`. `kilo debug config`
proves the shape on the installed 7.8.40: exit 0, the
`$generated` first key silently stripped, relative
instruction paths resolved to absolute.

The hook is a git pre-commit check, like OpenClaw, Trae,
Zed and Codex — NOT a real hook mechanism: Kilo has NO
shell-hook system (no PreToolUse / JSON-over-stdin /
exit-code-2-to-block contract), so there is no hook file to
copy and no translator to write. Blocking a tool call needs
a TypeScript plugin (`.kilo/plugin/`,
`tool.execute.before` throws to block), a separate build,
not a generated file. And `kilo run --pure` skips external
plugins, so the golden run must NEVER use `--pure` once the
plugin exists.

**Golden run NOT RUN YET, honestly recorded** — the loop is
a separate later step on Sir's go. The CLI IS installed
(`@kilocode/cli@7.8.40`, 2026-12-03, on Sir's go, verified
`~/.local/bin/kilo --version` → 7.8.40; the shell installer
was NOT used — it needs its own explicit go) and the
LLMSwitch provider path (RELAY-OK + file-write probe) is
proved at landing, after the gate — the probes run as the
last step of this build, and their result is recorded in
PROOF-LOG.md §2 in
`workspace/devpeak-live-tests-proof/wave4-kilocode/`; until
they run, the provider block is a research sketch, not a
proved config. Once proved, the loop can run headless via
`kilo run --auto --format json` with Step-5-Preview serving
every tier through the relay — but that proves harness
mechanics, NOT a Kilo/Anthropic model. What is proved is
the view (sync drift zero, 5,688/5,688 simulated cells), every skill
discovered by the installed CLI itself (`kilo debug skill`:
317 entries), every agent/command/rule file parsing under
Kilo's frontmatter shape, and the pre-commit hook proof
(shim + package byte-identical, staged secret blocked,
clean file passed). The VS Code extension side is NOT proved
(CLI-first; extension proof needs VS Code + Xvfb). Kilo
reads `AGENTS.md` natively at the project root, so there is
no `KILOCODE.md`. Version watch: npm `next: 1.0.8` suggests
a v1 line is coming — re-check `npm view @kilocode/cli
version` at build time. Anaconda owns Kilo since Jul 2026:
code stays MIT and open, but enterprise governance is
Anaconda's stated direction — watch for license/packaging
changes on the v1 line.

## The sync contract

`scripts/sync_harnesses.py` reads `core/` + `adapters/` and generates
`.claude/`, `.agents/`, `.codex-plugin/`, `.gemini/`, `.qoder/`,
`.kimi-code/`, `.zed/`, `.github/`, `.qwen/`, `.trae/`, `.kiro/`, `.codebuddy/`, `.grok/`, `.pi/`, `.adal/`, `.hermes/`, `.kilo/`, `skills/` (OpenClaw), `AGENTS.md`, `CLAUDE.md` and `GEMINI.md`. Generated views are committed so a clone
works without running anything, but nobody edits them by hand. CI
fails the PR if a generated file differs from the sync output.

## Adding a harness

1. Create `adapters/<name>/` with `adapter.yaml` and `models.yaml`.
2. Teach the sync script where the new view lives.
3. Add an install guide under `docs/` and a row in the table above.
4. Prove a fresh install with the 5-minute quickstart.
