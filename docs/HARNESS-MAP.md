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

## The sync contract

`scripts/sync_harnesses.py` reads `core/` + `adapters/` and generates
`.claude/`, `.agents/`, `.codex-plugin/`, `.gemini/`, `AGENTS.md`,
`CLAUDE.md` and `GEMINI.md`. Generated views are committed so a clone
works without running anything, but nobody edits them by hand. CI
fails the PR if a generated file differs from the sync output.

## Adding a harness

1. Create `adapters/<name>/` with `adapter.yaml` and `models.yaml`.
2. Teach the sync script where the new view lives.
3. Add an install guide under `docs/` and a row in the table above.
4. Prove a fresh install with the 5-minute quickstart.
