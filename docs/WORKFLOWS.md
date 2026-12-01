# Workflows

The studio runs one loop — brief to shipped — and each skill owns one step
of it. The full catalogue will grow to 320 skills in 18 families in the
Grand Plan v6; Phase 3 brings it to 26, Phase 4 to 38, the Phase 3
remainder to 47, Phase 6 to 55, and the shape never changes: one
job, numbered steps, explicit inputs and outputs, a done-checklist at the
end — plus the v6 anatomy every skill now carries: `invoked-by`, a `cost`
tier, a skip-excuses table, red flags, and a golden run.

## The loop

```text
/start  ->  /brief  ->  /spec  ->  /crud + /page  ->  /tdd  ->  /review  ->  /release
```

Commands are the front door: each one chains named agents and skills into
one run and prints what "done" looks like at the end. The table below shows
the loop as skills; the commands that drive it are `/start`, `/brief`,
`/spec`, `/crud`, `/page`, `/tdd`, `/review` and `/release` — the full list
of 110 commands lives in [docs/COMMANDS.md](COMMANDS.md).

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

## Phase 4 — the quality system

Phase 4 adds the quality layer: test-first and review skills, the
quality crew, all 32 rules, and the hook engine grown to 24 checks.
The loop stays the same; these skills make the review step real
instead of a checkbox.

| Skill | Agent | What it does | Done means |
| --- | --- | --- | --- |
| `tdd` | test-engineer | Builds one behaviour test-first: failing test, minimal code to green, refactor | The test failed before the code and passes after, nothing else broke |
| `unit-test` | test-engineer | Writes unit tests for one module: behaviour, edges, tests that can fail | Every behaviour has a test that fails when the code is deleted |
| `integration-test` | test-engineer | Tests across module boundaries with a real test database | Service, repository, and route proven together |
| `e2e-test` | e2e-engineer | Tests one user journey end to end: seeded data, stable selectors | The journey passes from first click to final confirmation |
| `contract-test` | test-engineer | Tests an API against its written contract: shape, errors, breaking changes | A contract break is caught before it ships |
| `smoke-check` | qa-tester | Smoke-checks a change or a deploy: health, main pages, login | The main paths work and the console is clean |
| `security-review` | security-lead | Reviews one change for security: auth, inputs, secrets, dependencies, leakage | Zero blocking findings, or a BLOCKED verdict with concrete fixes |
| `performance-review` | performance-engineer | Reviews one change against its performance budget, with measurements | Within budget, or over budget with a fix and a date |
| `bug-fix` | debugger | Fixes one bug: reproduce, root cause, minimal fix, regression test | The original report is resolved and cannot return silently |
| `refactor` | refactor-engineer | Refactors one module safely: tests green before, small steps, tests green after | Behaviour unchanged, tests green throughout |
| `build-fix` | build-fixer | Fixes a broken build or CI run: read the failure, fix the cause, verify green | CI is green again and the fix is minimal |
| `root-cause` | debugger | Finds the root cause of a recurring failure and guards against its return | The cause is fixed, not the symptom, with a guard in place |

The quality crew is the quality-director (the final shippable-or-not
call), the qa-lead (test strategy and the coverage gate), the
security-lead (auth, secrets, PeakShield policy), and the specialists
above. The hook (`core/hooks/studio-check.py`, 24 checks) blocks
secrets, forbidden patterns, hand-edited generated files, and secrets
in memory files, and warns about module-boundary breaks, missing
tests, oversized files, unpinned dependencies, and missing
`.env.example` entries. PeakShield (`scripts/peak_shield.py`) scans
the studio itself — see [SHIELD.md](SHIELD.md) — and the eval harness
(`scripts/run_evals.py`) proves every skill's golden run is present —
see [EVALS.md](EVALS.md).

## Coordination flow

Work flows down the chain and results flow back up:

```text
producer -> technical-director -> developers -> code-reviewer -> quality-director -> release
```

The producer owns the brief, the technical director owns the spec, the
developers own the build, the code reviewer owns the quality gate, the
quality-director owns the final shippable-or-not call, and the release
skill prepares the ship. No agent talks to everyone; each tier has one job,
so a broken step is easy to find.

## Phase 5 — commands, the front door

Phase 5 adds 110 slash commands in 7 groups. A command is one file in
`core/commands/` that chains named agents and skills into one run. Every
command documents its chain, its cost tier, its model tier, and what
"done" prints at the end — no silent runs.

| Command group | Commands | What it does | Done means |
| --- | --- | --- | --- |
| Start + plan (14) | `/start` `/help` `/brief` `/brainstorm` `/spec` `/plan` `/estimate` `/tasks` `/sprint` `/status` `/roadmap` `/research` `/compare` `/scope` | Turns a goal into a brief, a spec and a plan | A brief and spec the developers can build from without asking questions |
| Build (24) | `/build` `/page` `/component` `/api` `/crud` `/module` `/auth` `/form` `/schema` `/migration` `/seed` `/mobile` `/ai-feature` `/integrate` + 10 stack commands | Builds one feature, page, module or endpoint from its spec section | The feature matches its spec section, tests pass, handed to review |
| Quality (20) | `/tdd` `/test` `/e2e` `/review` `/security-review` `/perf` `/a11y` `/smoke` `/fix` `/debug` `/refactor` `/verify` `/contract` `/integration` `/coverage` `/lint` `/typecheck` `/regression` `/flaky` `/golden` | Proves the work: tests, reviews, budgets and golden runs | A verdict — pass, or the exact failure named |
| Security (10) | `/shield` `/threat` `/secrets` `/deps` `/pentest-prep` `/compliance` `/audit` `/privacy` `/license` `/hardening` | Scans, models and audits trust: secrets, dependencies, threats | Zero blocking findings, or a BLOCKED verdict with concrete fixes |
| Ship (16) | `/docker` `/ci` `/deploy` `/checklist` `/release` `/changelog` `/rollback` `/health` `/monitor` `/incident` `/version` `/tag` `/publish` `/backup` `/restore` `/postmortem` | Ships a reviewed change and keeps it healthy afterwards | Deployed, proven live, recorded in the release, rollback ready |
| Memory + docs (12) | `/remember` `/recall` `/instincts` `/summary` `/context` `/readme` `/docs` `/api-docs` `/handover` `/adr` `/onboarding` `/faq` | Records what the studio knows and writes what readers need | Facts recorded, docs true, examples runnable |
| Team (14) | `/team-frontend` `/team-backend` `/team-fullstack` `/team-qa` `/team-devops` `/team-mobile` `/team-review` `/team-ai` `/team-data` `/team-release` `/team-security` `/team-docs` `/team-design` `/team-oncall` | Runs a whole crew for one job, with one owner per side | The crew finished, tests pass, handed to review |

Three commands are honest front doors for systems that do not exist yet:
`/context` fronts the Context Engine (Phase 8); `/research` fronts the
Research system (Phase 8); `/docker` and `/ci` front container and
pipeline skills that do not exist yet and verify by hand until they do.
`/remember`, `/recall` and `/instincts` used to front Peak Memory the
same way — since Phase 6 they are wired: their chains point at the
memory crew (`memory-keeper`, `instinct-reviewer`) and the memory skills,
and their `Requires` notes are gone.

## Phase 6 — Peak Memory, the studio learns

Phase 6 adds memory: the studio reads what it already knows before it
plans, and writes what happened at the end of every session. All plain
files in the user's own project (`.devpeak/memory/`), never a hosted
backend — see [MEMORY.md](MEMORY.md) for the full guide.

| Skill | Agent | What it does | Done means |
| --- | --- | --- | --- |
| `memory-search` | memory-keeper | Searches sessions, facts, and approved instincts before planning, ranked, each hit cited | The plan is built on what is already known, and an instinct it would break is raised first |
| `remember` | memory-keeper | Records one durable fact with its reason and date in `facts.md` | The fact is in `facts.md`, with reason and date, found by search |
| `session-summary` | memory-keeper | Writes the end-of-session summary from the log: goal, decisions, files, tests, risks | Every file listed was changed, every test listed ran |
| `session-handover` | memory-keeper | Writes the pick-up note: state, next steps, waiting decisions | A stranger could pick up the work without asking a question |
| `project-memory` | memory-keeper | Keeps `facts.md` true: adds, corrects with a history note, deletes in the same conversation a fact is found wrong | No duplicates, no contradictions, no entry without a reason or date |
| `instinct-create` | memory-keeper | Proposes one testable rule from a repeated correction, into `pending/` | The rule is one sentence, evidenced, pending only |
| `instinct-review` | instinct-reviewer | Checks each proposal and records the user's approve, edit, or reject | Each instinct got its own decision; approved files match their statuses |
| `instinct-prune` | instinct-reviewer | Reviews approved instincts on a schedule and proposes removals | Only live, evidenced, non-duplicated rules remain approved |

The instinct lifecycle has no shortcuts: correction → proposed in
`pending/` → the user approves, edits, or rejects → `approved/` (a live
rule) or `rejected/` (kept, with its reason). The hook blocks secrets in
memory files, and `scripts/peak_memory.py` refuses them too.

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

Phase 2 added the build-frontend, build-backend and data families,
Phase 3 added the stacks: 4 stack leads, 8 stack specialists, 8
per-stack skills, 4 stack docs, and the 3 language rules. Phase 4
added the quality system: 11 quality agents, 12 quality skills, all
32 rules, the hook engine to 24 checks, PeakShield, and the eval
harness. The Phase 3 remainder then finished all 10 stacks: 28 more
agents (the 6 remaining stacks at 4 roles each, plus the 4 missing
deploy specialists), 9 more skills, the php-standards and
rust-standards rules (34 rules total, two over the plan's 32), and 6
more stack docs. Phase 5 then added commands: 110 slash commands in 7
groups, each one file in `core/commands/` chaining named agents and
skills, with the validator and eval harness extended to cover them, the
command index and quick reference generated by sync, and the studio-help
roster listing every command. Phase 6 then added Peak Memory: 8 memory
skills, the memory-keeper and instinct-reviewer agents, 6 memory
templates, `scripts/peak_memory.py`, and the `/remember` `/recall`
`/instincts` `/summary` commands wired to them. Next comes PeakShield
full (Phase 7), and the rest of the Grand Plan v6. Each new skill follows
the same shape — see
`CONTRIBUTING.md` for the rules on adding one, and the "Adding a command"
section there for commands.
