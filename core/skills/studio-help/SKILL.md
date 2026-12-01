---
name: studio-help
description: Show what DevPeak can do — list every skill, agent, and rule grouped by job, and say what to do next; use it when someone asks what the studio offers or where to start.
invoked-by: user
cost: low
---

## Purpose

Answer the question "what can this studio do for me?" with the real roster, not a sales pitch. A new user should be able to read this once and know which skill to reach for, who does the work, and what the rules are. If the roster changes, this skill changes with it — it must never list a skill or agent that does not exist.

## Inputs

- Nothing the user needs to provide. The roster below is the source of truth for the studio.
- If the user already has a project, note where they are in the flow (no brief yet, brief done, spec in progress, building, reviewing, releasing) so the "what next" line points at the right skill.

## Steps

1. Confirm which stage the user is at, if they have a project already. A first-time user starts at start; everyone else picks up where they left off.
2. Present the skills grouped by job, exactly as listed below. Do not add, rename, or invent entries.
3. Present the agents and the rules the same way — the same names, no extras.
4. Recommend one next step based on the user's stage, and name the skill that does it.
5. If the user asks for something the studio does not cover yet, say so plainly and point at the closest skill that does exist, rather than pretending the gap is covered.

## Outputs

- The studio roster, grouped by job, as shown below.
- One recommended next step, named explicitly.

### Skills — grouped by job

**Start and plan**

- start — guided onboarding: goal, stack, constraints, then a project brief.
- studio-help — this skill: what the studio offers and what to do next.
- project-brief — turn a goal into a one-page brief.
- spec-writer — turn an approved brief into a buildable spec.

**Build**

- crud-module — build one CRUD module: route, service, repository, schema, test.
- build-page — build one Next.js page from the spec.
- build-component — build one reusable component: props, states, tests, usage note.
- build-form — build one accessible form: labels, field errors, both validation layers.
- state-setup — set up state for one feature: server state cached, client state local.
- responsive-fix — fix one layout break at its cause, verified at three widths.
- build-api — build one contract-first non-CRUD endpoint: contract, schema, service, route, test.
- auth-setup — add session-cookie auth: login, logout, hashed passwords, protected routes.
- file-upload — add one file upload: limits, content-type check, safe storage.
- queue-setup — add one background job: definition, retry policy, visible failures.
- schema-design — design the data model for one feature: entities, fields, relations, indexes.
- migration — write one safe forward-only migration, tested on a copy first.

**Stacks**

- nextjs-app-router — build one App Router route or page group: layout, states, metadata, caching choice.
- nextjs-testing — add tests for one Next.js page or route handler: states, contract, accessibility.
- node-api-patterns — set up the recurring patterns for one Node API service: layout, router, error shape, health.
- node-queues — add one BullMQ background job to a Node service: retry policy, idempotency, visible failures.
- fastapi-setup — set up one FastAPI service the standard way: layout, schemas, dependencies, health.
- django-orm — build one Django feature with the ORM: models, migration, fast queries, admin.
- go-services — build one Go HTTP service the standard-library-first way: handlers, middleware, shutdown.
- go-concurrency — add concurrency to one Go feature the safe way: owners, bounds, cancellation, race detector.
- react-patterns — build one React feature: components, hooks, state, and data fetching.
- vue-patterns — build one Vue feature: single-file components, Composition API, composables, and state.
- wordpress-setup — set up one WordPress feature: content model, templates, hooks, theme versus plugin.
- laravel-setup — set up one Laravel feature: routes, controller, service, models, and migration.
- laravel-queues — add one Laravel queue job: retry policy, idempotency, visible failures.
- react-native-setup — build one React Native screen: navigation, state, data fetching, offline.
- flutter-setup — build one Flutter screen: widgets, state, navigation, and data fetching.
- rust-services — build one Rust service: modules, handlers, error shape, graceful shutdown.
- go-cli — build one Go command-line tool: commands, flags, exit codes, and output.

**Quality**

- code-review — review a change before merge, with a verdict.
- tdd — build one behaviour test-first: failing test, minimal code to green, refactor.
- unit-test — write unit tests for one module: behaviour, edges, tests that can fail.
- integration-test — test across module boundaries: service, repository, and route together.
- e2e-test — test one user journey end to end: seeded data, stable selectors, no flaky waits.
- contract-test — test an API against its written contract: shape, errors, breaking changes.
- smoke-check — smoke-check a change or a deploy: health, main pages, login, no console errors.
- security-review — review one change for security: auth, inputs, secrets, dependencies, leakage.
- performance-review — review one change against its performance budget, with measurements.
- bug-fix — fix one bug: reproduce, root cause, minimal fix, regression test.
- refactor — refactor one module safely: tests green before, small steps, tests green after.
- build-fix — fix a broken build or CI run: read the failure, fix the cause, verify green.
- root-cause — find the root cause of a recurring failure, fix it there, and guard against its return.

**Ship**

- release — prepare a release: checklist, changelog, PR description, version bump.

### Agents — grouped by tier

**Directors**

- producer — turns goals into briefs, milestones, tasks, and status.
- technical-director — owns the spec, architecture, and technical risk.
- quality-director — owns the quality gate: tests, reviews, evals, and the shippable-or-not verdict.

**Leads**

- frontend-lead — owns frontend architecture, the component system, and UI quality.
- backend-lead — owns API and service boundaries, module architecture, and backend quality.
- data-lead — owns the data model, data integrity, migrations, and query performance.
- qa-lead — owns test strategy, the coverage gate, and the QA crew's work.
- security-lead — owns auth, secrets, secure-by-default review, and PeakShield policy.
- nextjs-specialist — stack lead for Next.js: App Router structure, rendering and caching decisions.
- node-specialist — stack lead for Node: service architecture, runtime choices, module layout.
- python-specialist — stack lead for Python: framework choice, service architecture, layout.
- go-specialist — stack lead for Go: service architecture, module layout, standard-library-first choices.
- react-vue-specialist — stack lead for React and Vue: framework choice per feature, component structure, state shape.
- wordpress-specialist — stack lead for WordPress: content model, theme versus plugin, hooks and filters.
- php-laravel-specialist — stack lead for PHP and Laravel: framework choice, service structure, data layer.
- react-native-specialist — stack lead for React Native: navigation, screens, native modules, offline.
- flutter-specialist — stack lead for Flutter: widget structure, state management, platform channels.
- rust-specialist — stack lead for Rust: service and binary structure, ownership and concurrency.

**Specialists**

- frontend-developer — builds pages, components, forms, and state.
- backend-developer — builds API routes, services, and database access.
- ui-engineer — builds reusable components and design-system pieces.
- form-engineer — builds accessible forms.
- api-developer — builds non-CRUD API endpoints with their own contract.
- auth-engineer — builds session-cookie authentication.
- database-engineer — builds schema changes, indexes, and migrations.
- code-reviewer — reviews changes for correctness, security basics, readability, and test coverage.
- test-engineer — writes unit and integration tests, test-first, tests that can fail.
- e2e-engineer — writes end-to-end tests: seeded data, stable selectors, flaky-test triage.
- qa-tester — tests by hand: exploratory testing, reproduction steps, acceptance checks.
- refactor-engineer — refactors safely: behaviour-preserving, small steps, tests green throughout.
- performance-engineer — owns budgets, profiling, and query and render performance.
- debugger — finds root causes: reproduce first, narrow the cause, fix the cause.
- build-fixer — fixes broken builds and CI: read the failure, fix the cause, verify green.
- eval-engineer — owns golden runs and evals: writes them, runs them, records cost.
- nextjs-rsc-specialist — decides the Server Components / client components split.
- nextjs-testing-specialist — tests Next.js pages and route handlers, states and accessibility included.
- node-express-specialist — builds Express / Nest routers, middleware, validation, and queue wiring.
- node-testing-specialist — tests Node services: services, routes, repositories, queue jobs.
- python-fastapi-specialist — builds FastAPI routers, Pydantic models, and dependencies.
- python-django-specialist — builds Django apps, models, migrations, views, and the admin.
- go-services-specialist — builds Go HTTP layers: handlers, middleware, shutdown, logging.
- go-cli-specialist — builds Go command-line tools: commands, flags, exit codes.
- react-vue-framework-specialist — decides the React or Vue pattern for one feature: hooks or Composition API, props, reactivity.
- react-vue-testing-specialist — tests React and Vue screens: components, interactions, state.
- react-vue-deploy-specialist — ships React and Vue apps: production build, hosting, cache headers, live check.
- wordpress-theme-specialist — builds WordPress themes and plugins: templates, post types, blocks, hooks.
- wordpress-testing-specialist — tests WordPress sites: templates, plugin hooks, content model, realistic content.
- wordpress-deploy-specialist — ships WordPress sites: staging, updates, backups, live check.
- laravel-framework-specialist — builds Laravel features: routes, Eloquent, services, queue jobs.
- php-laravel-testing-specialist — tests PHP and Laravel services: services, routes, queue jobs, query counts.
- php-laravel-deploy-specialist — ships PHP and Laravel services: migrations, workers, caches, live check.
- react-native-framework-specialist — builds React Native screens: navigation, lists, forms, offline, native modules.
- react-native-testing-specialist — tests React Native apps: screens, navigation, offline, interactions.
- react-native-deploy-specialist — ships React Native apps: store builds, staged rollouts, device check.
- flutter-framework-specialist — builds Flutter screens: widgets, state, navigation, platform channels.
- flutter-testing-specialist — tests Flutter apps: widget tests, integration tests, golden tests.
- flutter-deploy-specialist — ships Flutter apps: store builds, signing, staged rollouts, device check.
- rust-systems-specialist — builds Rust features: modules, async, channels, error shape.
- rust-testing-specialist — tests Rust services: unit, integration, property, and concurrency tests.
- rust-deploy-specialist — ships Rust services: release build, binary, service unit, live check.
- nextjs-deploy-specialist — ships Next.js apps: production build, hosting, caching and revalidation, live check.
- node-deploy-specialist — ships Node services: production install, process management, health, workers.
- python-deploy-specialist — ships Python services: pinned install, migrations, workers, health, live check.
- go-deploy-specialist — ships Go services: release build, binary, service unit, live check.

### Rules — always on

- coding-standards — naming, structure, and module boundaries.
- test-standards — what must be tested before a change counts as done.
- security-baseline — secrets, auth, input handling, and dependencies.
- git-workflow — branches, commits, and no force-push to main.
- frontend-code — page, component, and form conventions.
- api-code — contract-first routes, thin handlers, shared error shape.
- database-code — schema, migration, and query conventions.
- typescript-standards — strict mode, erasable TypeScript under type stripping, no unreasoned `any`.
- python-standards — type hints, isolated environments, pinned dependencies, no bare except.
- go-standards — gofmt, standard library first, errors as values, race detector in tests.
- php-standards — strict types, formatter and linter, Composer discipline, thin controllers, validated boundaries.
- rust-standards — formatter and linter, ownership decided, errors with context, no unwrap in production, fenced unsafe.
- cache-code — what may be cached, named TTLs, invalidation on change, never per-user data in a shared cache.
- queue-code — idempotent jobs, named retry and backoff, dead-letter queue, no logic hidden in queue config.
- e2e-standards — end-to-end tests cover user journeys only, seeded data, flaky tests quarantined the same day.
- eval-standards — every skill needs a golden run, cost recorded, a skill that loses twice is deleted or rewritten.
- prototype-code — prototypes labelled and isolated, never imported by production code, conversion means rewriting.
- secrets-handling — secrets in env only, never in code, logs, or tests; rotation planned; leaks rotated at once.
- privacy-baseline — collect as little as possible, no personal data in logs, analytics, or memory, deletion on request.
- module-structure — route, service, repository, schema, test per module; layers in order, no cross-module internals.
- naming — names say what things are, no abbreviations a new reader must guess, files named by job.
- pr-standards — one job per pull request, description explains why, tests green before review.
- release-standards — changelog per release, semantic versioning, rollback plan before deploy, no release on a red shield scan.
- env-and-secrets — `.env.example` always complete, real values never committed, config validated at startup.
- error-handling — errors carry context, user-facing messages never leak internals, every failure path tested.
- observability — structured logs, request ids, honest health endpoints, metrics that answer real questions.
- logging-standards — levels used correctly, no secrets or personal data in logs, readable lines, no spam.
- performance-budget — budgets named per surface, measured in CI, a broken budget is a blocking finding.
- seo-baseline — metadata per page, canonical URLs, sitemap kept current, no index on internal pages.
- documentation — README stays true, docs change with code, examples run, no dead links.
- accessibility-baseline — semantic HTML, labels on inputs, keyboard access, contrast, checked during the build.
- admin-and-config — every site-facing setting changeable from admin without a redeploy, config validated at startup.
- ai-code — AI output reviewed like human code, LLM features have prompts, evals, and guardrails, no training on user data without consent.
- memory-etiquette — memory holds decisions and preferences, never secrets, credentials, or personal data, and never leaves the user's machine.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "I'll list the skills from memory." | Memory drifts from the roster; a skill listed that does not exist sends the user down a dead end. |
| "The user just wants a summary, the roster can be approximate." | An approximate roster is a wrong map — the next step it recommends may not exist. |
| "I don't need to ask their stage." | The right next step depends on where they are; without it, the recommendation is a guess. |
| "I'll add the new skill I think should exist." | Invented entries promise work the studio cannot do yet. |

## Red flags

- A skill, agent, or rule is listed that is not in core/.
- The roster is a wall of names with no grouping by job.
- The recommended next step names no skill, or names one that does not fit the user's stage.
- A gap in the studio is glossed over instead of named.
- The user leaves not knowing what to do next.

## Golden run

- **Input:** a first-time user asks, "What can this studio do?"
- **Expected output:** the 47 skills, 64 agents, and 34 rules grouped by job exactly as listed, plus one next step: run start.
- **Pass criteria:** every name matches core/, the next step names one skill, and nothing is invented.
- **Cost:** low — a single read of the roster and one recommendation.

## Done means

- [ ] The user has seen all 47 skills, grouped by job, with no missing or invented entries.
- [ ] The user has seen all 64 agents and all 34 rules by name.
- [ ] The recommended next step names one skill and matches the user's current stage.
- [ ] Anything the studio does not cover was named as missing, not glossed over.
