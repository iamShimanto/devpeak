# Harness map

One core, every harness. Only three things differ per tool: where the
files live, what the models are called, and how hooks fire. Everything
else — the words inside every agent and skill — stays identical.

## The map

### Which harnesses DevPeak supports, and where their generated views live

| Harness | Skills live in | Agents live in | Main file | Models (strong / default / fast) | Hooks |
| --- | --- | --- | --- | --- | --- |
| Claude Code (v1, primary) | `.claude/skills/` | `.claude/agents/` | `CLAUDE.md` (+ `AGENTS.md`) | opus / sonnet / haiku | `.claude/settings.json`, PreToolUse Write/Edit |
| Codex (v1, primary) | `.agents/skills/` | `.agents/agents/` | `AGENTS.md` | GPT coding models — see `adapters/codex/models.yaml`, verify at build time | git pre-commit check |
| Google Antigravity (v1, primary) | `.agents/skills/` | `.agents/agents/` | `AGENTS.md` | carbon / neon / hydrogen | `.agents/hooks.json`, PreToolUse Write/Edit |
| Gemini CLI (Wave 1, first) | `.gemini/skills/` | `.gemini/agents/` | `GEMINI.md` (+ `AGENTS.md`) | gemini-2.5-pro / gemini-3.5-flash / gemini-3.1-flash-lite | `.gemini/settings.json`, BeforeTool write_file/replace |
| Qoder (Wave 1, second) | `.qoder/skills/` | `.qoder/agents/` | `AGENTS.md` (read natively) | Ultimate / Auto / Efficient | `.qoder/settings.json`, PreToolUse Write/Edit |
| Kimi Code CLI (Wave 1, third) | `.kimi-code/skills/` | `.kimi-code/agents/` | `AGENTS.md` (read natively) | kimi-code/k3 / kimi-code/kimi-for-coding / kimi-code/kimi-for-coding-highspeed | `~/.kimi-code/config.toml`, PreToolUse Write/Edit |
| Zed (Wave 1, fourth) | `.zed/skills/` | — (no agents dir) | `AGENTS.md` (read natively) | claude-opus-5.5 / claude-sonnet-4-5 / claude-haiku-5.5 | git pre-commit check (no hook mechanism) |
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
| `adapters/codex/` | `.agents/` mapping (shared), GPT model placeholders, `plugin.json` template |
| `adapters/antigravity/` | `.agents/` mapping (shared), Gemini tier names, `hooks.json` template |
| `adapters/gemini/` | `.gemini/` mapping, Gemini CLI model names, `settings.json` template, `GEMINI.md` template, command TOML generation |
| `adapters/qoder/` | `.qoder/` mapping, Qoder routing tiers, `settings.json` template (no main-file template — Qoder reads `AGENTS.md` natively) |
| `adapters/kimi/` | `.kimi-code/` mapping, Kimi Code model names, `hooks-config.toml.tmpl` for the user's config (no main-file template, no commands — Kimi reads `AGENTS.md` natively and has no custom slash-command directory) |
| `adapters/zed/` | `.zed/` mapping (skills only), Zed model names, `settings.json` template (no agents/commands/rules dirs, no hook file — Zed has none of those mechanisms; skills are the slash commands, the hook runs as a git pre-commit check) |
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

### Qoder — why it gets its own copies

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
DevPeak's 316 descriptions total 60,968 bytes — 9,768 (19.1%)
over Zed's 50KB cap — so roughly the last fifth of the catalog
is dropped from the agent's view (dropped skills stay invocable
by hand). The trim is separate best-work. **Golden run BLOCKED
ON A MODEL:** Zed 1.30.2 is installed on the build machine and
runs headless under Xvfb + lavapipe, but no model is configured
— it needs a Zed plan login or an Anthropic key. Proof in
`workspace/devpeak-live-tests-proof/wave1-zed/`.

## The sync contract

`scripts/sync_harnesses.py` reads `core/` + `adapters/` and generates
`.claude/`, `.agents/`, `.codex-plugin/`, `.gemini/`, `.qoder/`,
`.kimi-code/`, `.zed/`, `AGENTS.md`, `CLAUDE.md` and `GEMINI.md`. Generated views are committed so a clone
works without running anything, but nobody edits them by hand. CI
fails the PR if a generated file differs from the sync output.

## Adding a harness

1. Create `adapters/<name>/` with `adapter.yaml` and `models.yaml`.
2. Teach the sync script where the new view lives.
3. Add an install guide under `docs/` and a row in the table above.
4. Prove a fresh install with the 5-minute quickstart.
