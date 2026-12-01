# Docs — how the studio documents itself

DevPeak's docs are the product of Phase 12: the studio documents its
own work the same way it expects a user project to be documented. This
guide explains the docs system — the skills, the commands, the
templates — and how to use it on your own project.

## The docs skills

Sixteen Docs and handover skills cover every document a project
needs. Each one is a workflow, not a blank page: it reads the code,
writes the document, and proves it true.

| Skill | What it writes | Proved by |
| --- | --- | --- |
| `readme` | The README | A stranger runs the commands in it from clean |
| `api-docs` | The API reference | One example per endpoint runs against the router |
| `changelog` | The changelog entry for a release | Breaking changes first, each with its migration step |
| `user-guide` | The user guide | Every step works from clean, as a user |
| `handover-doc` | The maintainer handover | Half done named with file and line |
| `doc-sync` | The fixes that keep docs true | The hook stays green after the change |
| `adr-writer` | One ADR | Decision, alternatives, consequences, reversal condition |
| `runbook` | A runbook for one operation | A stranger runs it; a check after each step |
| `doc-review` | A review of one document | Every claim checked, graded findings, a verdict |
| `doc-structure` | The docs structure | Every question a reader can ask has a named home |
| `migration-guide` | The guide across a breaking change | Steps in order, rollback beside each risky step |
| `tutorial-writer` | One tutorial | Proved from clean, steps with expected results |
| `release-notes-writer` | The release notes | Written in the users' language |
| `contribution-guide` | The contribution guide | A stranger's first change lands following only it |
| `glossary-writer` | The glossary | Every term, one meaning, checked against the code |
| `support-docs` | The FAQ and the support page | Ordered by how often users ask |

Three lines the skills keep explicit, because the names are close:

- **`changelog` writes this project's changelog. `changelog-scan`
  reads an upstream project's changelog** — different direction,
  different skill.
- **`handover-doc` is the maintainer handover. `session-handover`
  is the next-session note** — different reader, different lifetime.
- **`runbook` covers any operation. `restore-runbook` and
  `incident-runbook` are the two named cases** — the generic skill
  points at them, it does not replace them.

## The commands

Seven commands drive the docs work. Each one chains named agents
and skills into one run:

| Command | Chain |
| --- | --- |
| `/readme` | technical-writer + readme + doc-review |
| `/docs` | technical-writer + doc-structure + doc-sync + doc-review |
| `/api-docs` | api-documenter + api-docs + doc-review |
| `/handover` | producer + handover-doc |
| `/adr` | technical-director + adr-writer |
| `/onboarding` | technical-writer + contribution-guide + onboarding-flow |
| `/faq` | technical-writer + support-docs |

Run `/readme` after any change that moves a command, a step, or a
number in the README. Run `/docs` after any change that moves a
file the docs describe. Run `/api-docs` after any endpoint changes.
The `documentation` rule states it plainly: README stays true, docs
change with code, examples run, no dead links.

## The workflow: write the README first, keep it true

1. **Write the README from the repo as it is** (`/readme`):
   what it is, how to install it, the quickstart, how it is
   organised. Every claim checked against the repo — no command
   that was never run, no number that was never measured.
2. **Write the API reference from the router** (`/api-docs`):
   every endpoint, its parameters, its responses, its errors, one
   example per endpoint that runs.
3. **Write the user guide by using the feature as a user**
   (`/user-guide` through the technical-writer): the steps, the
   expected results, the common mistakes.
4. **Write the runbook for every operation that can fail**
   (`/runbook` through the technical-writer): steps in order, a
   check after each step, a fix for each failure — proved by a
   stranger running it.
5. **Keep it true** (`/docs`): every change that moves a file,
   a command, or a number fixes the docs in the same step. The
   hook blocks a commit that leaves a stale doc reference, and
   `doc-review` grades a document claim by claim before it ships.
6. **Hand it over** (`/handover`): when the maintainer changes,
   the handover names what is done, what is half done with file
   and line, what is fragile, and the next step as a command.

## Growth and integrations, in brief

The same phase added two more families, wired to the same commands
and the same proof bar. Twelve Growth and product skills
(`analytics-setup`, `seo-audit`, `landing-optimise`, `pricing-page`,
`onboarding-flow`, `feedback-loop`, `funnel-analysis`,
`experiment-design`, `retention-plan`, `launch-checklist`,
`competitor-watch`, `activation-metric`) make the product grow on
purpose: measure first, change one thing, record the result. Eight
Integrations skills (`payment-integrate`, `maps-integrate`,
`storage-integrate`, `oauth-integrate`, `webhook-consume`,
`api-client-gen`, `email-integrate`, `search-integrate`) connect one
provider at a time, proved against the provider's test mode or
sandbox before anything ships. The Growth crew is the
product-analyst and the growth-engineer; the Integrations crew is
the backend-developer, the frontend-developer, and the
auth-engineer. No new commands — the growth work runs through
`/onboarding`, `/faq`, and the feature commands.

## Templates — the index

180 templates in 13 groups, each a genuinely distinct starting
point with when-to-use and when-not-to-use notes. Copy one into
your project and fill it in — that is what it is for. The counts
are the Grand Plan v6 §12 targets, reached exactly; the validator
refuses a template in two groups, an ungrouped template, and a
total under 180, and the evals run a template-coverage global.

### briefs + specs — 14 templates

- `brief`
- `spec`
- `bug-report`
- `pr`
- `discovery-notes`
- `feasibility-report`
- `scope-statement`
- `user-story`
- `acceptance-criteria`
- `spike-report`
- `estimation-sheet`
- `risk-register`
- `stakeholder-map`
- `sprint-plan`

### ADRs + contracts — 12 templates

- `adr`
- `api-contract`
- `data-contract`
- `service-contract`
- `sla`
- `error-contract`
- `auth-contract`
- `event-contract`
- `webhook-contract`
- `migration-contract`
- `interface-contract`
- `versioning-policy`

### modules + endpoints — 24 templates

- `module`
- `api-endpoint`
- `crud-endpoint`
- `search-endpoint`
- `auth-endpoint`
- `webhook-endpoint`
- `file-upload-endpoint`
- `pagination-spec`
- `filter-spec`
- `error-response`
- `service-layer`
- `repository`
- `queue-job`
- `cron-job`
- `middleware-spec`
- `validator-spec`
- `dto-spec`
- `event-handler`
- `cache-layer`
- `rate-limit-spec`
- `background-worker`
- `api-versioning`
- `graphql-resolver`
- `websocket-channel`

### components + forms — 22 templates

- `component`
- `form`
- `button`
- `input-field`
- `modal-dialog`
- `data-table`
- `card-layout`
- `navigation-bar`
- `sidebar-layout`
- `toast-notification`
- `loading-state`
- `empty-state`
- `error-boundary`
- `search-bar`
- `filter-panel`
- `pagination-controls`
- `tabs-panel`
- `accordion`
- `dropdown-menu`
- `date-picker`
- `file-input`
- `settings-form`

### data + migrations — 14 templates

- `migration`
- `schema-design-doc`
- `seed-data`
- `index-plan`
- `query-plan`
- `data-export`
- `data-import`
- `etl-pipeline-doc`
- `backup-schedule`
- `data-retention`
- `audit-log-spec`
- `soft-delete-spec`
- `multi-tenant-spec`
- `data-dictionary`

### mobile screens — 12 templates

- `mobile-screen`
- `mobile-navigation-map`
- `mobile-offline-sync-plan`
- `mobile-push-notification`
- `mobile-store-listing`
- `mobile-app-release-checklist`
- `mobile-deep-link-map`
- `mobile-error-states`
- `mobile-form`
- `mobile-theme`
- `mobile-api-client`
- `mobile-test-plan`

### AI features — 10 templates

- `llm-feature-spec`
- `rag-pipeline`
- `prompt-template`
- `eval-set`
- `guardrail-policy`
- `model-comparison`
- `ai-cost-budget`
- `agent-spec`
- `ai-incident-runbook`
- `llm-endpoint-contract`

### tests + evals — 16 templates

- `test-plan`
- `performance-budget`
- `unit-test-plan`
- `integration-test-plan`
- `e2e-test-plan`
- `contract-test-plan`
- `load-test-plan`
- `smoke-test-plan`
- `visual-regression-plan`
- `mutation-test-plan`
- `flaky-test-report`
- `coverage-report`
- `test-data-plan`
- `golden-run-record`
- `eval-report`
- `accessibility-test-plan`

### Docker + CI + nginx — 14 templates

- `dockerfile`
- `docker-compose`
- `ci-workflow`
- `nginx-config`
- `deploy-checklist`
- `rollback-plan`
- `health-check`
- `monitoring-dashboard`
- `incident-runbook`
- `env-audit`
- `logging-config`
- `backup-restore`
- `on-call-handover`
- `compose-override`

### docs + release — 16 templates

- `readme`
- `changelog`
- `release-notes`
- `user-guide-doc`
- `api-reference`
- `tutorial`
- `migration-guide-doc`
- `contribution-guide-doc`
- `code-of-conduct`
- `security-policy`
- `support-page`
- `faq-doc`
- `glossary-doc`
- `architecture-overview`
- `decision-log`
- `release-checklist`

### security + incidents — 10 templates

- `threat-model`
- `pentest-runbook`
- `compliance-report`
- `supply-chain-record`
- `security-review`
- `auth-review`
- `secrets-policy`
- `incident-postmortem`
- `vulnerability-report`
- `data-breach-plan`

### memory + instincts — 6 templates

- `session-summary`
- `project-memory`
- `instinct`
- `memory-search-result`
- `handover`
- `incident-memory`

### research + reports — 10 templates

- `research-brief`
- `docs-check-report`
- `compare-options`
- `source-verify-report`
- `benchmark-scan`
- `changelog-scan`
- `context-pack`
- `research-handover`
- `evidence-pack`
- `research-report`

## How the studio's own docs are checked

- `scripts/validate_core.py` checks the three families, the Docs +
  process roster, the template groups at target, the command
  wirings, and the distinction lines between the close-named skills.
- `scripts/run_evals.py` runs the per-skill evals for all 203 skills
  and a template-coverage global: 180 templates in 13 groups, all
  at target.
- `scripts/peak_shield.py` scans every new file; a BLOCK finding
  stops the change.
- CI runs the template-coverage step on every run, alongside the
  validator and the evals.
- The proof for this phase is the stranger test: a feature shipped
  following only the public docs, with every gap the test found
  fixed in the repo. See the Phase 12 section in the
  [README](../README.md) for the result.
