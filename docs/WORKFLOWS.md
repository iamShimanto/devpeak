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

Two commands are still honest front doors for systems that do not
exist yet: `/docker` and `/ci` front container and pipeline skills
that do not exist yet and verify by hand until they do. `/context`
and `/research` used to front the Context Engine and the Research
system the same way — since Phase 8 they are wired: `/context`
chains the context crew (`context-engineer`) and the context skills,
`/research` chains the research crew (`research-lead`, `researcher`)
and the research skills, and their `Requires` notes are gone.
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

## Phase 7 — PeakShield full, the studio scans itself

PeakShield scans the studio — agents, skills, commands, hooks, configs,
workflows — and, with `--project <path>`, a user's project the same way.
A red Shield result blocks the tag: `/release` runs the gate first, the
release-standards rule states the gate, and CI runs the full Shield
suite on every tag. See [SHIELD.md](SHIELD.md) for the full guide.

| Skill | Agent | What it does | Done means |
| --- | --- | --- | --- |
| `shield-scan` | shield-engineer | Runs the scanner over the studio or a user project, triages every finding | Every finding is fixed or a written, dated, owned exception; re-scan clean |
| `threat-model` | security-auditor | Models threats: assets, actors, entry points, mitigations, accepted risk | Every entry point has a mitigation or an accepted risk with an owner |
| `auth-audit` | security-auditor | Audits auth and authorisation: every route's check, sessions, roles, failures | Every route's check is named; every failure is logged, not leaked |
| `secrets-audit` | secrets-engineer | Sweeps code, logs, tests, config, and history for secrets | Every find has a rotation plan; no value is ever written down |
| `dependency-audit` | dependency-auditor | Audits vulnerable, unpinned, and unused packages | Every package has a fix and a date |
| `pentest-prep` | pentest-engineer | Prepares a penetration test: scope, accounts, data rules, findings process | The scope is written, the accounts exist, the data rules are agreed |
| `compliance-check` | compliance-engineer | Checks each applicable rule with evidence | Every rule has evidence or a gap with a fix and an owner |
| `incident-plan` | security-director | Writes the incident response plan before an incident | Severities, detection, containment, recovery, and review are written |
| `permission-audit` | security-auditor | Audits permissions end to end: workflows, plugins, MCP scopes, file modes | No permission is broader than the job that needs it |
| `mcp-audit` | shield-engineer | Audits MCP server configs: what each server can do, reach, and hold | Every server's reach and secrets are named |
| `prompt-injection-review` | security-auditor | Reviews agent, skill, and command files for prompt-injection surface | No hidden instruction, no untrusted content treated as instruction |
| `supply-chain-audit` | dependency-auditor | Audits the supply chain: lockfiles, package sources, provenance, build integrity | The lockfile matches the install; every source is named |
| `licence-audit` | compliance-engineer | Audits licences: dependencies, the project's own licence, content | Every licence is named; nothing unlicensed ships |
| `privacy-audit` | compliance-engineer | Audits personal data handling: collection, flow, storage, retention, deletion | Every personal-data flow is traced end to end |
| `input-validation-audit` | security-auditor | Audits input validation at every boundary | Every boundary rejects injection, traversal, and oversized input |
| `session-audit` | secrets-engineer | Audits sessions, cookies, and tokens: expiry, rotation, fixation, storage, logout | Sessions expire, rotate, and end cleanly on logout |
| `encryption-audit` | security-auditor | Audits encryption: in transit, at rest, key management, algorithms | Sensitive data is encrypted in transit and at rest, with keys managed |
| `incident-response` | security-director | Runs the incident response when an incident happens | Service restored, cause found, lessons recorded with owners |

The skill is the workflow; the scanner is the tool. `shield-scan` runs
`scripts/peak_shield.py` and acts on the result — a change to what is
scanned belongs in the scanner, a change to what happens after a
finding belongs in the skill. Provenance (`core/shield/PROVENANCE.md`)
is checked before a skill is installed, not only after.

## Phase 8 — Context Engine + Research, load less, check first

Phase 8 adds the Context Engine and the Research system. The Context
Engine is the token discipline: descriptions first (roughly 40–60
tokens), full skills only on a match, files summarised into packs
instead of pasted whole, decisions/contracts/test results pinned,
exploration filed and retrieved on demand, and every golden run
recording the context it used — see
[CONTEXT-ENGINE.md](CONTEXT-ENGINE.md). The Research system is the
evidence discipline: research first, code second; the Plan stage must
cite current official docs, version-checked at build time, before
implementation starts — see [RESEARCH.md](RESEARCH.md).

| Skill | Agent | What it does | Done means |
| --- | --- | --- | --- |
| `research-first` | research-lead | Decides what the plan must check before the spec cites it, writes the research brief, assembles the citation pack | The brief lists every unfamiliar item with a question, and the pack holds its citations |
| `docs-check` | researcher | Checks the current official docs for one item, version-checked at build time | The spec may cite what was checked, and the docs' silence is recorded as a gap |
| `compare-options` | researcher | Compares two or more options on the same criteria, agreed before scoring | The decision names the criteria, the scores, and the reversal cost |
| `source-verify` | researcher | Verifies one claim against its source, word for word where it matters | The claim is marked verified or unverified with its source |
| `api-explore` | researcher | Explores one unfamiliar API — endpoints, auth, errors, limits, pagination — from the official docs | The contract the build may rely on is written from the docs, not memory |
| `benchmark-scan` | researcher | Scans published benchmarks for one option — what was measured, on what, by whom | A number is reported with its conditions, never bare |
| `changelog-scan` | researcher | Reads the release notes between the version in use and the target | Every breaking change and deprecation the upgrade must handle is listed |
| `license-check` | researcher | Compares the licences of candidate libraries before one is adopted, from each project's own licence text | The comparison names what each licence allows, forbids, and requires |
| `dependency-scan` | researcher | Checks what a candidate package really pulls in before adoption | Every transitive dependency the new package brings is named |
| `pattern-scan` | researcher | Finds the idiomatic shape for the job in the official docs and the project's examples | The spec names the pattern and its source |
| `upgrade-scan` | researcher | Maps the path from the version in use to the version the spec needs | Every breaking change that affects the spec is named, with its migration step |
| `docs-gap` | researcher | Records what the official docs do not answer as open questions with owners and dates | A gap is a record with an owner and a date, never a guess in the spec |
| `example-scan` | researcher | Vets official examples — each must run against the cited version | A vetted example is one that ran, not one that looked right |
| `cost-scan` | researcher | Prices the option: licence, compute, storage, the cost of leaving | The cost is a number with a source, not a feeling |
| `compatibility-scan` | researcher | Checks a candidate against the project's stack, versions, and platforms | The matrix says which pairs work, with the versions named |
| `evidence-pack` | researcher | Assembles the citation pack for a spec's claims — source URL, version, date checked, verifying skill | A claim enters the pack only with all three parts |

| Skill | Agent | What it does | Done means |
| --- | --- | --- | --- |
| `context-pack` | context-engineer | Builds a context-pack for a run: pins, summaries, filed items, left out, history | The pack builds inside its budget and every item names its source |
| `context-prune` | context-engineer | Prunes a pack: drops exploration, keeps pinned | Pinned items are intact after the prune, checked, not assumed |
| `context-measure` | context-engineer | Measures the context a run used and records it in `metrics/runs.jsonl` | The run's context is a number, visible in CI |
| `context-pin` | context-engineer | Decides what stays pinned in a run — decisions, contracts, test results | The pin list is short and each item has a source |
| `context-retrieve` | context-engineer | Fetches one filed item on demand | One item retrieved, never the whole filing cabinet |

The research-first gate is a refusal, not a warning: a spec whose
unfamiliar items lack a citation (source URL + version + date checked)
is refused, and a citation older than 90 days is stale. The gate runs
in `/spec` and `/plan`, and `scripts/peak_research.py gate` runs it on
a spec file directly. A prune that removes a pinned item is a bug, not
a prune: `scripts/peak_context.py` checks the pinned list before and
after, and refuses a prune that moved one.

## Phase 9 — Ship and operate, gates, switch, live check, record

Phase 9 adds the Ship and operate family. One deploy is a sequence,
not a moment, and the order is fixed — see
[SHIP.md](SHIP.md) for the full guide.

| Skill | Agent | What it does | Done means |
| --- | --- | --- | --- |
| `docker-setup` | docker-engineer | Writes the image definition and compose file, proves the clean build and the health proof | The image builds from a clean checkout, the container answers health, no secret is in the image |
| `ci-setup` | ci-engineer | Defines the pipeline: steps, triggers, merge block | Every step runs green locally with the same commands, and a red step blocks the merge |
| `deploy` | devops-engineer | Runs one deploy in order: build, migrations, switch, live check | The artefact matches the reviewed tag, migrations ran first, the live check passed |
| `deploy-checklist` | devops-engineer | Writes and runs the deploy checklist, a gate at each step | Every step is marked with a result and a time, or marked not applicable with a reason |
| `env-audit` | devops-engineer | Audits the environment values the target needs | Every required value is checked with evidence, and no secret lives in the repo |
| `logging-setup` | devops-engineer | Sets up structured logging: one shape, levels that mean something, secrets redacted | Every line carries time, level, service, request id, message; the redaction proof holds only the marker |
| `health-check` | monitoring-engineer | Defines the health endpoint, the probes, the three states | A dead dependency turns the answer down — proven, not assumed |
| `rollback-plan` | devops-engineer | Writes the rollback plan before the deploy | The last good version is named, every step has an owner and a proof, the decider and trigger are named |
| `kubernetes-setup` | kubernetes-engineer | Writes the manifests: deployment, service, config, probes, rollout | The manifests apply from version control, every pod becomes ready, the previous version is kept for undo |
| `monitoring-setup` | monitoring-engineer | Sets up monitoring: signals, dashboard, alert rules | Every signal has a panel and a budget line, every alert names an action and an owner |
| `backup-plan` | devops-engineer | Writes the backup plan: what is copied, how often, where it lives | Every irreplaceable data set has a copy, away from the original, with a named owner |
| `restore-runbook` | devops-engineer | Restores from a backup: safe place first, proof, then cutover | The copy was proven before the cutover, the cutover ran once with writes stopped |
| `on-call-handover` | incident-engineer | Hands over on-call duty: state, fragile areas, escalation | The incoming person read it, and confirmed alerts, dashboards, and rollback |
| `postmortem` | incident-engineer | Writes the postmortem within days, blameless | The timeline matches the logs, the cause carries evidence, every change has an owner and a date |
| `incident-comms` | incident-engineer | Runs the communication on the plan's schedule | The first message is on time, the audiences are separate, the all-clear waited for proof |
| `deploy-verification` | devops-engineer | Proves a deploy worked on the live service | The health answer names the deployed version, the change is visible, the metric is in range |
| `release-rollout` | devops-engineer | Rolls a release out in stages, on green signals | Every stage started on evidence, no stage was skipped, the readings are recorded |
| `version-tag` | devops-engineer | Tags a release version the semantic way | The bump matches the change, the gates were green before the cut, the tag is recorded |
| `secrets-rotation` | secrets-engineer | Rotates a secret safely: new value in, old value out | Every reader moved before the old value died, no value was written down anywhere |
| `cost-monitor` | cost-engineer | Watches what a service costs to run against the budget | Every overrun names its driver and its fix, with an owner and a date |
| `uptime-slo` | monitoring-engineer | Sets and watches the uptime target and its error budget | The target names its measurement and period, the budget is a number in minutes |
| `load-test` | performance-engineer | Runs a load test: traffic shape, limits, breaking point | The test ran against a copy, the breaking point names its resource, the fix has an owner |
| `disaster-recovery` | incident-engineer | Writes and rehearses the disaster recovery plan | Every disaster has a declaring signal, the order and targets are numbers, the rehearsal fixed the plan |
| `release` | producer | Prepares a release: checklist, changelog, version, rollout note, rollback note | The checklist is complete, the changelog lists every user-visible change, nothing deployed without asking |

The deploy order never changes: gates, build, migrations, switch,
live check, record. A failed live check rolls back — it never waits
to see if the errors settle. `scripts/peak_ship.py` runs the same
order locally: `deploy` installs a version into
`.devpeak/ship/releases/<version>/`, switches the `current` link,
starts the service, and proves it with a health check on 127.0.0.1;
a failed check rolls back to the previous version automatically.
`rollback` returns to the previous version and proves it the same
way. The release skill prepares; the release-rollout skill moves
the version to users — the two name each other so the line stays
visible.

## Phase 10 — Mobile + AI depth, screens with four states, answers with sources

Phase 10 adds the Mobile family and the AI and LLM family. One
screen is a sequence, and one AI feature is a sequence — see
[MOBILE.md](MOBILE.md) and [AI.md](AI.md) for the full guides.

| Skill | Agent | What it does | Done means |
| --- | --- | --- | --- |
| `mobile-screen` | react-native-specialist / flutter-specialist | Builds one screen: layout, states, data, test | All four states exist, navigation matches the map, the test passes |
| `mobile-nav` | react-native-specialist / flutter-specialist | Draws the navigation map: screens, routes, back, deep links | Every screen has a route, every route has a screen, back is named per flow |
| `mobile-state` | react-native-specialist / flutter-specialist | Decides what state lives where: local, server, persisted | Every piece of state has one owner; the draft survives a restart |
| `mobile-forms` | react-native-specialist / flutter-specialist | Builds a form the phone way: validation, keyboards, fixable errors | Every field has a rule, a keyboard, and an error that names the fix |
| `mobile-api-client` | react-native-specialist / flutter-specialist | Builds the app's API client once: auth, retry, timeout, offline queue | No screen calls the network by hand; offline writes are queued and visible |
| `offline-sync` | react-native-specialist / flutter-specialist | Makes the app work without a connection: queue, drain, conflict rule | The drain runs in order once per write; a failed write stays queued |
| `push-setup` | react-native-specialist / flutter-specialist | Sets up push end to end: permission, tokens, topics, deep links | Permission asked at the right moment; every notification opens its screen |
| `mobile-notifications` | react-native-specialist / flutter-specialist | The notifications the app schedules itself: reminders, badges, quiet hours | Every reminder cancellable; the badge counts unread things |
| `deep-links` | react-native-specialist / flutter-specialist | Wires deep and universal links | Every link lands on the right screen, or on a named fallback |
| `store-listing` | producer | Writes the store listing: real screenshots, honest copy, privacy answers | Screenshots are the real app; privacy answers match the audit |
| `app-release` | react-native-deploy-specialist / flutter-deploy-specialist | Releases to the stores: staged rollout, signals, rollback | The rollout advanced only on green signals; the rollback is named and rehearsed |
| `mobile-testing` | react-native-testing-specialist / flutter-testing-specialist | Tests the app as it will be used: unit, widget, device | Unit, widget, and device checks pass; the offline path is proven |
| `mobile-accessibility` | react-native-specialist / flutter-specialist | Makes the app usable by everyone: labels, contrast, enlarged text | The screen reader completes the flow; nothing clips at the largest size |
| `mobile-performance` | performance-engineer | Makes the app fast on a slow phone: budget, measurement, gate | The budget has numbers; the measurement ran on the slowest device |
| `mobile-theming` | react-native-specialist / flutter-specialist | Builds the theme once from tokens, dark mode included | No hard-coded colour or size remains; dark mode is readable everywhere |
| `mobile-error-states` | react-native-specialist / flutter-specialist | Designs every failure a screen can meet | Every failure mode has a plain message and a retry; crashes are reported |
| `llm-feature` | llm-engineer | Designs one LLM feature: prompt, evals, guardrails before code | The eval set is green; the endpoint sits behind the guardrails |
| `llm-endpoint` | llm-engineer | Builds the endpoint behind an LLM feature | Contract, validation both sides, timeout, telemetry — and no duplicate on timeout |
| `llm-streaming` | llm-engineer | Streams tokens to the UI as they arrive | Stop cancels the call; the final answer is validated whole |
| `llm-caching` | llm-engineer | Caches what the model already said | Repeats cost nothing; entries retire when their source changes |
| `prompt-design` | prompt-engineer | Writes a prompt that does the job every time | Role, job, rules, examples, output shape — and the evals pass |
| `prompt-versioning` | prompt-engineer | Versions every prompt like code | Every change has a reason and an eval score; the rollback works |
| `rag-setup` | rag-engineer | Sets up RAG: documents in, grounded answers out | Every question retrieves its expected source; no answer without a source |
| `rag-chunking` | rag-engineer | Splits documents into chunks a retriever can use | Chunks split at the joints, every chunk carrying file, line, heading |
| `rag-retrieval` | rag-engineer | Tunes how the RAG system finds answers | The count and ranking are tuned by the evals; below the bar, "I do not know" |
| `agent-build` | agent-engineer | Builds one agent: loop, tools, stop rules | Done, stuck, and ask-a-human all tested and observed |
| `agent-tools` | agent-engineer | Defines the tools an agent may call | Every tool has input, output, failure, and cost; the forbidden ones are named |
| `agent-handoff` | agent-engineer | Hands work between agents or to a human | The handover reads alone, with state, evidence, and the next step |
| `eval-set` | eval-engineer | Writes the eval set that proves a feature | Ordinary, edge, and trap cases; a failing case is fixed in the feature |
| `model-compare` | llm-engineer | Compares models on the same eval set | Quality, cost, and latency recorded for each; the winner follows the weights |
| `model-fallback` | llm-engineer | Designs what happens when the model fails | Every failure mode lands on its fallback; the degraded answer is labelled |
| `cost-audit-ai` | cost-engineer | Audits what the AI features actually cost | Cost per feature, per call; the waste named and quantified |
| `guardrails` | llm-engineer | Designs the runtime guardrails | Every rule has a runtime check; every trip is tested and logged |
| `ai-privacy` | compliance-engineer | Keeps personal data out of AI calls | Redaction tested in every format; retention decided and recorded |
| `ai-telemetry` | llm-engineer | Logs every AI call | Latency, tokens, cost, outcome — never the user's data in full |
| `ai-incident` | incident-engineer | Runs the AI failure runbook | The harm stopped, the users told, the failure now a case in the eval set |

The mobile crew is the stack specialists — there is no separate
mobile-engineer, and the validator refuses one. The AI rule is
fixed: prompt, evals, guardrails first, then the endpoint.
`scripts/peak_rag.py` runs retrieval locally: `index` builds
`.devpeak/rag/index.json`, `ask` prints ranked chunks with file,
line, score, and snippet, `eval` runs an eval set and exits 1 on
any failure. A question the documents cannot answer returns
nothing — the answer is "I do not know", never an invented answer.

## Phase 11 — Security + compliance depth, the review you can run

Phase 11 makes the Phase 7 Security depth executable: the three
items held from Phase 7 — pentest execution, compliance automation,
supply-chain signing — plus threat modelling you can run, all
proven against 12 worked examples in `examples/`. See
[SECURITY.md](SECURITY.md) for the full guide.

| Skill | Agent | What it does | Done means |
| --- | --- | --- | --- |
| `pentest-run` | pentest-engineer | Runs the executable pentest: boots the server, runs the scripted black-box checks | Every check prints PASS with its evidence; a FAIL names its file and fix |
| `supply-chain-sign` | dependency-auditor | Signs the skill and example tree; verifies it before a release | `sign` wrote the manifest; `verify` passes on the tree as shipped |
| `pentest-prep` | pentest-engineer | Prepares the test pack, then chains `pentest-run` | The pack names scope, accounts, data rules; the scripted pentest ran green or its findings are in the pack |
| `compliance-check` | compliance-engineer | Checks the rules, then the automated review is the evidence | Every applicable rule checked; the review's C1–C10 result is recorded |
| `supply-chain-audit` | dependency-auditor | Audits the supply chain, then chains signing | Lockfile and sources checked; the tree is signed and `verify` passes |
| `threat-model` | security-auditor | Models the threats in the executable format | Every threat has a real mitigation or an accepted risk with an owner |

The review is `scripts/peak_security.py`: `review --example
<name>` for one example, `review-all` for all 12 plus the
studio-level signing check. The checklist is C1–C10 in
`core/shield/compliance-checklist.md` — each check PASS, FAIL, or
N/A with a reason, never assumed met. The pentest is scripted
checks against a local server from the example's own
`PENTEST-TARGETS.json`; it is not a live external test, and it
does not replace one. **Re-run `sign` after any skill or example
change, before the release** — otherwise `verify` fails on the
changed files, which is the point.

## Phase 12 — Docs, growth, integrations, the docs you can ship from

Phase 12 makes the studio document itself, grow on purpose, and connect
to the world: the three families held from the plan — Docs and handover
(16 skills), Growth and product (12), Integrations (8) — the Docs +
process roster completed (technical-writer, api-documenter, scaffolder,
prototyper, estimator), and the template library finished to 180
starting points in 13 groups. See [DOCS.md](DOCS.md) for the full
user guide and the template index.

| Skill | Agent | What it does | Done means |
| --- | --- | --- | --- |
| `readme` | technical-writer | Writes or refreshes the README from the repo as it is | Every claim in it checked against the repo; a stranger runs the commands |
| `api-docs` | api-documenter | Writes the API reference from the router, not the spec | Every endpoint listed; one example per endpoint runs |
| `changelog` | technical-writer | Writes the changelog entry for a release | Breaking changes first, each with its migration step |
| `user-guide` | technical-writer | Writes the guide by using the feature as a user | Every step works from clean; the common mistakes are in it |
| `handover-doc` | producer | Writes the maintainer handover | Half done named with file and line; the next step is a command |
| `doc-sync` | technical-writer | Keeps the docs in sync with the code | Every stale doc fixed in the same step; the hook stays green |
| `adr-writer` | technical-director | Writes one ADR | The decision, the alternatives, the consequences, the reversal condition |
| `runbook` | technical-writer | Writes a runbook for one operation | A stranger runs it; a check after each step; a fix for each failure |
| `doc-review` | technical-writer | Reviews one document for accuracy | Every claim checked; graded findings; a verdict |
| `doc-structure` | technical-writer | Designs the docs structure | Every question a reader can ask has a named home |
| `migration-guide` | technical-writer | Writes the guide across a breaking change | Steps in order; rollback beside each risky step |
| `tutorial-writer` | technical-writer | Writes one tutorial | Goal, prerequisites, steps proved from clean |
| `release-notes-writer` | technical-writer | Writes the release notes in the users' language | What is new, what is fixed, what to watch — no jargon |
| `contribution-guide` | technical-writer | Writes the contribution guide | A stranger's first change lands following only it |
| `glossary-writer` | technical-writer | Writes the glossary | Every term, one meaning, checked against the code |
| `support-docs` | technical-writer | Writes the FAQ and the support page | Ordered by how often users ask; every answer from a real source |

The lines that matter: `changelog` writes this project's changelog;
`changelog-scan` reads an upstream one. `handover-doc` is the
maintainer handover; `session-handover` is the next-session note.
`runbook` covers any operation; `restore-runbook` and
`incident-runbook` are the two named cases.

| Skill | Agent | What it does | Done means |
| --- | --- | --- | --- |
| `analytics-setup` | growth-engineer | Sets up analytics: what is measured, how, what is never collected | The numbers match reality on a spot check; nothing personal is sent |
| `seo-audit` | growth-engineer | Audits search visibility | Fixes ordered by traffic won; the top fix is done, not listed |
| `landing-optimise` | growth-engineer | Improves one landing page, one change at a time | One change, one measurement, one recorded result |
| `pricing-page` | growth-engineer | Builds the pricing page | Plans comparable line by line; the honest price is named |
| `onboarding-flow` | growth-engineer | Designs signup to first success | Friction removed; the success rate is measured |
| `feedback-loop` | product-analyst | Builds the collect → sort → decide → reply loop | Every item answered, including the refusals |
| `funnel-analysis` | product-analyst | Analyses one funnel | The biggest drop named by people lost; the segment split shown |
| `experiment-design` | growth-engineer | Designs one experiment | A hypothesis with a number, one thing changed, the bar set before the run |
| `retention-plan` | product-analyst | Writes the retention plan | Cohorts, the cliff by week, the interventions, the bar |
| `launch-checklist` | growth-engineer | Writes and runs the launch checklist | Every item owned and checked; the sign-off is recorded |
| `competitor-watch` | product-analyst | Watches the competitors buyers compare you with | Changes sourced; what it means here is written |
| `activation-metric` | product-analyst | Defines the one activation metric by cohort split | The action, the window, and the bar — one number, not three |

| Skill | Agent | What it does | Done means |
| --- | --- | --- | --- |
| `payment-integrate` | backend-developer | Integrates one payment provider | Idempotent charges, verified webhooks, refunds — proved in test mode |
| `maps-integrate` | frontend-developer | Integrates one maps provider | Key server-side; calls debounced, cached, counted |
| `storage-integrate` | backend-developer | Integrates one storage provider | Validated uploads, private bucket, signed short-lived downloads |
| `oauth-integrate` | auth-engineer | Integrates one OAuth provider | Code flow with PKCE, minimal scopes, tokens server-side |
| `webhook-consume` | backend-developer | Consumes one provider's webhooks | Signature verified, handled once, in order, fast answers |
| `api-client-gen` | backend-developer | Generates the client from the contract | Typed, pinned, regenerated by a command, thin layer in one place |
| `email-integrate` | backend-developer | Integrates one email provider | Verified domain, templates proved, bounces handled |
| `search-integrate` | backend-developer | Integrates one search provider | Indexed fields named, relevance first, empty state that guides |

**Templates — 180 in 13 groups.** Every template carries when-to-use
and when-not-to-use. The counts are the plan's §12 targets, reached
exactly: briefs + specs 14, ADRs + contracts 12, modules + endpoints
24, components + forms 22, data + migrations 14, mobile screens 12,
AI features 10, tests + evals 16, Docker + CI + nginx 14, docs +
release 16, security + incidents 10, memory + instincts 6, research +
reports 10. The full index is in [DOCS.md](DOCS.md). The validator
refuses a template in two groups, an ungrouped template, and a total
under 180; the evals run a template-coverage global, and CI checks
the count on every run.

**Commands wired:** `/readme` (technical-writer + readme +
doc-review), `/docs` (technical-writer + doc-structure + doc-sync +
doc-review), `/api-docs` (api-documenter + api-docs + doc-review),
`/handover` (producer + handover-doc), `/adr` (technical-director +
adr-writer), `/onboarding` (technical-writer + contribution-guide +
onboarding-flow), `/faq` (technical-writer + support-docs). No new
commands in this phase.

## Phase 13 — Evals at scale, the report that proves the studio

Phase 13 adds no new skills and no new agents. It measures the
studio as it stands and publishes the measurement. The coverage
audit (`scripts/coverage.py`, generated into
`core/skills/INDEX.md`, `core/agents/INDEX.md`, and
`docs/COVERAGE.md`) names every skill and agent seat that exists
against the plan's 320 skills and 120 agents, family by family:
196 of 320 (61.2%), 124 missing (42 named in the plan, 82 unnamed
slots), 91 of 120 agent seats present, the Prototype family empty
(0/12) and Ship at 22/24. The golden-run matrix
(`scripts/run_evals.py`, written to `scripts/eval-matrix.json`)
runs every existing skill in all three harnesses — 191 skills,
573 cells — and records cost and context beside every result; the
cells are simulated parity checks, labelled simulated, never
presented as live harness runs. The context budget became a gate:
a skill over 2,000 tokens fails the eval run unless it is listed in
`scripts/context-budget-exceptions.json` with its reason and
measured tokens — the only exception is `studio-help` (14,363
tokens; it lists the whole roster). The studio-tests suite
(`studio-tests/`, 971 checks, 0 fail) proves the core, the golden
runs, the consistency rules, the sync, the hook, the shield, the
memory and context flows, and the commands — one check per item, no
duplicates. The removal log (`core/shield/REMOVAL-LOG.md`) starts
empty: no skill has lost its eval twice. And the published report
(`docs/EVAL-REPORT.md`, generated by `scripts/eval_report.py`
from the matrix and the studio-tests run) carries the true numbers
and the plan §16 scoreboard with honest statuses — parity simulated
only, coverage red, install timings and head-to-head not yet
measured, adoption not yet measured, cost honesty green. See
[EVALS.md](EVALS.md) for how evals work, how to run them, and how
to read the report. No new commands in this phase.

## Phase 14 — Polish + Grand v1.0 release, the install you can prove

Phase 14 adds no new skills and no new agents. It proves the studio
installs clean, cleans the examples, writes the community files, and
ships v1.0.0 with the scope stated plainly. The fresh-install test
(`scripts/fresh_install_test.py`) clones the repo into a fresh temp
dir, runs the full gate inside the clone, then installs each harness
view into a fresh empty project the way the README says to — timed,
against the 5-minute budget. Measured 1 Dec 2026: clone 4.5 s, gate
54.2 s, all four installs PASS (Claude Code 0.4 s, Codex 1.0 s,
Antigravity 0.3 s, Cursor/OpenCode 0.3 s). The results are committed
(`scripts/fresh-install-results.json`, `docs/FRESH-INSTALL.md`,
generated from the run) and checked by `validate_core.py`; the
harness rows test the generated views, not a live harness run, and
the clone is local, not over the network — both stated in the doc.
The test caught a real bug on its first runs: the Codex pre-commit
install was a silent no-op (git runs hooks with stdin from
/dev/null, and the hook with no files and nothing on stdin checked
0 files and exited 0), so the hook now falls back to the staged
files. All 12 examples were re-run fresh from their own READMEs
(84 tests, 0 fail; `review-all` 12/12 PASS) and an
`examples/README.md` index added. The community files landed:
`.github/ISSUE_TEMPLATE/` (bug report, feature request, skill
proposal), `.github/PULL_REQUEST_TEMPLATE.md`,
`CODE_OF_CONDUCT.md`, `docs/GOOD-FIRST-ISSUES.md` (11 real gaps),
and a Discussions pointer in `CONTRIBUTING.md`. The head-to-head
(`docs/HEAD-TO-HEAD.md`) is published — DevPeak vs ECC and the
Game Studios lineage, star counts checked live on 1 Dec 2026.
The scoreboard now reads: parity SIMULATED, test suite GREEN (990
checks), install MEASURED, coverage RED (196/320), head-to-head
PUBLISHED, adoption NOT YET MEASURED. The v1.0.0 tag is created
locally; the release notes and announcement state the true coverage
(95 agents, 191 skills — the systems complete, the roster partial)
instead of claiming the planned 120/320. No new commands in this
phase.

## Phase 2 remainder — slice 1: Prototype family, the smallest thing that answers the question

Slice 1 finishes the least-built family: Prototype and explore,
0/12 → 12/12 (95 agents, 203 skills — coverage 208 of 320,
65.0%). The plan names 6 of the 12 (prototype, spike,
poc-to-production, cut-scope, mvp-scope, experiment) and leaves
6 slots unnamed ("+ 6 more"); the slice names those 6 — wireframe,
clickable-prototype, stub-api, prototype-review, demo-prototype,
prototype-measure — and records them as slice-named in
`scripts/validate_data.py` and the coverage audit, never as
plan-named. No new agents: the prototyper already exists in the
Docs + process roster. No new commands: the plan names none for
this family.

Each skill follows the v6 anatomy (frontmatter with invoked-by
and cost, Purpose, Inputs, numbered Steps, Outputs, Skip excuses,
Red flags, a golden run with all five markers, Done means), and
each states its distinction from its near neighbour in its own
file — prototype vs spike (a working thing a user can touch vs a
written answer), experiment vs experiment-design (runs the
experiment vs designs it), cut-scope vs mvp-scope (shrinks an
existing scope vs defines the floor), wireframe vs
clickable-prototype (static layout vs interactive flow),
prototype-review vs code-review (judges a prototype against its
question vs reviews production code), prototype-measure vs
experiment and context-measure (judges the prototype against its
original question vs runs a control-vs-variant test vs measures
tokens). The validator enforces all nine distinction lines, so a
later edit cannot silently drop one. Every skill's Context line
is measured, not guessed — 12/12 match
`scripts/peak_context.py measure` exactly.

The proof is the family's own proof: a clickable loans prototype
built following only the 12 new skills, in a fresh temp repo —
floor (mvp-scope) → cut record (cut-scope) → wireframe → spike
report (spike) → stub API (stub-api) → clickable flow
(clickable-prototype) → measurement (prototype-measure) →
verdict (prototype-review) → gate (poc-to-production) → demo
(demo-prototype), with the experiment (experiment) run as a
scripted control-vs-variant walk. The verifier (`verify.js`,
stdlib Node) ran 13/13 checks green on the first run: every link
leads somewhere, the stub answers the contract, the apply form
reaches the confirmation, no backend anywhere. The proof log
records its two honest limits in writing: the stranger-timing
criterion was proved mechanically, not by a timed human run
(still owed before the rebuild), and the email-first experiment
lost on step count with no real users, so no preference is
claimed. The gate on the prototype itself returned rebuild
properly, NOT ship. Proof log + project:
`workspace/devpeak-live-tests-proof/phase2-slice1-prototype/`.

## Phase 2 remainder — slice 2: Build backend family, the whole server side

Slice 2 finishes the biggest remaining gap: Build backend, 6/30 →
30/30 (101 agents, 227 skills — coverage 232 of 320, 72.5%). The
plan names 12 of the 30 (build-api, crud-module, auth-setup,
rbac-setup, file-upload, email-setup, queue-setup, cache-setup,
search-setup, realtime-setup, webhook-setup, billing-setup) and
leaves 18 slots unnamed ("+ 18 more"); one slot was already filled
by node-queues, and the slice names the other 17 —
api-versioning, rate-limit, pagination, error-handling,
request-validation, service-layer, repository-pattern, middleware,
background-worker, cron-job, event-handler, graphql-api,
websocket-api, dto-design, cache-layer, connection-pool,
api-gateway — and records them as slice-named in
`scripts/validate_data.py` and the coverage audit, never as
plan-named. The plan's 9 backend agents are now all present: the
6 that were missing (payments-engineer, queue-engineer,
realtime-engineer, search-engineer, email-engineer,
file-engineer) were built in this slice. No new commands: the
plan names none for this family.

Each skill follows the v6 anatomy, and each states its distinction
from its near neighbour in its own file — rbac-setup vs auth-setup
(what a signed-in user may do vs who the user is), email-setup vs
email-integrate (project-side sending vs one provider),
cache-setup vs cache-layer (provisioning the store vs the in-code
layer), search-setup vs search-integrate (own data vs one
provider), realtime-setup vs websocket-api (the whole system vs
one endpoint), webhook-setup vs webhook-consume (sending out vs
receiving), billing-setup vs payment-integrate (the billing domain
vs one provider), and the rest. The validator enforces all 24
distinction lines, so a later edit cannot silently drop one. Every
skill's Context line is measured, not guessed — 24/24 match
`scripts/peak_context.py measure` exactly. Four skills came in
over the 2,000-token budget on first measurement (dto-design
2,052, cache-layer 2,022, connection-pool 2,134, api-gateway
2,124) and were pruned to at/under budget (1,998 / 1,998 / 2,000
/ 1,999) instead of excepted — the exception stays reserved for
studio-help alone, which grew to 11,730 tokens listing the new
roster.

The proof is a loans API built following only the 24 new skills,
in a fresh temp repo — versioned routes (api-versioning), RBAC
(rbac-setup), validation (request-validation), one error shape
(error-handling), pagination with clamp (pagination), rate limiting
(rate-limit), service + repository + DTO (service-layer,
repository-pattern, dto-design), cache with invalidation
(cache-setup, cache-layer), a 2-connection pool
(connection-pool), search (search-setup), signed webhooks with
retries (webhook-setup), email outbox (email-setup), interest-first
billing (billing-setup), events feeding a worker (event-handler,
background-worker), a once-a-day cron job (cron-job), a one-shape
GraphQL executor (graphql-api), a real websocket status channel
(websocket-api, realtime-setup), and an API gateway at the edge
(api-gateway). The suite ran 16/16 green in under a second — and
the run caught three real bugs in the proof code itself (a wrong
monthly-payment expectation, the gateway not versioning at the
edge, a process lingering on unclosed sockets), all fixed and
recorded in the proof log. Proof log + project:
`workspace/devpeak-live-tests-proof/phase2-slice2-backend/`.

## Phase 2 remainder — slice 3: Build frontend family, the whole client side

Slice 3 finishes the second-biggest remaining gap: Build frontend,
5/28 → 28/28 (105 agents, 250 skills — coverage 255 of 320,
79.7%). The plan names 12 of the 28 (build-page, build-component,
build-form, state-setup, responsive-fix, a11y-check,
animation-pass, design-system, design-to-code, i18n-ready,
seo-page, theme-setup) and leaves 16 slots unnamed ("+ 23 more",
5 already filled by build-page, build-component, build-form,
state-setup, responsive-fix); the slice names the other 16 —
component-library, form-validation, client-routing, data-fetching,
loading-states, error-states, navigation, data-table, modal-dialog,
dark-mode, image-optimise, font-setup, css-architecture,
toast-notifications, charts-ui, keyboard-navigation — and records
them as slice-named in `scripts/validate_data.py` and the coverage
audit, never as plan-named. The plan's 7 frontend agents are now
all present: the 4 that were missing (ux-engineer,
design-system-engineer, animation-engineer, state-engineer) were
built in this slice. No new commands (the plan names none for this
family). The proof is a loans dashboard built following only the
23 new skills, in a fresh temp repo (Node 24 stdlib only), and
rendered in a real browser (chrome-headless-shell 159.0.8154.6):
tokens driving every colour, one shared component library, hash
routing with the URL as the source of truth, stale-while-revalidate
fetching, a sortable/filterable/paginated table with skeleton
loading and an error state with Retry, a focus-trapped modal,
stacked toasts, dark mode with a pre-paint script (no flash), a
chart with a data-table fallback, validation errors next to the
field, keyboard support (`/` focuses search, Escape closes the
dialog), one h1 with labels on every input, title/meta/canonical/
Open Graph/JSON-LD, strings in one messages object with `Intl`
formatting, and images with reserved sizes (lazy below the fold).
Contract tests 8/8 green; rendered checks 13/13 green, including
document scrollWidth 375 ≤ innerWidth 390 at 390px. The run caught
three real bugs in the proof code itself: a dialog made
always-visible by `display: flex` beating `[hidden]` (the DOM
checks passed — only the screenshot caught it); the page 620px
wide at 390px because `align-items: flex-start` sized `main` to
its content's max-content (`min-width: 0` sets the floor, not the
ceiling — the ≤640px query now sets `align-items: stretch`); and
overflow on the table element itself not containing its anonymous
table box in Chrome (fixed with a `.table-scroll` wrapper div).
All fixed and recorded in the proof log. Proof log + project:
`workspace/devpeak-live-tests-proof/phase2-slice3-frontend/`.

## Phase 2 remainder — slice 4: Start and plan family, the whole plan before the build

Slice 4 finishes the biggest remaining gap: Start and plan,
4/22 → 22/22 (105 agents, 268 skills — coverage 273 of 320,
85.3%). The plan names 14 of the 22 (start, studio-help,
brainstorm, project-brief, spec-writer, estimate, task-breakdown,
sprint-plan, sprint-status, roadmap, risk-register,
stakeholder-map, discovery, feasibility) and leaves 8 slots unnamed
("+ 8 more"); the slice names the other 8 — milestone-plan,
dependency-map, assumption-log, capacity-plan, backlog-groom,
sprint-retro, success-criteria, kickoff. The plan names no agent
group for this family — producer, technical-director, and estimator
already exist and serve it — so no new agents. The plan's 14 Start +
plan commands all existed; 8 are now wired to their skills:
 /brainstorm, /estimate, /tasks, /roadmap, /sprint, /status, /scope,
and /plan, whose chain now runs milestone-plan, task-breakdown, and
dependency-map between the research gate and the spec tie-back. No
new commands invented. Each skill states its distinction from its
near neighbour in its own file; `validate_core.py` gains
`check_start_plan()` enforcing all 37 distinction lines. Every
Context line matches `peak_context.py measure` exactly (18/18) —
none over the 2,000-token budget, the largest at 1,249 tokens, so
no pruning was needed; `studio-help` grew 12,262 → 12,747 tokens,
still the one budget exception, its recorded count updated. Proof:
the full Start-and-plan loop run on monthly statements for the
loans app in a fresh temp repo — discovery → brainstorm →
feasibility → success-criteria → stakeholder-map → kickoff → brief
→ spec → roadmap → milestone-plan → estimate → task-breakdown →
dependency-map → assumption-log → risk-register → capacity-plan →
backlog-groom → sprint-plan — then sprint 1 executed end to end:
the statement-data service with 8/8 tests green, including the
float trap the fixtures were designed to catch (10010 × 9% / 12 =
75.075, which a naive round gives as 75.07 — the service returns
75.08, half-up). Sprint-status verdict "on track"; milestone M1 met.
Proof log + project:
`workspace/devpeak-live-tests-proof/phase2-slice4-start-plan/`.

## Phase 2 remainder — slice 5: Data family, the whole loop on a real database

Slice 5 finishes the Data family: 3/20 → 20/20 (110 agents, 285
skills — coverage 290 of 320, 90.6%). The plan names 10 of the 20
(schema-design, migration, seed-data, query-optimise, backup-plan,
data-import, data-export, index-audit, etl-pipeline, data-quality)
and leaves 10 slots unnamed ("+ 10 more"); the slice names the
other 10 — schema-review, query-plan, data-dictionary, audit-log,
soft-delete, multi-tenant-data, data-retention, replication-setup,
data-partition, data-anonymise. The plan's Data agent group was
missing 5 of 6 — cache-engineer, migration-engineer,
analytics-engineer, etl-engineer, backup-engineer — all five now
exist (database-engineer already did). The plan names no new
commands for this family; /backup moves from devops-engineer to
backup-engineer and /seed now chains seed-data instead of
migration. No new commands invented. Each skill states its
distinction from its near neighbour in its own file;
`validate_core.py` gains `check_data()` enforcing all 49
distinction lines. Every Context line matches `peak_context.py
measure` exactly (17/17) — none over the 2,000-token budget, the
largest at 1,799 tokens, so no pruning was needed; `studio-help`
grew 12,747 → 13,319 tokens, still the one budget exception, its
recorded count updated (its own Context line said ~11,109, stale
since at least Phase 13 — corrected in the same step). Proof: the
whole Data loop on a real local PostgreSQL 16 — migration 001
applied, rolled back, re-applied; seed run twice, counts identical;
a data-quality check catching 3 planted bad rows, clean after the
fix, then the foreign key added and a dangling insert refused; an
index audit finding the overdue query at 58.2 ms on a sequential
scan and fixing it to 0.45 ms with one composite index; an export +
import round-trip preserving all 480,005 rows; a 1,200-row partner
import reconciled exactly (1,184 + 12 + 4) and idempotent on a
second run; a nightly ETL load of 12,400 payments into 124
branch-day totals, re-run loading 0 rows, sums reconciled
(32,227,200 = 32,227,200); an audit-log trigger recording actor
and before/after and refusing edits to the log; soft-delete hide,
restore, and purge; three multi-tenant leak tests returning 0 rows;
a retention purge (1,290 → 50); a monthly partition with pruning
proved by the plan; an anonymised copy with zero real values
surviving; a pg_dump backup restored with identical counts; and a
streaming standby (port 5433, state `streaming`, async) that served
reads and, after the primary was stopped, promoted in 4 seconds and
accepted a write. Proof
log + project:
`workspace/devpeak-live-tests-proof/phase2-slice5-data/`.

## Phase 2 remainder — slice 6: Quality testing family, the suite that proves itself

Slice 6 finishes the Quality testing family: 7/24 → 24/24 (110
agents, 302 skills — coverage 307 of 320, 95.9%). The plan names
10 of the 24 (tdd, unit-test, integration-test, e2e-test,
contract-test, load-test, smoke-check, visual-regression,
mutation-test, flaky-fix) and leaves 14 slots unnamed ("+ 14
more"); the slice names the other 14 — coverage-gate, test-data,
snapshot-test, property-test, api-test, performance-test,
accessibility-test, regression-test, test-isolation, test-review,
chaos-test, database-test, mock-strategy, acceptance-test. The
plan names no new agents for this family — the Quality group of 9
already exists in full and serves it. The plan's Quality commands
all existed; /flaky now chains flaky-fix and /regression now chains
regression-test. No new commands invented. Each skill states its
distinction from its near neighbour in its own file;
`validate_core.py` gains `check_quality_testing()` enforcing all
37 distinction lines. Every Context line matches `peak_context.py
measure` exactly (17/17) — none over the 2,000-token budget, the
largest at 1,797 tokens, so no pruning was needed; `studio-help`
grew 13,319 → 13,957 tokens, still the one budget exception, its
recorded count updated. The read-through caught one real error in
the generated content: property-test claimed a ৳120,000 loan at
12% over 12 months repays ৳127,680 (and an instalment of ৳10,640)
— neither number follows from any repayment schedule; flat
interest gives ৳134,400 total and ৳11,200 a month, and the skill
now says so. Proof: a small loans feature in a fresh temp repo,
using only the new skills — a deliberately flaky test failing 4 of
20 runs on unchanged code, quarantined and fixed to 50/50 green; a
mutation pass with 18/19 killed at first, the survivor killed by a
new test, final 19/19 (100%, 0 survivors); a visual-regression
check in chrome-headless-shell with an unchanged re-capture diffing
at exactly 0.0000% on both viewports while a +24 px filter-bar
shift diffed 12.1907% (1440 px) and 22.3028% (390 px); a coverage
gate (80/75/80) that failed at 74.21% lines on unit tests alone
and passed the full suite at 99.61% / 97.84% / 100%; and a
contract check 24/24 green. Whole suite 98/98 green, independently
re-run from the proof directory. Two real bugs found and fixed
along the way (a shared mutable store making contract tests
order-dependent, and a p95 budget judged under parallel load).
Proof log + project:
`workspace/devpeak-live-tests-proof/phase2-slice6-quality-testing/`.

## Phase 2 remainder — slice 7: Quality review family, the loop that judges

Slice 7 finishes the Quality review family: 7/18 → 18/18 (110
agents, 313 skills — coverage 318 of 320, 99.4%). The plan names 8
of the 18 (code-review, security-review, performance-review, bug-fix,
refactor, build-fix, root-cause, tech-debt) and leaves 10 slots
unnamed ("+ 10 more"); the slice names the other 10 — api-review,
ui-review, dependency-review, migration-review, config-review,
logging-review, error-handling-review, dead-code-review,
design-review, review-response. The plan names no new agents for
this family — the Quality group of 9 already exists in full and
serves it. The plan's Quality commands all existed; none chains a
slice-7 skill — /review stays per-change (code-review) and tech-debt
is a register, not a per-change step. No new commands invented. Each
skill states its distinction from its near neighbour in its own file;
`validate_core.py` gains `check_quality_review()` enforcing all 33
distinction lines. Every Context line matches `peak_context.py
measure` exactly (11/11) — none over the 2,000-token budget, the
largest at 1,726 tokens, so no pruning was needed; `studio-help`
grew 13,957 → 14,363 tokens, still the one budget exception, its
recorded count updated. Proof: a full review loop on a real loans
feature in a fresh temp repo, using only the new skills — a code
review with 31 findings (13 blocking, 12 major, 6 minor), each with
a file and line; a tech-debt register of 10 items (17 hours a week
interest, 47 hours principal, 5 sprints to clear); an author
response answering all 31 (29 fixed, 1 pushed back with a reason,
1 deferred with an owner and a date); and a re-review to APPROVED.
The suite went 0/12 on the flawed code to 12/12 on the fixed code;
the migration was proven on a real PostgreSQL 16 (the flawed one
failed with "column contains null values", the two-step fix applied
and the down migration undid it); the page was rendered in
chrome-headless-shell (before: "Submit" button and no empty state;
after: "Create loan" and the empty state rendering "No loans yet.").
Three real bugs found and fixed along the way (the float trap first
did not reproduce — the computation order matters; `node --test
test/` is not a valid invocation; PostgreSQL was gone from the VM
after a restart and had to be reinstalled).
Proof log + project:
`workspace/devpeak-live-tests-proof/phase2-slice7-quality-review/`.

## Phase 2 remainder — slice 8: Ship family, the loop that ships

Slice 8 finishes the Ship family: 22/24 → 24/24 (110 agents, 316
skills — coverage 320 of 320, 100.0%, 0 missing). The plan leaves
the last 2 Ship slots unnamed ("+ 2 more"); the slice names them —
canary-deploy, feature-flag — and builds the plan-named
nextjs-upgrade, which was missing while an extra held its seat. The
seat is resolved in the coverage audit: go-cli moves to the extra
family (it stays on disk, evaluated and synced, and simply stops
counting toward the 320) — the plan names 4 Stack deep-dives + 12
unnamed slots = 16 while the family held 3 named + 13 unnamed
fills, so exactly one unnamed fill was surplus and the plan gives no
way to identify it by name; go-cli is the call because Go is the
only stack holding three deep-dives while the other nine hold one or
two, it was the third Go deep-dive added, and building a CLI tool is
a general build artefact rather than a framework deep-dive in the
plan's own terms. One-line reversal if that call is wrong. The plan
names no new agents for this family — the 8 Ship agents from Phase
9 already exist and serve it. The plan's Ship commands all existed;
none chains a slice-8 skill — /release and /publish both chain
release-rollout, which plans the stages, while canary-deploy runs
one stage and feature-flag switches behaviour inside a version. No
new commands invented. Each skill states its distinction from its
near neighbour in its own file; `validate_core.py` gains
`check_ship_remainder()` enforcing all 12 distinction lines. Every
Context line matches `peak_context.py measure` exactly (3/3) — none
over the 2,000-token budget (canary-deploy 1,813, feature-flag
1,654, nextjs-upgrade 1,822), so no pruning was needed;
`studio-help` grew 14,363 → 14,477 tokens, still the one budget
exception, its recorded count updated. The same slice fixed the
coverage totals arithmetic: the old line subtracted ALL plan-named
missing skills from the toward-320 gap, even ones whose family was
already at target — a plan-named skill missing in a family BELOW
target is one of the gap, one missing in a family AT target is not,
and the two are now counted and reported separately, so the numbers
can never disagree again. Proof: a full ship loop on a real loans
service in a fresh temp repo, using only the new skills — a
versioned release through peak_ship.py (0.3.0 deployed healthy,
0.4.0 deployed healthy, rollback to 0.3.0, health naming 0.3.0
after each step); a canary in two stages (1%: 100,000 requests in
58 s, canary 2/1,000 = 0.20% inside the 0.5% line, stable 0/99,000,
so promote; 5%: 40,000 requests in 28 s, canary 20/2,000 = 1.00%
past the line, so STOP, and 200/200 requests back on 0.3.0 after
the stop); a feature flag through its whole loop (dark deploy 20
renders 0 errors, 12 staff on the new page 0 errors, 10%: 100
flag-on renders with 3 failures at 3.00% past the line and 900
flag-off renders 0 failures, kill in 1 ms with one config write
and no deploy or restart — same process, then the defect fixed as
0.4.1, 50%: 500 flag-on 0 failures, 100%: 1,000 flag-on 0
failures, removal date 2026-12-31); and a real Next.js upgrade
(16.3.3 → 16.4.0: changelog read first with 0 breaking lines,
React 19.2.0 satisfying the target peer range, no codemod
applying, build + 3/3 tests green before and after, staging health
answering `{"status":"healthy","next":"16.4.0"}`). Six real bugs
found and fixed along the way (a 1,000-borrower space the
100,000-request drive outgrew, a quadratic borrower lookup,
`require` in an ES module, a wrong state-file path, arrival-count
canary routing that is racy under concurrency, and error responses
that carried no flag header — plus a `node --test` hang from an
npx-spawned server). The proof needed three runs to go green.
Proof log + project:
`workspace/devpeak-live-tests-proof/phase2-slice8-ship/`.

## Wave 1 — Gemini CLI, the first harness wave

Wave 1 adds harnesses one at a time, each with a golden run in that
harness, not just a folder. Gemini CLI is first. The adapter
(`adapters/gemini/`) maps the three tiers to gemini-2.5-pro /
gemini-3.5-flash / gemini-3.1-flash-lite — model names checked
2026-12-01 from the installed CLI 0.71.1 (`gemini --list-models`,
no auth needed) — and sync generates a full `.gemini/` view: 316
skills, 110 agents, 110 commands as TOML, `GEMINI.md`, and
`.gemini/settings.json`.

Gemini CLI needs its own copies, not the shared `.agents/` view:
it parses SKILL.md and agent frontmatter with a regex anchored at
the start of the file, and the shared copies start with the HTML
generated header — so it would silently discover none of them. The
`.gemini/` copies are the core files with the generated marker as a
YAML comment inside the frontmatter (the file still starts with
`---`); commands are TOML because Gemini CLI reads commands only
from `.gemini/commands/*.toml`, and each TOML prompt points at the
canonical `.agents/commands/<name>.md` — the words stay in `core/`.
The eval matrix grows with it: 316 skills × 4 harnesses, 1,264
simulated parity cells, and `run_evals.py` checks the Gemini copy
against exactly what sync writes (the marker line), with a studio
test asserting the two agree.

The hook speaks Gemini CLI's BeforeTool JSON protocol: the CLI
sends one JSON event on stdin, the hook checks the PROPOSED content
(`write_file`'s `content`, `replace`'s `new_string` applied in
memory) and answers exactly one JSON object — `{"decision":
"deny"}` on a BLOCK finding, `{"decision": "allow"}` otherwise —
exit 0 either way. The mode flag is `--json-hook`, not
`--gemini-hook`: the hook lives in `core/`, where harness model
names are forbidden, and the flag is the studio's own invention —
the CLI only runs the command it is given, so the name is ours to
choose. The fresh-install test proves the wiring the harness
actually uses: a BeforeTool event carrying a planted secret is
denied, a clean one allowed.

Qoder is the second Wave 1 harness. The adapter
(`adapters/qoder/`) maps the three tiers to Qoder's routing
tiers — strong to Ultimate (~2.0×), default to Auto (~0.3×, the
default), fast to Efficient (0.0× limited-time free for paid
users) — tier names and multipliers checked 2026-12-01 against
the official model-selector page, with named-model alternatives
(Qwen4-Max, Qwen3.8-Max, DeepSeek-V4-Pro, GLM-5.3, Kimi-K3.1-Pro
and the Flash variants) listed in `adapters/qoder/models.yaml`.
Sync generates a full `.qoder/` view: 316 skills, 110 agents,
110 commands as Markdown, 35 rules, and `.qoder/settings.json`.
Qoder reads `AGENTS.md` natively (its `context.fileName`
defaults to `AGENTS.md`), so there is no `QODER.md`.

Qoder CLI needs its own copies for the same reason Gemini CLI
does: it does not parse frontmatter past a leading HTML comment.
Verified 2026-12-01 with the installed CLI 1.1.103 — a skill
whose SKILL.md starts with the HTML generated header is
discovered with that comment as its description, and an agent
file with the header fails to load entirely ("1 error loading
agent configs"). The `.qoder/` copies are the core files with
the generated marker as a YAML comment inside the frontmatter
(the file still starts with `---`), exactly like the Gemini
copies; commands are Markdown because Qoder commands are prompt
files. The eval matrix grows with it: 316 skills × 5 harnesses,
1,580 simulated parity cells, and `eval_matrix.py` (split out of
`run_evals.py` in this step — that file had grown to 999 lines
and the hook warns over 1,000) checks the Qoder copy against
exactly what sync writes, with a studio test asserting the two
agree.

The hook speaks Qoder's PreToolUse exit-code protocol: the CLI
sends one JSON event on stdin, the hook checks the PROPOSED
content (`Write`'s `content`, `Edit`'s `new_string` applied to
the on-disk file in memory) and exits 2 with the reason on
stderr to block, 0 to allow — stdout stays silent. The mode flag
is `--qoder-hook`: the hook lives in `core/`, where harness
model names are forbidden, and the flag names the protocol, not
a model. The fresh-install test proves the wiring the harness
actually uses: a PreToolUse event carrying a planted secret is
blocked (exit 2), a clean one allowed (exit 0), and an Edit
carrying the secret in `new_string` is blocked too. Discovery is
proved with the real CLI in the repo root: `qodercli skills list`
finds 316 skills + 94 commands (110 commands minus the 16
names that are both a skill and a command) with 0 bad
descriptions, and 115 agents (110 project + 5 built-in) with no
load errors.

The golden run is blocked on auth, honestly recorded: Qoder CLI
1.1.103 is installed on the build machine but not logged in —
no Qoder account there — and `qodercli --list-models` refuses
with "Not logged in. Run `qodercli login` to authenticate."
Unblocking it needs an interactive `qoder login` with a Qoder
account; there is no API-key path. The adapter verification
that was possible without auth is proved in
`workspace/devpeak-live-tests-proof/wave1-qoder/` (installed
version, the list-models refusal, the `qoder -p` refusal, the
skills/agents discovery output, the hook's PreToolUse runs).

Kimi Code CLI is the third Wave 1 harness. The adapter
(`adapters/kimi/`) maps the three tiers to fixed model names
from the official config example — strong to `kimi-code/k3`
(1M context), default to `kimi-code/kimi-for-coding` (262K),
fast to `kimi-code/kimi-for-coding-highspeed` (262K) — checked
2026-12-01 from the kimi.com config-files page, with the fourth
model ID `k3-256k` recorded as an alternative. Sync generates
a `.kimi-code/` view: 316 skills, 110 agents, 35 rules — and no
commands directory and no settings file, because Kimi Code has
neither mechanism. Kimi reads `AGENTS.md` natively from the
project root, so there is no `KIMI.md`.

Kimi Code CLI gets its own copies on the same treatment Gemini
CLI and Qoder CLI need: the shared `.agents/` copies start with
the HTML generated header, and a frontmatter parser anchored at
the start of the file would not parse past it. Whether Kimi's
parser actually fails on a leading HTML comment is UNTESTED
directly — the golden run (2026-12-01) used the `.kimi-code/`
copies, which proved live — so the copies carry the same safe
treatment until the shared copies are probed: the core files
with the generated marker as a YAML comment inside the
frontmatter (the file still starts with `---`), exactly like
the Gemini and Qoder copies. Commands are the one
place Kimi differs from both: there is no custom slash-command
directory, so skills take on the command role — the 16 commands
whose names match a skill are invoked as `/skill:<name>`, and
the other 94 are run by asking the model to follow
`.agents/commands/<name>.md` step by step. The eval matrix
grows with it: 316 skills × 6 harnesses, 1,896 simulated parity
cells, and `eval_matrix.py` checks the Kimi copy against exactly
what sync writes, with a studio test asserting the two agree.

The hook has no project-level file at all: it ships as
`adapters/kimi/hooks-config.toml.tmpl`, a `[[hooks]]` snippet
the user appends to `~/.kimi-code/config.toml` — Kimi Code
hooks live only in the user config, so a checked-out project
can never inject hook definitions. The snippet wires PreToolUse
on `Write|Edit` to `core/hooks/studio-check.py --qoder-hook`,
reused verbatim: Kimi's PreToolUse JSON shape and its
exit-2-blocks protocol match Qoder's exactly. The one
difference is the target field — Kimi's Write takes `path`,
not `file_path`, and its Edit takes `path`, `old_string`,
`new_string` (official tools reference, 2026-12-01) — and the
hook reader accepts `path` as a fallback, so the same mode
blocks Kimi writes without growing `core/hooks/studio-check.py`
by a single line (it stayed at 1,047 lines at the time, still self-WARNing
`file-over-1000-lines`; the engine has since been split into the
`core/hooks/studio_check/` package, the 25-line shim no longer
self-WARNing). The fresh-install test proves the
wiring the harness actually uses: the template parses as TOML
with exactly one `[[hooks]]` table (event PreToolUse, matcher
`Write|Edit`, timeout 30), and Kimi-shaped events are blocked
or allowed exactly like Qoder's — planted-secret Write exits 2,
clean Write exits 0, Edit carrying the secret in `new_string`
exits 2. The same test also proves the Qoder shape still works
(`file_path` events still block). Discovery is proved live by
the golden run: real Kimi Code CLI 2.8.1 invoked `/skill:start`
and read the project-brief skill; the hook's live block was
proved the same run (a realistic fake key planted via `Write`
was denied, `isError: true`, no file landed).

The golden run PASSED 2026-12-01: the full loop on the loans
feature (M1), 43/43 tests green, through LLMSwitch +
Step-5-Preview — harness mechanics proved, NOT the Kimi model.
(Sir chose the LLMSwitch path; no Kimi account, device-code
login, or Kimi API key was used.) The run's evidence lives in
`workspace/devpeak-live-tests-proof/wave1-kimi/` (PROOF-LOG.md
GOLDEN RUN section + `golden-run/` prompts, transcripts, relay
log, run tooling, loans repo). Two incidents are recorded
there honestly: a VM restart wiped `/tmp` (relay, wrappers, the
CLI binary, all `/tmp` scratch trees) and the spec step needed
three attempts. A run on the real Kimi model still needs
`/login` OAuth with a Kimi account or an API key from the Kimi
Code console.
What remains in Wave 1: Zed, the last harness of the wave —
its adapter was rebuilt after a VM restart wiped its scratch
tree, and it lands first in the queue.

## Wave 2 — VS Code/Copilot, Qwen, Trae, Kiro

Wave 2 adds four more harnesses, one at a time, in the order
VS Code/Copilot, Qwen, Trae, Kiro. Qwen Code CLI is the second.
Trae is the third.

Qwen Code CLI is the second Wave 2 harness. The adapter
(`adapters/qwen/`) maps the three tiers to fixed model names
from Qwen's own source — strong and default to
`qwen3-coder-plus` (1M context), fast to `qwen3-coder-flash`
(1M context) — checked 2026-12-01 from QwenLM/qwen-code at
HEAD `0155cf6e`, with `qwen3-coder-next` (262K) recorded as an
alternative. Sync generates a `.qwen/` view: 316 skills, 110
agents, 110 commands as Markdown, 35 rules, and
`.qwen/settings.json`. Qwen reads `AGENTS.md` natively from the
project root, so there is no `QWEN.md`.

Qwen Code CLI gets its own copies on the same treatment Gemini
CLI, Qoder CLI and Kimi Code CLI need — but proved, not
assumed: its frontmatter parser is a regex anchored at the
start of the file (`packages/core/src/skills/skill-load.ts`),
so a leading HTML comment throws "Invalid format: missing YAML
frontmatter". The copies carry the generated marker as a YAML
comment inside the frontmatter (the file still starts with
`---`), exactly like the other three. Commands are Markdown
(TOML deprecated). The eval matrix grows with it: 316 skills ×
7 harnesses, 2,212 simulated parity cells, and
`eval_matrix.py` checks the Qwen copy against exactly what
sync writes, with a studio test asserting the two agree — the
test uses Qwen's own regex, not Gemini's.

The hook is wired in the project's `.qwen/settings.json`:
PreToolUse on `write_file|edit|replace` to
`core/hooks/studio-check.py --qoder-hook`, reused verbatim:
Qwen's PreToolUse JSON shape and its exit-2-blocks protocol
match Qoder's exactly. The one difference is the tool names —
Qwen's tools are `write_file` / `edit` / `replace`, and the
hook maps them onto Write/Edit before the dispatch (a 2-line
alias plus doc lines: the hook grows 1,047 → 1,056 lines; the
split has since landed — the engine lives in the
`core/hooks/studio_check/` package now, split from the old
1,064-line single file). The fresh-install test proves the
wiring the harness actually uses: the settings parse as JSON
with context `["QWEN.md", "AGENTS.md"]`, model
`qwen3-coder-plus`, matcher `write_file|edit|replace`, timeout
30 s, and Qwen-shaped events are blocked or allowed exactly
like Qoder's — planted-secret write_file exits 2, clean
write_file exits 0, edit / replace carrying the secret in
`new_string` exit 2 — plus the Qoder Write/Edit regression.
The same step fixed two real things in the fresh-install test:
the sync-drift list never covered `.zed/` (it now covers
`.zed` and `.qwen`), and the clean-checkout failure message
was checked and already prints both stdout and stderr
(verified, not changed). Discovery is proved live by the golden
run: real Qwen Code CLI 0.29.1 discovered the `.qwen/` skills
and followed the loop; the hook's live block was proved the
same run.

The golden run completed 2026-12-01–02 through LLMSwitch +
Step-5-Preview — loop complete, 82/82 tests, release NOT green
(review NEEDS CHANGES: 1 blocking schema bug, reproduced twice;
fix loop owed) — harness mechanics proved, NOT the Qwen model.
(Sir chose the LLMSwitch path; the free OAuth tier was
discontinued 2026-04-15, so `--auth-type openai` against an
OpenAI-compatible endpoint is the only headless path.) The
run's evidence lives in
`workspace/devpeak-live-tests-proof/wave2-qwen/` (PROOF-LOG.md
GOLDEN RUN section + `golden-run/` prompts, transcripts, relay
log, run tooling, loans repo). A run on a real Qwen model
still needs a Coding Plan subscription or a Qwen/DashScope API
key, which Sir has not ordered.

Trae is the third Wave 2 harness. The adapter
(`adapters/trae/`) maps the three tiers to Trae Built-in Models
from the subagents doc's model table — strong to `gpt-5.4`,
default to `Dola-Seed-2.0-Code`, fast to `gemini-3-flash-solo`
— checked 2026-12-02 (the models doc lists fewer models and is
the weaker source; re-check the table before a launch, Trae
retires models regularly). Sync generates a `.trae/` view: 316
skills, 123 agents, 35 rules — and no commands directory and no
settings file: Trae commands are IDE-managed in Settings >
Commands, and Trae has no project settings file. Trae reads
`AGENTS.md` natively from the project root, so there is no
`TRAE.md`.

Trae gets its own copies on the same treatment Gemini CLI,
Qoder CLI, Kimi Code CLI and Qwen Code CLI need: the skills doc
shows SKILL.md starting with `---` frontmatter carrying `name:`
+ `description:`, so the shared `.agents/` copies (leading HTML
comment) would fail the frontmatter parse. The copies carry the
generated marker as a YAML comment inside the frontmatter (the
file still starts with `---`). Rules get `alwaysApply: true`
frontmatter (built by `build_trae_rule` in sync) with the marker
on line 2 and the rule text unchanged. Like Qwen, Trae **binds**
a model from an agent's `model:` frontmatter field — the
subagents Beta toggle ("Enable Subagents Directory") must be on
for `.trae/agents/` to load. The eval matrix grows with it: 316
skills × 10 harnesses, 3,160 simulated parity cells, and
`eval_matrix.py` checks the Trae copy against exactly what sync
writes, with a studio test asserting the two agree — the test
also proves every agent's model is one of the three mapped
values and every rule carries `alwaysApply: true`.

The hook runs as a git pre-commit check — Trae has no hook
mechanism at all, so there is no setting to write: the
fresh-install test proves the installed hook blocks a staged
secret and passes a clean file (the `trae-precommit` branch,
modelled on Zed's, minus the settings checks) and that the view
carries no settings file or commands directory. No hook-engine
growth: the engine gains zero lines for Trae — it lives in the
`core/hooks/studio_check/` package now (1,166 lines across 7 modules,
split from the old 1,064-line single file); the `studio-check.py`
shim is 25 lines and no longer self-WARNs `file-over-1000-lines`).

The golden run is BLOCKED, honestly recorded: Trae is not
installed on the build machine and has no individual-plan
headless path — the only documented CLI is Enterprise-only
`traecli`, and a third-party blog's "Solo CLI" claim is
unverified and contradicted by the official docs. The IDE also
requires a Trae account sign-in before the agent runs. What was
provable without a run IS proved in
`workspace/devpeak-live-tests-proof/wave2-trae/` (PROOF-LOG.md
+ `trae-agent-source-check.txt`, `hook-trae-runs.log`,
`models-check.txt`): the view generates from core/ (sync drift
zero), every skill and agent parses under Trae's frontmatter
shape, every rule carries `alwaysApply: true`, and the
pre-commit hook blocks a staged secret and passes a clean file.
A candidate path, NOT proved: the separate open-source
`trae-agent` CLI (MIT) — it needs `uv` + a provider key, and
whether it reads `.trae/skills/` or `AGENTS.md` is unverified
(its README does not mention skills discovery).

Kiro is the fourth and last Wave 2 harness. The adapter
(`adapters/kiro/`) maps the three tiers to Kiro's model table —
strong to `claude-opus-5.5` (1M context), default to
`claude-sonnet-5.5` (1M), fast to `claude-haiku-5.5` (1M) —
checked 2026-12-02 from kiro.dev/docs/models/, with the model
IDs as the kebab-case of the display names, proved by Kiro's
own docs (`model: claude-sonnet-4.6` in the custom-agent docs,
`kiro-cli settings chat.defaultModel claude-opus-4.6` in the
headless doc). Sync generates a `.kiro/` view: 316 skills, 123
agents, 35 steering files, and `.kiro/hooks/devpeak.json` —
and no commands directory and no settings file: Kiro has no
project-file command mechanism (the `/` menu pulls from
steering, agents and skills — skills ARE the slash commands),
and Kiro CLI settings live in `~/.kiro/settings/cli.json`.
Kiro reads `AGENTS.md` natively from the project root, so there
is no `KIRO.md`.

Kiro gets its own copies on the same treatment Gemini CLI,
Qoder CLI, Kimi Code CLI, Qwen Code CLI and Trae need: the
skills doc shows SKILL.md starting with `---` frontmatter
carrying `name:` + `description:`, so the shared `.agents/`
copies (leading HTML comment) would fail the frontmatter parse.
The copies carry the generated marker as a YAML comment inside
the frontmatter (the file still starts with `---`). Rules get
`inclusion: always` frontmatter (built by `build_kiro_rule` in
sync) with the marker on line 2 and the rule text unchanged.
Like Qwen and Trae, Kiro **binds** a model from an agent's
`model:` frontmatter field. Unlike every other harness, a Kiro
custom agent loads NEITHER steering NOR skills unless its
`resources:` block names them — sync injects
`file://.kiro/steering/**/*.md` +
`skill://.kiro/skills/**/SKILL.md` into every generated agent
(`add_kiro_resources` in sync), the exact URIs from Kiro's own
agent docs, with the 32-file / 100,000-character cap recorded
as a known limit. The eval matrix grows with it: 316 skills ×
11 harnesses, 3,476 simulated parity cells, and
`eval_matrix.py` checks the Kiro copy against exactly what
sync writes, with a studio test asserting the two agree — the
test also proves every agent's model is one of the three mapped
values, every agent carries its `resources:` block, and every
steering file carries `inclusion: always`.

The hook is a REAL mechanism here, unlike Trae: Kiro's
`.kiro/hooks/devpeak.json` (schema v1) wires one PreToolUse
hook, matcher `write`, to a translator
(`scripts/kiro_hook_translate.py`) that maps Kiro's fs_write /
fs_append / str_replace onto the studio-check `--qoder-hook`
event and passes the exit code straight through (exit 2
blocks, 0 allows). No hook-engine growth: the translator is a
new script, the engine gains zero lines for Kiro — it lives in the
`core/hooks/studio_check/` package now (1,166 lines across 7 modules,
split from the old 1,064-line single file; the 25-line shim no longer
self-WARNs `file-over-1000-lines`), and sync grows by the config-driven
Kiro section only. The fresh-install test proves the wiring
the harness actually uses: the hook file parses as JSON with
version `v1`, exactly one PreToolUse entry, matcher `write`,
naming the translator, timeout 30 s, and Kiro-shaped events
are blocked or allowed exactly like Qoder's — planted-secret
fs_write exits 2, clean fs_write exits 0, fs_append secret
exits 2, str_replace secret exits 2 under all five spellings
the translator accepts (`old_string`/`new_string`,
`old_str`/`new_str`, `old_text`/`new_text`,
`oldStr`/`newStr`, `oldText`/`newText` — the camelCase pair
was proved live in the 2026-12-02 golden run, which also
proved fs_write/fs_append carry the content in `text`, not
`content`), read_file and
delete_file exit 0 without invoking the hook — plus the
assertions that the view carries no commands directory and no
KIRO.md.

The golden run COMPLETED 2026-12-02 (loop complete, release
NOT green): Kiro CLI 3.8.1 installed on Sir's go and Sir
signed in with Builder ID, the loop ran in the real CLI with
the real Kiro model claude-sonnet-4.5 — 32/32 tests green,
live server smoke 5/5, but the review returned NEEDS CHANGES
(2 blocking) and the CHANGELOG records the gate NOT READY; a
fix loop is owed, and the hook translator's live field-name
hole (`text`, `oldStr`/`newStr`) found by the run is fixed
separately with a live re-probe. LLMSwitch cannot
serve it: Kiro documents no base-URL, provider or
third-party-key setting, its auth page lists sign-in only, and
its model list is locked to Kiro's backend. What was provable
without a run IS proved in
`workspace/devpeak-live-tests-proof/wave2-kiro/` (PROOF-LOG.md
+ `kiro-source-check.txt`, `hook-kiro-runs.log`,
`models-check.txt`): the view generates from core/ (sync drift
zero), every skill, agent and steering file parses under
Kiro's frontmatter shape, every agent carries its `model:`
binding and its `resources:` block, and the hook translator
blocks a planted secret and passes clean writes and reads —
and the run itself is recorded in PROOF-LOG §9 there.
The headless path itself is documented and real — `kiro-cli
chat --v3 --no-interactive --trust-all-tools`, prompt as an
argument or piped stdin, `--output-format stream-json`,
`--agent` / `--model` / `--effort`, exit codes 0/1/3/4 — so
once the install + auth exist, the run is a normal headless
run, not a GUI drive. Wave 2 is complete with Kiro: four
harnesses, one at a time, in the order VS Code/Copilot, Qwen,
Trae, Kiro.

## Wave 3 — CodeBuddy, Grok, OpenClaw, Pi, Adal, Hermes

Wave 3 lands six harnesses, one at a time, in the order
CodeBuddy, Grok, OpenClaw, Pi, Adal, Hermes — adapter +
generated view + docs + tests + golden run each, gate green
per harness before the next. The split precedent holds: each
wave's view functions live in their own module
(`scripts/sync_views_wave3.py` for Wave 3, plain sibling
imports, stdlib only), wired into `scripts/sync_harnesses.py`
in landing order.

### CodeBuddy (Wave 3, first)

CodeBuddy is Tencent Cloud's AI coding assistant (CLI
`codebuddy`, alias `cbc`, npm `@tencent-ai/codebuddy-code`
2.188.1, Node 18.20+; also Homebrew
`Tencent-CodeBuddy/tap/codebuddy-code` and a Beta native
installer). The adapter (`adapters/codebuddy/`) maps the three
tiers to the China build's answered models — strong to
`claude-opus-5.5`, default to `claude-sonnet-5.5`, fast to
`deepseek-v4.1-flash` — checked 2026-12-02; the model list is
DYNAMIC per account (read from the vendor `/v3/config` when
signed in, no single official model-list page), so re-pick
from `/model` at build time — the China build and the
international build (workbuddy.ai) list different models, and
the international build's list has NO Claude. Sync generates
a `.codebuddy/` view: 316 skills, 123 subagents, 35 rules, 110
commands, and `.codebuddy/settings.json` — and unlike Kiro and
Trae, CodeBuddy HAS a project-file command mechanism
(`.codebuddy/commands/<name>.md`, invoked `/<name>`, nested
dirs as `/group:command`). CodeBuddy reads `AGENTS.md`
natively when no `CODEBUDDY.md` exists, so there is no
`CODEBUDDY.md`.

CodeBuddy gets its own copies on the same treatment Gemini
CLI, Qoder CLI, Kimi Code CLI, Qwen Code CLI, Trae and Kiro
need: the skills doc shows SKILL.md starting with `---`
frontmatter carrying `name:` + `description:`, so the shared
`.agents/` copies (leading HTML comment) would fail the
frontmatter parse. The copies carry the generated marker as a
YAML comment inside the frontmatter (the file still starts
with `---`). Rules get `alwaysApply: true` frontmatter (built
by `build_codebuddy_rule` in sync) with the marker on line 2
and the rule text unchanged. Like Qwen, Trae and Kiro,
CodeBuddy **binds** a model from a subagent's `model:`
frontmatter field. Sync does NOT inject a `skills:` list into
the generated subagents — a 316-name comma-separated list per
agent is unproven against the CLI's parsing limits and no glob
form is documented for that field, and the main session
auto-invokes skills by description match anyway. The eval
matrix grows with it: 316 skills × 12 harnesses, 3,792
simulated parity cells, and `eval_matrix.py` checks the
CodeBuddy copy against exactly what sync writes, with a studio
test asserting the two agree — the test also proves every
subagent's model is one of the three mapped values, every rule
carries `alwaysApply: true`, the settings file wires the hook
and names the default model, and the view carries no
`CODEBUDDY.md`.

The hook is a REAL mechanism here, unlike Trae: CodeBuddy's
`.codebuddy/settings.json` wires one PreToolUse hook, matcher
`Write|Edit` (a regex over tool names — `Write` matches Write
and NotebookWrite, `Edit` matches Edit and NotebookEdit), to
a translator (`scripts/codebuddy_hook_translate.py`) that maps
CodeBuddy's Write / Edit onto the studio-check
`--qoder-hook` event and passes the exit code straight
through (exit 2 blocks, 0 allows). The model in settings.json
is a plain string (the default tier), not Qwen's
`{"name": ...}` object, and the hook command names the
translator through `$CODEBUDDY_PROJECT_DIR` (the hooks guide's
own project-script form). No hook-engine growth: the
translator is a new script, the engine gains zero lines for
CodeBuddy. The fresh-install test proves the wiring the
harness actually uses: the settings file parses as JSON with
model `claude-sonnet-5.5`, exactly one PreToolUse entry,
matcher `Write|Edit`, naming the translator, timeout 30 s,
and CodeBuddy-shaped events are blocked or allowed exactly
like Qoder's — planted-secret Write exits 2 (content and
`text` spellings), clean Write exits 0, Edit secret exits 2
under all five spellings the translator accepts
(`old_string`/`new_string`, `old_str`/`new_str`,
`old_text`/`new_text`, `oldStr`/`newStr`, `oldText`/`newText`
— Edit's input fields are NOT documented by CodeBuddy, the
hooks reference shows only Write's `{file_path, content}`, so
the live shape is unprobed and every spelling is covered),
NotebookWrite / NotebookEdit secret exit 2, Read and Bash
exit 0 without invoking the hook — plus the assertion that
the view carries no `CODEBUDDY.md`.

The golden run is BLOCKED 2026-12-02: the CodeBuddy CLI is
not installed on the build machine (`which codebuddy` empty,
`~/.local/bin` has no codebuddy, `npm ls -g` empty) and
sign-in via `/login` does not exist; installing needs Sir's
explicit go naming the exact file, and no third-party-model
path has been proved on this machine (the settings doc lists
an `apiKeyHelper`; third-party guides use
`~/.codebuddy/models.json` + `CODEBUDDY_BASE_URL` /
`CODEBUDDY_API_KEY` — unverified here), so a run through
LLMSwitch would prove harness mechanics, NOT the CodeBuddy
model. The headless path itself is documented and real —
`codebuddy -p "prompt"` with `--output-format stream-json`,
`--model`, `--agent` — so once the install + auth exist, the
run is a normal headless run, not a GUI drive. What was
provable without a run IS proved in
`workspace/devpeak-live-tests-proof/wave3-codebuddy/`
(PROOF-LOG.md): the view generates from core/ (sync drift
zero), every skill, subagent, rule and command file parses
under CodeBuddy's frontmatter shape, every subagent carries
its `model:` binding, and the hook translator blocks a planted
secret and passes clean writes and reads.

### Grok (Wave 3, second)

Grok is xAI's coding agent (the `grok` CLI/TUI, Rust, Apache
2.0, npm `@xai-official/grok` 1.0.98, Node 20+; also a shell
installer and a Windows PowerShell installer). The adapter
(`adapters/grok/`) maps the three tiers to the official
models page — strong to `grok-4.7`, default to `grok-4.7`,
fast to `grok-build-0.1` — checked 2026-12-02; the models
page lists exactly one text model (`grok-4.7`, 500K context,
$2.00/1M in / $6.00/1M out, reasoning low/medium/high
(default)/xhigh, knowledge cutoff May 2026), and the Grok
4.7 page calls it "Grok Build: the default model of the
coding agent". `grok-build-0.1` is the dedicated coding model
(256K context, $1/$2 per 1M, early access since 2026-05-19,
in Grok Build's model stack since 2026-11-23) — its price and
context are third-party-reported, so re-verify before citing
them. `grok-4.7 Fast` is the same model on faster infra at
2x rates, only in Cursor and Grok Build, billed through the
plan, NOT on the public API and NOT in the free tier — no
public model id is published, so none is invented. The CLI
examples use the id `grok-build` — what it resolves to is
UNVERIFIED, so it is not a tier value. Sync generates a
`.grok/` view: 316 skills, 123 subagents, 35 rules, 110
commands, and `.grok/hooks/devpeak.json` — and Grok HAS a
project-file command mechanism on the evidence in
`adapters/grok/adapter.yaml` (three third-party references
agreeing on `.grok/commands/<name>.md`, invoked `/<name>`;
xAI's own docs pages document skills-as-commands and
user-level `~/.agents/commands/` discovery, not this dir).
Grok reads `AGENTS.md` natively, so there is no `GROK.md`,
and Grok has no project settings file, so there is no
settings file either — the session model comes from `[models]
default` in `~/.grok/config.toml`, `-m`/`--model`, `/model`,
or `GROK_DEFAULT_MODEL`.

Grok gets its own copies on the same treatment Gemini CLI,
Qoder CLI, Kimi Code CLI, Qwen Code CLI, Trae, Kiro and
CodeBuddy need: the skills doc shows SKILL.md starting with
`---` frontmatter carrying `name:` + `description:`, so the
shared `.agents/` copies (leading HTML comment) would fail
the frontmatter parse. The copies carry the generated marker
as a YAML comment inside the frontmatter (the file still
starts with `---`). Rules are plain Markdown with NO
frontmatter — Grok STRIPS frontmatter such as globs or
`alwaysApply` rather than applying it, so there is no
`alwaysApply` builder. Unlike Qwen, Trae, Kiro and CodeBuddy,
whether Grok binds a model from a subagent's `model:`
frontmatter field is UNVERIFIED from the official docs —
sync writes the line on the Kimi precedent and the test pins
the line's presence, not a binding claim; the per-agent knob
Grok documents is `effort` (`low`/`medium`/`high`/`xhigh`/
`max`), and core agents declare no effort, so sync writes
none. Sync does NOT inject a `skills:` list into the
generated subagents — no such field is documented for Grok
agent definitions, and the main session auto-invokes skills
by description match anyway. The eval matrix grows with it:
316 skills × 13 harnesses, 4,108 simulated parity cells, and
`eval_matrix.py` checks the Grok copy against exactly what
sync writes, with a studio test asserting the two agree — the
test also proves every subagent's `model:` is one of the three
mapped values, every rule is plain Markdown with no
frontmatter, the hook file wires the hook, and the view
carries no `GROK.md` and no settings file.

The hook is a REAL mechanism here, unlike Trae: Grok's
`.grok/hooks/devpeak.json` wires one PreToolUse hook, matcher
`Write|Edit|write|search_replace` (a regex over tool names —
the Claude names are mapped to Grok's automatically, so
NotebookWrite / NotebookEdit are caught too, and the native
`write` / `search_replace` tools are named explicitly because
the regex is case-sensitive in the CodeBuddy precedent), to a
translator (`scripts/grok_hook_translate.py`) that maps
Grok's camelCase Write / Edit / `write` / `search_replace`
onto the studio-check `--qoder-hook` event and passes the
exit code straight through (exit 2 blocks, 0 allows). The
hook command names the translator through
`$GROK_WORKSPACE_ROOT` (the hooks doc's own env list), and
project hooks require `/hooks-trust` on first open. The
translator caps its engine call at 25 s inside the 30 s hook
timeout, and `failClosed: true` is deliberately NOT set — the
studio's translators are fail-open by design. No hook-engine
growth: the translator is a new script, the engine gains zero
lines for Grok. The fresh-install test proves the wiring the
harness actually uses: the hook file parses as JSON with
exactly one PreToolUse entry, matcher
`Write|Edit|write|search_replace`, naming the translator
through `$GROK_WORKSPACE_ROOT`, timeout 30 s, and Grok-shaped
events are blocked or allowed exactly like CodeBuddy's —
planted-secret Write exits 2 (content and `text` spellings),
clean Write exits 0, Edit secret exits 2 under all five
spellings the translator accepts (`old_string`/`new_string`,
`old_str`/`new_str`, `old_text`/`new_text`, `oldStr`/`newStr`,
`oldText`/`newText` — Grok's hooks doc shows only a
Bash-matcher example, so the live shape is unprobed and every
spelling is covered), native `write` / `search_replace`
secret exit 2, `read_file` and `bash` exit 0 without invoking
the hook, and a snake_case Write secret exits 2 (the fallback
for a Claude-shaped event) — plus the assertions that the
view carries no `GROK.md` and no settings file.

The golden run is BLOCKED ON SIGN-IN 2026-12-02: the Grok CLI is installed
on the build machine (npm `@xai-official/grok` 1.0.98,
2026-12-02 18:29 on Sir's go, verified `/usr/bin/grok`) but
sign-in via browser OAuth (`grok login --device-code`) or
`XAI_API_KEY` does not exist — a headless probe the same day
was refused by the CLI itself (`Error: Not signed in`, exit
1) — and no third-party-model path has been proved on this
machine (Grok natively supports custom / BYOK models in
`~/.grok/config.toml` — unverified here), so
a run through LLMSwitch would prove harness mechanics, NOT
the Grok model. The headless path itself is documented and
real — `grok -p "prompt"` with `--output-format
plain/json/streaming-json`, `-m/--model`, `-s/--session-id`,
`--always-approve`, `--cwd`, `--prompt-file`, `--max-turns`,
`-c` to resume — so once the install + auth exist, the run is
a normal headless run, not a GUI drive. What was provable
without a run IS proved in
`workspace/devpeak-live-tests-proof/wave3-grok/`
(PROOF-LOG.md): the view generates from core/ (sync drift
zero), every skill, subagent, rule and command file parses
under Grok's frontmatter shape, every subagent carries its
`model:` line, every rule is plain Markdown with no
frontmatter, and the hook translator blocks a planted secret
and passes clean writes and reads.

### OpenClaw (Wave 3, third)

OpenClaw is the open-source AI agent gateway (Node, MIT,
github.com/openclaw/openclaw, openclaw.ai — npm `openclaw`
2026.12.1, Node 24 recommended, 22.14+ LTS; also a shell
installer, a Windows Hub app and a PowerShell installer).
It is a different KIND of harness from the CLI coding
agents: one Gateway process connects chat apps (Discord,
Telegram, WhatsApp, Signal, Slack, iMessage, Google Chat,
Matrix, Teams, Zalo, WebChat) to AI coding agents, and out
of the box it runs the bundled Pi binary in RPC mode. The
Control UI is at http://127.0.0.1:18789/ and config lives
at `~/.openclaw/openclaw.json` (JSON5). The adapter
(`adapters/openclaw/`) maps the three tiers to the official
docs — strong to `anthropic/claude-opus-5-5`, default to
`anthropic/claude-sonnet-5-5`, fast to
`anthropic/claude-haiku-5-5` — checked 2026-12-02; Anthropic
is the default provider, refs are always `provider/model`,
a fresh Anthropic onboard picks `anthropic/claude-opus-5-5`,
and with no model configured at all the built-in fallback
is `openai/gpt-6-astra`. `anthropic/claude-fable-5-1` is a
current Anthropic ref in the docs with no tier assigned.
No prices are listed anywhere — OpenClaw's own docs say
"Model prices change often, so this page does not list
them". Sync generates a `skills/` view only: 316 skills —
no agent, command, rule, settings or hook file, because
OpenClaw has none of those surfaces. Agents are config
roster entries (`agents.entries.<id>`, created with
`openclaw agents add <id> --workspace <dir> --model
<provider/model>`; the old `agents.list` array is retired
and fails validation), each with its own workspace,
AGENTS.md, SOUL.md, USER.md, IDENTITY.md, MEMORY.md and
daily notes; subagents are spawned with `sessions_spawn`
(caps under `agents.defaults.subagents`: `maxSpawnDepth`
1–5, `maxChildrenPerAgent` 1–20, `maxConcurrent`,
`runTimeoutSeconds`, `archiveAfterMinutes`; `model`
defaults to the parent's). The per-agent `model:` binding
IS verified at config level — the multi-agent docs show
per-agent models binding in config (alex →
`anthropic/claude-opus-5-5`, mia →
`anthropic/claude-haiku-5-5`), and `sessions_spawn`
accepts a per-spawn `model` override — but there is no
agent file to write it into, so sync writes NO agent files
and NO `model:` line anywhere; the tier resolution lives in
`adapters/openclaw/models.yaml` for the roster setup.
OpenClaw reads `AGENTS.md` natively as the first bootstrap
file, injected in every session including subagents, so
there is no `OPENCLAW.md`, and there is no `.openclaw/`
dir and no `openclaw.json` at the project root — config is
global.

OpenClaw gets its own copies on the same treatment Gemini
CLI, Qoder CLI, Kimi Code CLI, Qwen Code CLI, Trae, Kiro,
CodeBuddy and Grok need: the skills doc shows SKILL.md
starting with `---` frontmatter carrying `name:` +
`description:` (on line 1, no blank lines before it — any
YAML error silently prevents loading), and the parser
supports single-line frontmatter keys only, so the shared
`.agents/` copies (leading HTML comment) would fail the
frontmatter parse. The copies carry the generated marker
as a YAML comment inside the frontmatter (the file still
starts with `---`). They live in the HIGHEST-precedence
skill root, `<workspace>/skills` — above
`<workspace>/.agents/skills`, `~/.agents/skills`,
`~/.openclaw/skills`, bundled skills and
`skills.load.extraDirs` — so they win on a name clash with
the shared view anyway. `.openclaw/skills/` is NOT a
documented root (only one third-party article claims it),
so no view is written there. Rules reach OpenClaw only as
the `AGENTS.md` roster (all 35 names + one-liners under
`## Rules`), NOT as full text — a recorded gap, not a
hidden one; the full text lives in `core/rules/` and the
shared `.agents/rules/` view, read on demand. Commands
have no file surface either, and command names do NOT
match skill names 1:1 (measured: 94 of the 110 command
names are not skill dir names — e.g. `/brief` runs
`agent:producer` + `skill:project-brief`), so the loop
runs by following the chain in `AGENTS.md`: every core
command is a chain (`agent:<name>` + `skill:<name>` steps)
and every skill a chain names exists in `skills/`. The
eval matrix grows with it: 316 skills × 14 harnesses,
4,424 simulated parity cells, and `eval_matrix.py` checks
the OpenClaw copy against exactly what sync writes, with
a studio test asserting the two agree — the test also
proves every skill parses under OpenClaw's frontmatter
shape, the tier table maps three tiers to three distinct
`provider/model` values, the view carries no `.openclaw/`,
no `OPENCLAW.md`, no `openclaw.json` and no translator
script, and every `skill:` ref in every command chain
resolves to a dir in `skills/`.

The hook is a git pre-commit check, like Trae, Zed and
Codex — NOT a real hook mechanism. OpenClaw's internal
hooks are directories with `HOOK.md` + `handler.ts` under
`<workspace>/hooks/` (or `~/.openclaw/hooks/`, or the
bundled hooks), enabled explicitly with `openclaw hooks
enable <name>` — and they fire ONLY on gateway lifecycle
events (`command:new`, `command:reset`, `command:stop`,
`message:received`, `message:sent`,
`session:compact:before/after`, `agent:bootstrap`,
`gateway:startup/shutdown`, and the rest). There is NO
tool-call event in that list — no Write/Edit event to
match against, no exit-code blocking protocol for a tool
call — so there is no hook file to copy and no translator
to write. Blocking a tool call needs a typed plugin hook
(`api.on(...)` in plugin code), which is a separate build,
not a generated file. The fresh-install test proves the
wiring the harness actually uses: the view carries no
`.openclaw/`, no `openclaw.json`, no `OPENCLAW.md` and no
translator script, and the pre-commit install (shim +
package byte-identical) blocks a staged secret and passes
a clean file.

The golden run is BLOCKED 2026-12-02: OpenClaw is not
installed on the build machine (`which openclaw` empty,
`~/.local/bin` has no openclaw, `npm ls -g` empty, no
`~/.openclaw/`) and sign-in via a provider API key
(`ANTHROPIC_API_KEY`) or a Claude CLI login does not exist;
installing needs Sir's explicit go naming the exact file,
and no third-party-model path has been proved on this
machine (OpenClaw is provider-agnostic by design, so an
OpenAI-compatible endpoint could serve it — unverified
here), so a run through LLMSwitch would prove harness
mechanics, NOT the OpenClaw model. The headless path
itself is documented and real — `openclaw agent --agent
main --message "..."` with `--model`, `--thinking`,
`--timeout`, `--json`, `--session-id`, `--local` for an
embedded one-shot run — so once the install + auth exist,
the run is a normal CLI run, not a GUI drive. What was
provable without a run IS proved in
`workspace/devpeak-live-tests-proof/wave3-openclaw/`
(PROOF-LOG.md): the view generates from core/ (sync drift
zero), every skill parses under OpenClaw's frontmatter
shape (316/316), every `skill:` ref in every command chain
resolves to a dir in `skills/`, and the pre-commit hook
blocks a staged secret and passes a clean file.

### Pi (Wave 3, fourth)

Pi is Earendil Inc.'s open-source terminal coding agent
(the `pi` CLI, MIT, github.com/earendil-works/pi — moved
from `badlogic/pi-mono` in May 2026 — npm
`@earendil-works/pi-coding-agent` 1.7.0, Node 22.19+; also
a shell installer and a Nix flake). The adapter
(`adapters/pi/`) maps the three tiers to Pi's own catalog
(pi.dev/models) — strong to
`anthropic/claude-opus-5.5`, default to
`anthropic/claude-sonnet-5.5`, fast to
`anthropic/claude-haiku-5.5` — checked 2026-12-02; refs
are always `provider/modelId`, all three 1M context,
$4/$20, $2/$10, $0.10/$0.50 per 1M in/out. Sync generates
a `.pi/` view: 316 skills, 123 agents, 110 prompt
templates, `.pi/settings.json` and the
`.pi/extensions/devpeak-secret-scan.ts` extension — and NO
rules dir, because Pi has no native rules mechanism (rules
reach it only as the `AGENTS.md` roster). Pi reads
`AGENTS.md` natively, so there is no `PI.md`. Pi HAS a
project-file command mechanism — prompt templates in
`.pi/prompts/<name>.md`, invoked `/<name>` — so the view
carries a prompts count, and the loop runs by invoking the
template of the same name, or by following the chain in
`AGENTS.md` where a command's Chain table names skills
(measured 2026-12-02: 94 of the 110 command names are not
skill dir names, so there is no same-name skill fallback
for those).

Pi gets its own copies on the same treatment Gemini CLI,
Qoder CLI, Kimi Code CLI, Qwen Code CLI, Trae, Kiro,
CodeBuddy, Grok and OpenClaw need: the skills doc shows
SKILL.md starting with `---` frontmatter carrying `name:` +
`description:` (description is REQUIRED — files without it
are not loaded; descriptions are capped at 1024 chars), so
the shared `.agents/` copies (leading HTML comment) would
fail the frontmatter parse. The copies carry the generated
marker as a YAML comment inside the frontmatter (the file
still starts with `---`). The subagent example reads agent
files the same way (Markdown with YAML frontmatter,
`name:` + `description:` required — files missing either
are skipped). Rules are NOT copied at all — there is no
`.pi/rules/` to copy into. Unlike Grok, Pi's per-agent
`model:` binding IS verified from the official source: the
shipped subagent example's `index.ts` passes the agent
file's `model:` as `--model` to the child `pi` process
(L531–535), and `tools:` as `--tools <csv>` — so the test
pins the line AND the binding. But the agent view has a
dependency no other harness has: Pi core has NO built-in
subagent tool, so the `.pi/agents/` files are only live
when the subagent example extension (or an equivalent) is
installed AND the dispatching prompt passes `agentScope`
`"project"` or `"both"` (a per-call tool parameter,
default `"user"`; project agents need trust + a confirm
dialog unless the project dir is trusted). Sync does NOT
inject a `skills:` list into the generated agents — no such
field is documented for Pi agent files, and the subagent
inherits the session's skills. The eval matrix grows with
it: 316 skills × 15 harnesses, 4,740 simulated parity
cells, and `eval_matrix.py` checks the Pi copy against
exactly what sync writes, with a studio test asserting the
two agree — the test also proves every agent's `model:` is
one of the three mapped values with all three tiers used,
every prompt-template file parses, every skill description
is under the 1024-char cap (longest 227 chars, 0 over —
measured during landing), the settings file names the
default model + provider, the extension file wires the
translator on `tool_call`, and the view carries no `PI.md`
and no `.pi/rules/`.

The hook is a REAL mechanism here, unlike Trae: Pi's
`.pi/extensions/devpeak-secret-scan.ts` is a TypeScript
extension, auto-discovered from `.pi/extensions/`
(project, trusted), registering `pi.on("tool_call", ...)`
for `write` / `edit` and spawning
`scripts/pi_hook_translate.py` with the event as JSON on
stdin (exit 2 blocks, 25 s spawn cap, 20 s engine cap).
Pi's fail-safe is that a `tool_call` handler error BLOCKS
the tool ("tool_call errors block the tool" — extensions
doc), so the extension never throws: every failure path
returns undefined (allow), preserving the studio's
fail-open translator design. The translator maps Pi's
`write` / `edit` onto the studio-check `--qoder-hook`
event: Write content from `content` with `text` as a
fallback, Edit from the `{path, edits: [{oldText,
newText}]}` array (one engine call per entry — the engine
verifies each Edit's old text against the target file, so
joining entries would make the joined old text match no
file and the check would be skipped) plus the flat old/new
spellings under all five forms the translator accepts.
The extension is NOT listed in `.pi/settings.json`
(auto-discovered — listing it risks a double load). The
fresh-install test proves the wiring the harness actually
uses: the extension file names the translator, the
`tool_call` event and the block shape, the settings file
names the default model + provider, the view carries no
`PI.md` and no `.pi/rules/`, and Pi-shaped events are
blocked or allowed exactly like Grok's — planted-secret
write exits 2 (content and `text` spellings), clean write
exits 0, edit via the `edits` array secret exits 2
(including a secret in the second entry), edit flat secret
exits 2 under all five spellings, and `read`, `bash` and
`grep` exit 0 without invoking the hook — plus the
assertions that the view carries no `PI.md` and no
`.pi/rules/`.

The golden run is BLOCKED 2026-12-02: the Pi CLI is not
installed on the build machine (`which pi` empty, no
`~/.pi/`, the global npm list is empty) and sign-in via
`/login` (subscription or API key) or provider env vars
does not exist; installing needs Sir's explicit go naming
the exact file, and no third-party-model path has been
proved on this machine (Pi supports custom
OpenAI-compatible endpoints via `models.json` —
unverified here), so a run through LLMSwitch would prove
harness mechanics, NOT the Pi model. The headless path
itself is documented and real — `pi -p "prompt"` with
`--model`, `--continue`, `/model`, `/thinking`, `/reload`
— so once the install + auth exist, the run is a normal
headless run, not a GUI drive. What was provable without
a run IS proved in
`workspace/devpeak-live-tests-proof/wave3-pi/`
(PROOF-LOG.md): the view generates from core/ (sync drift
zero), every skill, agent and prompt-template file parses
under Pi's frontmatter shape, every agent carries its
`model:` line with all three tiers used, the settings file
names the default model + provider, the extension file
wires the translator, and the hook translator blocks a
planted secret and passes clean writes and reads.

### Adal (Wave 3, fifth)

Adal is SylphAI's terminal coding agent (the `adal` CLI,
commercial, named after Ada Lovelace — site adal.sylph.ai,
docs docs.sylph.ai, community repo
github.com/SylphAI-Inc/adal-cli — the repo is the community
home for the CLI, not the CLI source). The name is
ambiguous and three different tools share it: this harness
is (1) SylphAI's AdaL; (2) ADL, the Agent Definition
Language (`adl` / @inference-gateway/adl-cli), a generator
that turns an agent.yaml manifest into an A2A agent server
— a different tool, a different binary; (3) Ada's adacli
(docs.ada.cx), a CLI for a customer-support AI Agent's
Knowledge and Playbooks — also unrelated. The adapter
(`adapters/adal/`) maps the three tiers to AdaL's own
models page (docs.sylph.ai/getting-started/models/) —
strong to `anthropic-claude-opus-5-5`, default to
`anthropic-claude-sonnet-5-5`, fast to
`openai-gpt-6-luna` — checked 2026-12-02; refs are
`provider-model` slugs with a hyphen, NOT `provider/model`,
1M / 1M / 1.1M context, and no per-model prices are listed
on the models page, so none are claimed. Sync generates a
`.adal/` view: 316 skills — and NO agents dir, NO commands
dir, NO rules dir and NO settings file, because none of
those surfaces is documented for AdaL (see
`adapters/adal/adapter.yaml`). Adal reads `AGENTS.md`
natively, on every turn, so there is no `ADAL.md`. Adal has
NO documented project agent-file dir — subagents are
built-in delegation (v0.9.1 blog: fast cheap models for
context gathering), configured with the interactive
`/subagent` command — so sync writes no agent files and no
`model:` line anywhere, and whether a subagent's model can
be pinned per agent is UNVERIFIED: the tier resolution
lives only in `adapters/adal/models.yaml` for `/model` and
`-m`. Adal has NO documented custom slash-command dir
(built-ins only), so the loop runs by following the chain
in `AGENTS.md` — every core command is a chain
(`agent:<name>` + `skill:<name>` steps) and every skill a
chain names exists in `.adal/skills/` (measured 2026-12-02:
94 of the 110 command names are not skill dir names, so
there is no same-name skill fallback for those — and the
OpenClaw/Pi landings' recorded 85 does not reproduce under
any of the three matching definitions tried; see the Adal
proof log §7). Skills load on demand when a task matches,
or are listed and triggered with `/skills`.

Adal gets its own copies on the same treatment Gemini CLI,
Qoder CLI, Kimi Code CLI, Qwen Code CLI, Trae, Kiro,
CodeBuddy, Grok, OpenClaw and Pi need: AdaL skills are
"compatible with Claude Code skills" — "You can use any
Claude Code skill repository with AdaL" — and every Claude
Code skill file carries `---` frontmatter with `name:` +
`description:`, so the shared `.agents/` copies (leading
HTML comment) would fail the frontmatter parse. The copies
carry the generated marker as a YAML comment inside the
frontmatter (the file still starts with `---`). OPEN ITEM:
the skills doc's own example omits the `---` fences — the
`---` shape is used here on the Claude Code compatibility
evidence; if the real CLI rejects it, the view must be
rebuilt to the doc's bare shape. Rules are NOT copied at
all — there is no `.adal/rules/` to copy into. The eval
matrix grows with it: 316 skills × 16 harnesses, 5,056
simulated parity cells, and `eval_matrix.py` checks the
Adal copy against exactly what sync writes, with a studio
test asserting the two agree — the test also proves the tier
table maps three tiers to three distinct provider-model
slugs (no slash), the hook template is a valid JSON
PreToolUse snippet wiring the translator, the view carries
no `ADAL.md` and no `.adal/agents/`, `.adal/commands/`,
`.adal/rules/`, `.adal/settings.json` or `.adal/tools.py`,
and every `skill:` ref in every command chain resolves to
a dir in `.adal/skills/` — 107 distinct refs, 110 commands.

The hook is a REAL mechanism here, unlike Trae: a
PreToolUse entry in the USER's `~/.adal/settings.json`
(matcher `create_file|replace_by_string|rewrite_file|
edit_file`, timeout 30 s), running
`scripts/adal_hook_translate.py` with the event as JSON on
stdin (exit 2 blocks, 25 s engine cap). AdaL loads hooks
from user settings only — project and plugin hook scopes
are not available — so the hook ships as
`adapters/adal/hooks-settings.json.tmpl`, a snippet the user
merges into `~/.adal/settings.json` and NOT as a generated
file; sync writes no hook file, and the template is only
live once merged and Adal is restarted. AdaL itself is
fail-open on hook failure ("Script failures and timeouts
are intentionally fail-open: they do not block the agent"),
so the translator never throws: every failure path allows,
preserving the studio's fail-open translator design. The
translator maps AdaL's `create_file` / `rewrite_file` /
`replace_by_string` / `edit_file` onto the studio-check
`--qoder-hook` event: Write content from `content` with
`text` as a fallback, Edit from the `{edits: [{oldText,
newText}]}` array (one engine call per entry — the engine
verifies each Edit's old text against the target file, so
joining entries would make the joined old text match no
file and the check would be skipped) plus the flat old/new
spellings under all five forms the translator accepts.
`delete_lines` is deliberately NOT in the matcher (a
deletion carries no new content, so no secret can be
introduced by it). The fresh-install test proves the wiring
the harness actually uses: the template parses as JSON and
names the matcher, the translator and the timeout, the view
carries no `ADAL.md` and no `.adal/agents/`,
`.adal/commands/`, `.adal/rules/` or `.adal/settings.json`,
and Adal-shaped events are blocked or allowed exactly like
Grok's and Pi's — planted-secret create_file exits 2
(content and `text` spellings), clean create_file exits 0,
rewrite_file secret exits 2, replace_by_string secret exits
2 under all five spellings, edit_file secret exits 2, edit
via the `edits` array secret exits 2 (including a secret in
the second entry), and `read_file`, `bash` and
`delete_lines` exit 0 without invoking the hook.

The golden run is BLOCKED 2026-12-02: the Adal CLI is not
installed on the build machine (`which adal` empty, no
`~/.adal/`, the global npm list is empty) and sign-in via
browser OAuth on first run (or `/byoak` keys) does not
exist; installing needs Sir's explicit go naming the exact
file (the native installer from the AdaL site — the npm
package is NOT a live route, its own description says AdaL
is no longer distributed through npm), and no
third-party-model path has been proved on this machine
(AdaL supports BYOAK via `/byoak`, optionally with your own
endpoint — unverified here), so a run through LLMSwitch
would prove harness mechanics, NOT the Adal model. The
headless path itself is documented and real — `adal -q
"prompt"` / `--prompt` with `--output`, `-m`/`--model`,
`--permission-mode`, `--yolo`, `--system-prompt-file`,
`--resume` — so once the install + auth exist, the run is
a normal headless run, not a GUI drive. What was provable
without a run IS proved in
`workspace/devpeak-live-tests-proof/wave3-adal/`
(PROOF-LOG.md): the view generates from core/ (sync drift
zero), every skill file parses under Adal's frontmatter
shape, the tier table maps three tiers to three distinct
provider-model slugs, the hook template wires the
translator, and the hook translator blocks a planted secret
and passes clean writes and reads.

### Hermes (Wave 3, sixth)

Hermes is Nous Research's Hermes Agent (the `hermes` CLI,
open-source, MIT — site hermes-agent.nousresearch.com,
docs hermes-agent.nousresearch.com/docs/, repo
github.com/NousResearch/hermes-agent). The name is
ambiguous and three different things share it: this harness
is (1) Nous Research's Hermes Agent; (2) Hermes-4 — Nous
Research's own model family (Hermes-4-70B, Hermes-4-405B),
served through the Nous Portal — the SAME org's
chat/reasoning models, but the official docs warn they are
NOT recommended for use inside Hermes Agent
("chat/reasoning models, not tool-call-tuned ... for agent
work, pick a frontier agentic model") — so no tier maps to
a Hermes-4 model; (3) Meta's Hermes — the JavaScript engine
for React Native — unrelated, no agent, no CLI. The adapter
(`adapters/hermes/`) maps the three tiers to the official
run-with-Nous-Portal guide §5 ("Pick the model you
actually want") — strong to
`anthropic/claude-opus-4.6`, default to
`anthropic/claude-sonnet-4.6`, fast to
`deepseek/deepseek-v3.2` — checked 2026-12-02; refs are
`provider/model` slugs with a slash. No context sizes and
no per-model prices are claimed (the Portal pages name no
per-model table). Sync generates a `.hermes/` view: 316
skills — and NO agents dir, NO commands dir, NO rules dir
and NO settings file, because none of those surfaces is
documented for Hermes (see
`adapters/hermes/adapter.yaml`). Hermes reads `AGENTS.md`
natively, at session start (first match wins: `.hermes.md`
-> `AGENTS.override.md` -> `AGENTS.md` -> `CLAUDE.md` ->
`.cursorrules`), so there is no `HERMES.md` — and a
`.hermes.md` must NEVER be generated: it outranks
`AGENTS.md` and would shadow the constitution. Hermes has
NO documented project agent-file dir — subagents are
anonymous `delegate_task` children (no `role` parameter),
routed by ONE global setting, `delegation.provider` /
`delegation.model` in `~/.hermes/config.yaml` — so sync
writes no agent files and no `model:` line anywhere, and
whether a per-agent model can be pinned is UNVERIFIED: the
tier resolution lives only in
`adapters/hermes/models.yaml` for `model.default` (session)
and `delegation.model` (subagents). Bots ARE the
named-agent surface, but their model pin lives in a user
profile dir under `~/.hermes/profiles/<name>/`, created via
the Desktop New Agent dialog — sync writes no bot
profiles. Hermes has NO documented custom slash-command dir
(custom slash commands come from plugins; every installed
skill IS a slash command, up to 5 chained), so the loop
runs by following the chain in `AGENTS.md` — every core
command is a chain (`agent:<name>` + `skill:<name>` steps)
and every skill a chain names exists in `.hermes/skills/`
(measured 2026-12-02: 94 of the 110 command names are not
skill dir names, so there is no same-name skill fallback
for those — and the OpenClaw/Pi landings' recorded 85 does
not reproduce under any of the three matching definitions
tried; see the Adal proof log §7). Skills load on demand
when a task matches, or are triggered directly as slash
commands (`/skill-name`).

Hermes gets its own copies on the same treatment Gemini CLI,
Qoder CLI, Kimi Code CLI, Qwen Code CLI, Trae, Kiro,
CodeBuddy, Grok, OpenClaw, Pi and Adal need: Hermes skills
are SKILL.md files starting with `---` frontmatter carrying
`name:` + `description:` (the only two required fields),
and the loader's validator requires `---` as the first
bytes, so the shared `.agents/` copies (leading HTML
comment) would fail the frontmatter parse. The copies carry
the generated marker as a YAML comment inside the
frontmatter (the file still starts with `---`). The view is
FLAT (`.hermes/skills/<name>/SKILL.md`) — the skills doc's
"Project-Local Skills" lists the project dirs with NO
required category level (skills are addressed by relative
path; a category folder is optional nesting) and the core
skills carry no category field, so none is invented. Rules
are NOT copied at all — there is no `.hermes/rules/` to
copy into. One gate: project skills need one `hermes skills
trust` in the repo before they load (trust is stored in
`skills.trusted_project_dirs`; cron / API / ACP never
auto-trust) — without it the skills never load, silently.
The eval matrix grows with it: 316 skills × 17 harnesses,
5,372 simulated parity cells, and `eval_matrix.py` checks
the Hermes copy against exactly what sync writes, with a
studio test asserting the two agree — the test also proves
the tier table maps three tiers to three distinct
`provider/model` slugs (a slash), the hook template is the
expected five-line YAML pre_tool_call snippet wiring the
translator with timeout 30 and NO `fail_closed`, the view
carries no `HERMES.md`, no `.hermes.md`, no
`.hermes/agents/`, `.hermes/commands/`, `.hermes/rules/`,
`.hermes/settings.json` or `.hermes/config.yaml`, and every
`skill:` ref in every command chain resolves to a dir in
`.hermes/skills/` — 107 distinct refs, 110 commands.

The hook is a REAL mechanism here, unlike Trae: a
`pre_tool_call` entry in the USER's `~/.hermes/config.yaml`
(matcher `write_file|patch`, timeout 30 s), running
`scripts/hermes_hook_translate.py` with the event as JSON on
stdin (exit 2 blocks, 25 s engine cap). Hermes loads shell
hooks from the profile config.yaml only — there is no
project hook file — so the hook ships as
`adapters/hermes/hooks-config.yaml.tmpl`, a snippet the user
merges into `~/.hermes/config.yaml` and NOT as a generated
file; sync writes no hook file, and the template is only
live once merged, the first-use consent is approved
(recorded in `~/.hermes/shell-hooks-allowlist.json`), and
the session is restarted. Hermes itself is fail-open on
hook failure ("malformed JSON, ordinary non-zero exit codes,
and timeouts fail open by default"), so the translator never
throws: every failure path allows, preserving the studio's
fail-open translator design — and `fail_closed: true` is
deliberately NOT set in the template (Hermes HAS the
option, unlike Adal, but the studio's translators are
fail-open by design). The translator maps Hermes's
`write_file` / `patch` onto the studio-check `--qoder-hook`
event: Write content from `content` with `text` as a
fallback, Edit from the `{edits: [{oldText, newText}]}`
array (one engine call per entry — the engine verifies each
Edit's old text against the target file, so joining entries
would make the joined old text match no file and the check
would be skipped) plus the flat old/new spellings under all
six forms the translator accepts. `terminal` is deliberately
NOT in the matcher (a terminal call carries a shell command,
not file content, and the studio's hook checks write/edit
content only). The fresh-install test proves the wiring the
harness actually uses: the template is the expected
five-line hooks block and names the matcher, the translator
and the timeout, the view carries no `HERMES.md`, no
`.hermes.md` and no `.hermes/agents/`, `.hermes/commands/`,
`.hermes/rules/`, `.hermes/settings.json` or
`.hermes/config.yaml`, and Hermes-shaped events are blocked
or allowed exactly like Grok's, Pi's and Adal's —
planted-secret write_file exits 2 (content and `text`
spellings), clean write_file exits 0, patch secret exits 2
under all six spellings, patch via the `edits` array secret
exits 2 (including a secret in the second entry), a
camelCase-envelope write secret exits 2, and `read_file`
and `terminal` exit 0 without invoking the hook. One open
item, recorded in `adapters/hermes/adapter.yaml`: the hook
command's subprocess cwd is NOT stated in the docs — the
template's relative path assumes the hook runs from the
session's project directory; if the real CLI runs hooks
from another cwd, use the absolute path to the checkout and
re-prove with `hermes hooks test pre_tool_call
--for-tool write_file`.

The golden run is BLOCKED 2026-12-02: the Hermes CLI is not
installed on the build machine (`which hermes` empty, no
`~/.hermes/`) and sign-in via Nous Portal OAuth (`hermes
setup --portal`) or provider API keys in `~/.hermes/.env`
does not exist; installing needs Sir's explicit go naming
the exact file (the POSIX source installer from the Hermes
site — there is no npm package and no PyPI route in the
official install guide), and no third-party-model path has
been proved on this machine (Hermes supports custom
OpenAI-compatible endpoints via `custom_providers` in
config.yaml and `delegation.base_url` / `api_key` / `model`
— unverified here), so a run through LLMSwitch would prove
harness mechanics, NOT the Hermes model. The headless path
itself is documented and real — `hermes chat -q "prompt"` /
`--query` with `-m`/`--model`, `--provider`, `--toolsets`,
`-s`/`--skills`, and `hermes -z <prompt>` as the scripted
one-shot — so once the install + auth exist, the run is a
normal headless run, not a GUI drive. What was provable
without a run IS proved in
`workspace/devpeak-live-tests-proof/wave3-hermes/`
(PROOF-LOG.md): the view generates from core/ (sync drift
zero), every skill file parses under Hermes's frontmatter
shape, the tier table maps three tiers to three distinct
`provider/model` slugs, the hook template wires the
translator, and the hook translator blocks a planted secret
and passes clean writes and reads. Wave 3 is complete with
Hermes: six harnesses, one at a time, in the order
CodeBuddy, Grok, OpenClaw, Pi, Adal, Hermes.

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
32 rules, the hook engine (now 25 checks), PeakShield, and the eval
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
`/instincts` `/summary` commands wired to them. Phase 7 then made PeakShield full:
18 Security skills, the security-director plus 6 security agents, the
user-project scan mode (`--project`), the full provenance record, the
fixture suite grown to 15 checks, and the release gate made real —
`/release` runs it, the release-standards rule states it, and CI runs it
on every tag. Phase 8 then added the Context Engine and the Research
system: 16 Research skills and 5 context skills, the research-lead,
researcher and context-engineer agents, the research-standards rule
(35 rules total, three over the plan's 32), the research-first gate in
`/spec` and `/plan`, the context-pack format and
`scripts/peak_context.py` and `scripts/peak_research.py`, the `/context`
and `/research` commands wired, and the hook grown to 25 checks. Phase 9
then added Ship and operate: 24 Ship-family skills and 8 ship agents,
14 Docker + CI + nginx templates, `scripts/peak_ship.py` (deploy,
verify, roll back, self-test), the `/docker` and `/ci` commands wired
— no command fronts a later phase now — and the ship commands chained
to the new crew. Phase 10 then added Mobile + AI depth: 16 Mobile
skills and 20 AI and LLM skills, 6 AI + product agents, 22 mobile and
AI templates, `scripts/peak_rag.py` (index, ask, eval, self-test) with
a 10-question eval set over the studio's own docs, and the `/mobile`
`/ai-feature` `/golden` `/team-mobile` `/team-ai` commands wired to
the new crew. Phase 11 then made the Security depth executable:
2 new skills (`pentest-run`, `supply-chain-sign`), 4 depth
templates, `scripts/peak_security.py` (review, review-all,
pentest, sign, verify, self-test), the 12 worked examples in
`examples/`, the C1–C10 compliance checklist, and the
`/pentest-prep` `/compliance` `/shield` `/deps`
`/security-review` commands chained to the depth. Phase 12 then made
the studio document itself and connect: the Docs and handover (16),
Growth and product (12), and Integrations (8) families, the Docs +
process roster completed (technical-writer, api-documenter,
scaffolder, prototyper, estimator), the template library finished to
180 starting points in 13 groups, and the `/readme` `/docs`
`/api-docs` `/handover` `/adr` `/onboarding` `/faq` commands wired to
the new crew — proven by a stranger test: a feature shipped following
only the public docs, with every gap the test found fixed in the
repo. Phase 13 then made evals at scale: the coverage audit (196 of
320, 124 missing), the golden-run matrix (191 skills × 3 harnesses,
573 simulated cells), the context budget as a gate (only exception:
studio-help), the 990-check studio-tests suite, the removal log, and
the published eval report with the scoreboard. Phase 14 then made
the release: the fresh-install test (clone 4.5 s, gate 54.2 s, all
four harness installs PASS, slowest 1.0 s against the 5-minute
budget), the Codex pre-commit no-op fixed, all 12 examples cleaned
and re-run (84 tests, 0 fail), the community files, the head-to-head
published (star counts checked live on 1 Dec 2026), the changelog
and announcement with the true coverage, and the v1.0.0 tag created
locally. The Phase 2 remainder has begun — slice 1 finished the
Prototype family (12/12: the 6 plan-named skills plus 6 slots the
plan left unnamed, named in the slice), slice 2 the Build
backend family (30/30: the 7 plan-named skills still missing plus
17 slots the plan left unnamed, named in the slice), proven by a
loans API built from the 24 new skills alone (16/16 checks green),
and slice 3 the Build frontend family (28/28: the 7 plan-named
skills still missing plus 16 slots the plan left unnamed, named in
the slice), proven by a loans dashboard built from the 23 new
skills alone and rendered in a real browser (8/8 contract tests,
13/13 rendered checks), and slice 4 the Start and plan family
(22/22: the 10 plan-named skills still missing plus 8 slots the plan
left unnamed, named in the slice), proven by the full Start-and-plan
loop run on monthly statements and one sprint executed end to end
(8/8 tests green), and slice 5 the Data family
(20/20: the 7 plan-named skills still missing plus 10 slots the plan
left unnamed, named in the slice, plus the 5 missing Data agents),
proven by the whole Data loop on a real local PostgreSQL 16
(migration + rollback + re-apply, seed twice, quality gate catching
3 planted bad rows, index audit 58.2 ms → 0.45 ms, import
reconciled 1,184 + 12 + 4, ETL sums reconciled, backup restored
with identical counts, failover rehearsal 4 s). Next slices take the remaining ~30 missing skills family
by family — then the
harness waves (Gemini CLI, Qoder, Kimi Code, Zed, then VS
Code/Copilot, Qwen, Trae, Kiro, then CodeBuddy, Grok, OpenClaw, Pi,
Adal, Hermes), each with a golden run in that harness, not just a
folder. Each new skill follows
the same shape — see
`CONTRIBUTING.md` for the rules on adding one, and the "Adding a command"
section there for commands.
