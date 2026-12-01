# Workflows

The studio runs one loop — brief to shipped — and each skill owns one step
of it. The full catalogue will grow to 320 skills in 18 families in the
Grand Plan v6; Phase 3 brings it to 26, and the shape never changes: one
job, numbered steps, explicit inputs and outputs, a done-checklist at the
end — plus the v6 anatomy every skill now carries: `invoked-by`, a `cost`
tier, a skip-excuses table, red flags, and a golden run.

## The loop

```text
/start  ->  /spec-writer  ->  /crud-module + /build-page  ->  /code-review  ->  /release
```

| Skill | Agent | What it does | Done means |
| --- | --- | --- | --- |
| `start` | producer | Asks the goal, stack and constraints, then sets up the project brief | A goal the producer understands, with stack and constraints recorded |
| `project-brief` | producer | Turns the goal into a written brief: milestones and a task list | A brief anyone on the team could pick up cold |
| `spec-writer` | technical-director | Turns the brief into a spec: data model, API contract, tasks, risks | A spec the developers can build from without asking questions |
| `crud-module` | backend-developer | Builds one CRUD module: route, service, repository, schema and test | The module works end to end, with a passing test |
| `build-page` | frontend-developer | Builds one page from the spec: layout, components, state and checks | The page renders, handles its states, and matches the spec |
| `code-review` | code-reviewer | Reviews a change before merge: correctness, security basics, readability, tests | A verdict — approve, or required fixes listed by severity |
| `release` | producer | Prepares the changelog, version, deploy checklist and notes | A release anyone could deploy and roll back |
| `studio-help` | — | Lists the studio's agents, skills and rules, grouped by job | You know which skill to run next |

## Phase 2 — the build families

Phase 2 adds the frontend, backend and data families. The loop stays the
same; these skills fill in the build step with more depth.

| Skill | Agent | What it does | Done means |
| --- | --- | --- | --- |
| `schema-design` | data-lead | Designs the data model for one feature: entities, fields, relations, indexes, what not to store | A written design the data lead reviewed, before any table exists |
| `migration` | database-engineer | Writes one safe forward-only migration, tested on a copy first | One change, rollback note written, copy-tested, reviewed |
| `build-api` | api-developer | Builds one contract-first non-CRUD endpoint: contract, schema, service, route, test | The endpoint matches its contract exactly, error cases included |
| `auth-setup` | auth-engineer | Adds session-cookie auth: login, logout, hashed passwords, protected routes | Login works and unauthenticated access is denied — both tested |
| `crud-module` | backend-developer | Builds one CRUD module: route, service, repository, schema and test | The module works end to end, with a passing test |
| `file-upload` | backend-developer | Adds one file upload: limits, content-type check, safe storage | Bad files are rejected and nothing bad is stored |
| `queue-setup` | backend-developer | Adds one background job: definition, retry policy, visible failures | The job runs, retries sanely, and a failure is seen |
| `build-component` | ui-engineer | Builds one reusable component: props, states, tests, usage note | The component works the first time a page uses it |
| `build-form` | form-engineer | Builds one accessible form: labels, field errors, both validation layers | A failed submit keeps its input; the form works by keyboard |
| `state-setup` | frontend-developer | Sets up state for one feature: server state cached, client state local | No server data duplicated in local state; failures roll back |
| `responsive-fix` | frontend-developer | Fixes one layout break at its cause, verified at three widths | No overflow, clipping or overlap at mobile, tablet or desktop |
| `build-page` | frontend-developer | Builds one page from the spec: layout, components, state and checks | The page renders, handles its states, and matches the spec |

The leads own the plan for each family: `frontend-lead` for the UI,
`backend-lead` for the API and modules, `data-lead` for the model and
migrations. Specialists build one piece at a time and hand each piece to
`code-review` before the next starts.

## Phase 3 — the stacks

Phase 3 adds one lead and two specialists per stack, per-stack skills,
and a stack doc each for Next.js, Node, Python and Go. The loop stays the
same; these skills make the build step stack-aware instead of generic.

| Skill | Agent | What it does | Done means |
| --- | --- | --- | --- |
| `nextjs-app-router` | nextjs-specialist | Builds one App Router route or page group: layout, states, metadata, caching choice | The route renders with its states, its metadata, and a written caching decision |
| `nextjs-testing` | nextjs-testing-specialist | Tests one Next.js page or route handler: states, contract, accessibility | Every state is seen in a passing test; accessibility is asserted, not eyeballed |
| `node-api-patterns` | node-specialist | Sets up the patterns for one Node API service: layout, router, error shape, health | Every endpoint built afterwards follows the same patterns |
| `node-queues` | node-express-specialist | Adds one BullMQ job: retry policy, idempotency, visible failures | A double run changes nothing the second time; a give-up is seen |
| `fastapi-setup` | python-fastapi-specialist | Sets up one FastAPI service: layout, schemas, dependencies, health | Requests are validated by Pydantic; tests use the test client |
| `django-orm` | python-django-specialist | Builds one Django feature with the ORM: models, migration, fast queries | No N+1 on list views, proven by a query-count test |
| `go-services` | go-services-specialist | Builds one Go HTTP service, standard-library-first: handlers, middleware, shutdown | The server starts from config, answers health, and drains on shutdown |
| `go-concurrency` | go-specialist | Adds concurrency to one Go feature: owners, bounds, cancellation | Every goroutine has an owner and an end; the race detector is green |

The stack docs live in `core/stacks/`: `nextjs.md`, `node.md`,
`python.md`, `go.md`. Each one says when to use the stack, its
conventions, and its pitfalls — the skills are the step-by-step work,
the doc is the shared judgement. The language rules
(`typescript-standards`, `python-standards`, `go-standards`) are always
on alongside them.

## Coordination flow

Work flows down the chain and results flow back up:

```text
producer -> technical-director -> developers -> code-reviewer -> release
```

The producer owns the brief, the technical director owns the spec, the
developers own the build, the code reviewer owns the quality gate, and
the release skill prepares the ship. No agent talks to everyone; each tier has one job,
so a broken step is easy to find.

## Working rules

- **One module at a time.** A module is route + service + repository +
  schema + test. Finish one before starting the next.
- **Show drafts.** Share the brief or spec before a long build; do not
  surprise the user with a finished artefact they never saw coming.
- **Ask before writing.** Confirm the goal, stack and constraints first.
- **No commits without instruction.** Never commit, push or deploy unless
  the user explicitly asks for it.
- **Tests before done.** Nothing counts as done without its test, per the
  test-standards rule.
- **Never commit secrets.** The hook blocks the write; keep secrets in
  environment variables.

## What comes next

Phase 2 added the build-frontend, build-backend and data families, and
Phase 3 added the stacks: 4 stack leads, 8 stack specialists, 8
per-stack skills, 4 stack docs, and the 3 language rules. Next comes the
quality system (all 32 rules, the hook engine to 24 checks), then
commands, memory, Shield and the rest of the Grand Plan v6. Each new
skill follows the same shape — see `CONTRIBUTING.md` for the rules on
adding one.
