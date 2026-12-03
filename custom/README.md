# custom/ — your overrides, never overwritten

Put your own tweaks here and the studio will never touch them: a
reworded skill, a stricter rule for one project, an extra template, a
different default in `project.yaml`.

Rules of the overlay:

- `sync_harnesses.py` does not read or write anything under `custom/`.
  It only ever generates the harness views (`.claude/`, `.agents/`,
  `.gemini/`, `.qoder/`, `.kimi-code/`, `.zed/`, `.github/`, `.qwen/`,
  `.trae/`, `.kiro/`, `.codebuddy/`, `.grok/`, `skills/`, `.pi/`,
  `.adal/`, `.hermes/`, `.kilo/`, `.codex-plugin/`), `AGENTS.md`,
  `CLAUDE.md` and `GEMINI.md` from `core/` plus `adapters/`.
- Nothing in `core/` reads `custom/` either. The overlay is yours alone;
  the studio ships the same in every project, and your changes live here.
- If you change a core skill for one project, copy it here under the same
  name (`custom/skills/<name>/SKILL.md`) and use your copy in that
  project — do not fork the studio to change one workflow.
- If an override turns out to be generally useful, propose it upstream
  as a change to `core/` instead of keeping it private forever.

This folder ships empty on purpose. An empty overlay means you are
running the studio exactly as published.
