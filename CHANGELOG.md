# Changelog

All notable changes to DevPeak are recorded here. The format follows
Keep a Changelog, and the project follows Semantic Versioning.

## [Unreleased]

### Added — Phase 3: stack specialists

- **12 agents (25 total):** nextjs-specialist, nextjs-rsc-specialist,
  nextjs-testing-specialist, node-specialist, node-express-specialist,
  node-testing-specialist, python-specialist, python-fastapi-specialist,
  python-django-specialist, go-specialist, go-services-specialist,
  go-cli-specialist.
- **8 skills (26 total):** nextjs-app-router, nextjs-testing,
  node-api-patterns, node-queues, fastapi-setup, django-orm, go-services,
  go-concurrency.
- **3 rules (10 total):** typescript-standards, python-standards,
  go-standards.
- **4 stack docs:** `core/stacks/nextjs.md`, `node.md`, `python.md`,
  `go.md` — when to use each stack, its conventions, and its pitfalls.
- **studio-help roster fixed:** it still listed only the MVP roster
  (8 skills, 5 agents, 4 rules); it now lists the full current roster
  (26 skills, 25 agents, 10 rules), as CONTRIBUTING.md already required.
- Proof run: one feature built in three stacks in a fresh temp repo,
  following the new stack skills as written (Next.js page +
  Node API service + FastAPI items service), 22/22 tests pass.

### Added — Phase 2: core build workflows

- **8 agents (13 total):** frontend-lead, backend-lead, data-lead,
  ui-engineer, form-engineer, api-developer, auth-engineer,
  database-engineer.
- **10 skills (18 total):** build-component, build-form, state-setup,
  responsive-fix, build-api, auth-setup, file-upload, queue-setup,
  schema-design, migration.
- **3 rules (7 total):** frontend-code, api-code, database-code.
- **4 templates (10 total):** component, form, api-endpoint, migration.
- v6 skill-anatomy standard, applied to every skill (MVP skills
  retrofitted): frontmatter `invoked-by` and `cost`, plus skip-excuses,
  red-flags and golden-run sections. `scripts/validate_core.py` enforces
  it.
- `rigor` profile in `project.yaml` (`light` by default; `standard` and
  `full` opt-in).
- `custom/` overlay: user overrides live there; sync never reads or
  writes it.
- Proof run: full-stack feature with auth (`/start` to `/release`) in a
  fresh temp repo, following the new skills as written.

### Added

- Phase 0 skeleton: repo layout, MIT licence, contribution and security
  guides, install docs and the CI pipeline.
- `scripts/sync_harnesses.py` — generates the Claude Code (`.claude/`),
  shared Codex / Antigravity / Cursor / OpenCode (`.agents/`) and Codex
  plugin (`.codex-plugin/`) views from `core/` plus the thin per-harness
  adapters. Idempotent; prunes stale generated files.
- `scripts/validate_core.py` — validates agent frontmatter and sections,
  skill frontmatter and done-checklists, rule headings, relative links,
  file naming, and the rule that no harness model name may appear in
  `core/`.
- Adapters for Claude Code, Codex, Google Antigravity and Cursor/OpenCode,
  each with a `model_tier` to model mapping owned by the adapter alone.
- Generated `AGENTS.md` shared constitution and `CLAUDE.md` Claude view.
- CI workflow: core validation, sync-drift check, and hook tests (a
  planted secret is blocked, a clean file passes).

### MVP scope (v0.1.0)

- **5 agents:** producer, technical-director, backend-developer,
  frontend-developer, code-reviewer.
- **8 skills:** start, studio-help, project-brief, spec-writer,
  crud-module, build-page, code-review, release.
- **4 rules:** coding-standards, test-standards, security-baseline,
  git-workflow.
- **1 hook:** secret scan only.
- **First stack:** Next.js + Node, PostgreSQL, pnpm.

## [0.1.0] — Unreleased

First public MVP. The proof run is one full loop — `/start` to `/ship` on
a small CRUD feature — completed separately in Claude Code, Codex and
Google Antigravity.
