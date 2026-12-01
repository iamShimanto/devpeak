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

**Quality**

- code-review — review a change before merge, with a verdict.

**Ship**

- release — prepare a release: checklist, changelog, PR description, version bump.

### Agents — grouped by tier

**Directors**

- producer — turns goals into briefs, milestones, tasks, and status.
- technical-director — owns the spec, architecture, and technical risk.

**Leads**

- frontend-lead — owns frontend architecture, the component system, and UI quality.
- backend-lead — owns API and service boundaries, module architecture, and backend quality.
- data-lead — owns the data model, data integrity, migrations, and query performance.
- nextjs-specialist — stack lead for Next.js: App Router structure, rendering and caching decisions.
- node-specialist — stack lead for Node: service architecture, runtime choices, module layout.
- python-specialist — stack lead for Python: framework choice, service architecture, layout.
- go-specialist — stack lead for Go: service architecture, module layout, standard-library-first choices.

**Specialists**

- frontend-developer — builds pages, components, forms, and state.
- backend-developer — builds API routes, services, and database access.
- ui-engineer — builds reusable components and design-system pieces.
- form-engineer — builds accessible forms.
- api-developer — builds non-CRUD API endpoints with their own contract.
- auth-engineer — builds session-cookie authentication.
- database-engineer — builds schema changes, indexes, and migrations.
- code-reviewer — reviews changes for correctness, security basics, readability, and test coverage.
- nextjs-rsc-specialist — decides the Server Components / client components split.
- nextjs-testing-specialist — tests Next.js pages and route handlers, states and accessibility included.
- node-express-specialist — builds Express / Nest routers, middleware, validation, and queue wiring.
- node-testing-specialist — tests Node services: services, routes, repositories, queue jobs.
- python-fastapi-specialist — builds FastAPI routers, Pydantic models, and dependencies.
- python-django-specialist — builds Django apps, models, migrations, views, and the admin.
- go-services-specialist — builds Go HTTP layers: handlers, middleware, shutdown, logging.
- go-cli-specialist — builds Go command-line tools: commands, flags, exit codes.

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
- **Expected output:** the 26 skills, 25 agents, and 10 rules grouped by job exactly as listed, plus one next step: run start.
- **Pass criteria:** every name matches core/, the next step names one skill, and nothing is invented.
- **Cost:** low — a single read of the roster and one recommendation.

## Done means

- [ ] The user has seen all 26 skills, grouped by job, with no missing or invented entries.
- [ ] The user has seen all 25 agents and all 10 rules by name.
- [ ] The recommended next step names one skill and matches the user's current stage.
- [ ] Anything the studio does not cover was named as missing, not glossed over.
