# Changelog

All notable changes to DevPeak are recorded here. The format follows
Keep a Changelog, and the project follows Semantic Versioning.

## [Unreleased]

### Added — Phase 6: Peak Memory, the studio learns

- **Peak Memory (`core/memory/FORMAT.md` + `instinct-schema.md`):** four layers as plain files in the user's own project (`.devpeak/memory/`): session summaries, project facts (`facts.md`), instincts (`pending/` → `approved/`/`rejected/`), and ranked memory search. Nothing becomes an instinct without a recorded user approval; pending instincts are never returned as rules.
- **8 skills (55 total):** remember, session-summary, session-handover, project-memory, memory-search, instinct-create, instinct-review, instinct-prune. Context-pack and context-prune stay in Phase 8 with the Context Engine, by design.
- **2 agents (66 total):** memory-keeper (owns summaries, facts, handovers, search) and instinct-reviewer (judges proposals — the user decides).
- **6 templates (20 total):** session-summary, project-memory, instinct, memory-search-result, handover, incident-memory.
- **`scripts/peak_memory.py`:** stdlib-only CLI — init, session, fact, propose, approve, reject, prune, list, search, self-test. Refuses secrets (never prints them), refuses duplicate facts and duplicate instincts, and keeps pending instincts out of search results.
- **Commands wired:** `/remember`, `/recall`, `/instincts`, `/summary` now chain to the memory crew and the new skills; their Phase 5 `Requires` notes are gone. `/context` and `/research` still front Phase 8.
- **Validators extended:** `validate_core.py` checks the memory format, instinct schema, templates, and examples; `run_evals.py` runs `peak_memory.py self-test` as a global; `peak_shield.py` scans `core/memory/` + `core/templates/` (305 files, 0 BLOCK/WARN) with a new memory-hidden-instruction fixture, caught.
- **Docs:** README Phase 6 section, `docs/MEMORY.md`, WORKFLOWS.md Phase 6 section, getting-started session-summary example, studio-help roster lists 55 skills and 66 agents.
- Proof run: two-session simulation in a fresh temp repo — session 1's hand-copy deploy serves the old build, the correction becomes an approved instinct, session 2 searches memory first and deploys by git pull. Secret planted in a memory write refused; unapproved instinct never applied.

### Added — Phase 5: commands, the front door

- **110 commands (7 groups) in `core/commands/`:** Start + plan 14 (`/start` … `/scope`), Build 24 (`/build` … `/integrate` + 10 stack commands), Quality 20 (`/tdd` … `/golden`), Security 10 (`/shield` … `/hardening`), Ship 16 (`/docker` … `/postmortem`), Memory + docs 12 (`/remember` … `/faq`), Team 14 (`/team-frontend` … `/team-oncall`). Every command files its chain (named agents + skills), cost tier, model tier, inputs, done output, and done-checklist — no silent runs. The 22 "more" commands the plan left unnamed are named from the plan's intent: quality adds `/contract` `/integration` `/coverage` `/lint` `/typecheck` `/regression` `/flaky` `/golden`; security adds `/audit` `/privacy` `/license` `/hardening`; ship adds `/version` `/tag` `/publish` `/backup` `/restore` `/postmortem`; memory + docs adds `/onboarding` `/faq`; team adds `/team-security` `/team-docs` `/team-design` `/team-oncall`.
- **Every chain resolves:** each `agent:`/`skill:` a command names exists in `core/` today. Honest front doors for later-phase systems, stated in a `Requires` note in the file: `/context` fronts the Context Engine (Phase 8), `/research` fronts the Research system (Phase 8), `/docker` and `/ci` front container/pipeline skills that do not exist yet (verify by hand until they do). `/remember` `/recall` `/instincts` fronted Peak Memory the same way until Phase 6 wired them.
- **Validators extended:** `validate_core.py` checks every command (frontmatter, chain references, done-checklist) and that `core/commands/INDEX.md` matches disk; `run_evals.py` checks all 110 commands plus the quick reference; `peak_shield.py` now scans `core/commands/` (271 files, 0 BLOCK/WARN); CI drift check covers `docs/COMMANDS.md` and `core/commands/INDEX.md`.
- **Sync ships commands everywhere:** `.claude/commands/`, `.agents/commands/`, the Codex plugin manifest (110 commands), `AGENTS.md` and `CLAUDE.md` rosters; sync generates `core/commands/INDEX.md` and the one-page quick reference `docs/COMMANDS.md`.
- **Docs:** README Phase 5 section + quickstart now driven by commands (`/start` → `/brief` → `/spec` → `/crud` + `/page` → `/tdd` → `/review` → `/release`), WORKFLOWS.md Phase 5 chains table, getting-started quickstart updated, CONTRIBUTING "Adding a command" section, studio-help roster lists all 110 commands.
- **Friction fixed by the proof run:** the proof's own code hit the erasable-TypeScript parameter-property trap (Node type stripping rejects it); the 8 TS-emitting build commands (`/page` `/component` `/api` `/crud` `/module` `/node` `/nextjs` `/react-vue`) now carry the erasable-TypeScript note in their inputs.
- Proof run: a loans feature driven end to end in a fresh temp repo following the command files in order — `/start` → `/brief` → `/spec` → `/crud` → `/tdd` → `/review` → `/release` — **10/10 tests pass** (8 CRUD + 2 test-first overdue/returned, the TDD test failing first as it must), review verdict APPROVED with one minor note.

### Added — Phase 3 remainder: all 10 stacks complete

- **28 agents (64 total):** 24 stack specialists — lead, framework, testing, and deploy for each of React/Vue, WordPress, PHP/Laravel, React Native, Flutter, and Rust — plus the 4 missing deploy specialists for Next.js, Node, Python, and Go. React/Vue is one stack group in the Grand Plan v6 §7b, not two separate stacks.
- **9 skills (47 total — Stack deep-dives family now complete at 16):** react-patterns, vue-patterns, wordpress-setup, laravel-setup, laravel-queues, react-native-setup, flutter-setup, rust-services, and go-cli (go-cli-specialist finally has its dedicated skill).
- **2 rules (34 total):** php-standards and rust-standards, held back in Phase 4 until those stacks existed. This takes the rule count two over the Grand Plan v6 target of 32, which Phase 4 had already reached without them.
- **6 stack docs:** `core/stacks/react-vue.md`, `wordpress.md`, `php-laravel.md`, `react-native.md`, `flutter.md`, `rust.md`.
- **studio-help roster fixed:** it now lists the full current roster (47 skills, 64 agents, 34 rules).
- Proof run: one feature per new stack group in a fresh temp repo, as far as the local toolchains allow — **17/17 tests pass**: React (4) and Vue (5) rendered server-side and tested for real (React 19.3.1, Vue 3.5.46 via npm); React Native logic-only (4, no RN runtime here); Node deploy health + graceful shutdown (3); Python deploy stdlib health endpoint (1, no FastAPI here). PHP, WordPress, Flutter, Rust, Go, and Next.js deploy written only (no toolchains here).

### Added — Phase 4: quality system

- **11 agents (36 total):** quality-director, qa-lead, security-lead, test-engineer, e2e-engineer, qa-tester, refactor-engineer, performance-engineer, debugger, build-fixer, eval-engineer.
- **12 skills (38 total):** tdd, unit-test, integration-test, e2e-test, contract-test, smoke-check, security-review, performance-review, bug-fix, refactor, build-fix, root-cause.
- **22 rules (32 total — the Grand Plan v6 target):** cache-code, queue-code, e2e-standards, eval-standards, prototype-code, secrets-handling, privacy-baseline, module-structure, naming, pr-standards, release-standards, env-and-secrets, error-handling, observability, logging-standards, performance-budget, seo-baseline, documentation, accessibility-baseline, admin-and-config, ai-code, memory-etiquette. PHP and Rust standards held back until those stacks exist.
- **Hook engine to 24 checks (15 BLOCK, 9 WARN):** secrets, forbidden patterns, module boundaries, missing tests, oversized files, hand-edited generated files, unpinned dependencies, missing `.env.example` entries, memory etiquette.
- **PeakShield (`scripts/peak_shield.py`):** scans the studio for hidden instructions, unsafe tool requests, over-broad permissions, secrets, and licence metadata; per-skill provenance in `core/shield/PROVENANCE.md`; three planted-hole fixtures, all caught; runs in CI.
- **Eval harness (`scripts/run_evals.py`):** static eval for every skill plus validate, sync-drift, hook, and Shield globals — 38/38 skills pass.
- **4 templates (14 total):** test-plan, bug-report, security-review, performance-budget.
- **studio-help roster fixed again:** it still listed the Phase 3 counts (26 skills, 25 agents, 10 rules); it now lists the full current roster (38 skills, 36 agents, 32 rules).
- **CI extended:** PeakShield scan, PeakShield fixture tests, and the eval harness now run on every PR alongside validation, sync-drift, and the hook tests.
- Proof run: a deliberately flawed feature in a fresh temp repo — planted secret, missing test, forbidden pattern, oversized file — caught by the hook and the review skills, then fixed to a clean pass.

### Fixed — found by the Phase 4 proof run

- **Hook `no-sql-concat` false positive:** it flagged any line with braces, so a parameterised query written as an object literal (`{ text: "SELECT ... $1" }`) was blocked. It now flags only real interpolation: `+` concatenation, `${...}`, `.format(...)`, or braces inside a quoted string (f-strings). Verified against five SQL shapes: parameterised, concatenated, template-interpolated, f-string, plain.
- **Hook flagged its own comment:** the check's example comment contained a quoted SQL keyword with braces. Comment reworded; the hook now passes on its own source.
- **Coordination flow:** the generated constitution and WORKFLOWS.md now route through the quality-director before release.
- **security-review template verdict:** it said APPROVED / NEEDS CHANGES while the skill says APPROVED / BLOCKED; the template now matches the skill.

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
