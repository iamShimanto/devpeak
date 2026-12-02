# Getting started with DevPeak

DevPeak is an open-source AI development studio. One install turns the
harness you already use into a small software team that plans, builds,
tests, reviews and ships real development work. This guide gets you from
clone to a shipped feature in about five minutes.

## 1. Pick your harness

- **Claude Code** — see [INSTALL-CLAUDE-CODE.md](INSTALL-CLAUDE-CODE.md)
- **Codex** — see [INSTALL-CODEX.md](INSTALL-CODEX.md)
- **Google Antigravity** — see [INSTALL-ANTIGRAVITY.md](INSTALL-ANTIGRAVITY.md)
- **Gemini CLI** — see [INSTALL-GEMINI-CLI.md](INSTALL-GEMINI-CLI.md)
- **Qoder** — see [INSTALL-QODER.md](INSTALL-QODER.md)
- **Kimi Code CLI** — see [INSTALL-KIMI-CODE.md](INSTALL-KIMI-CODE.md)
- **Zed** — see [INSTALL-ZED.md](INSTALL-ZED.md)
- **VS Code / GitHub Copilot** — see [INSTALL-VS-CODE.md](INSTALL-VS-CODE.md)
- **Qwen Code CLI** — see [INSTALL-QWEN-CODE.md](INSTALL-QWEN-CODE.md)
- **Trae** — see [INSTALL-TRAE.md](INSTALL-TRAE.md)
- **Kiro** — see [INSTALL-KIRO-CODE.md](INSTALL-KIRO-CODE.md)
- **CodeBuddy** — see [INSTALL-CODEBUDDY.md](INSTALL-CODEBUDDY.md)
- **Grok** — see [INSTALL-GROK.md](INSTALL-GROK.md)
- **OpenClaw** — see [INSTALL-OPENCLAW.md](INSTALL-OPENCLAW.md)
- **Pi** — see [INSTALL-PI.md](INSTALL-PI.md)
- **Adal** — see [INSTALL-ADAL.md](INSTALL-ADAL.md)
- **Hermes** — see [INSTALL-HERMES.md](INSTALL-HERMES.md)
- **Cursor / OpenCode** — see [INSTALL-CURSOR-OPENCODE.md](INSTALL-CURSOR-OPENCODE.md)

Every harness reads the same shared core. Only the folder the files live
in, the model names and the hook wiring differ — see
[HARNESS-MAP.md](HARNESS-MAP.md) for the full map.

## 2. Run the 5-minute quickstart

Use the MVP proof stack: Next.js + Node, PostgreSQL, pnpm. Open your
project in your harness and run:

### The loop

1. `/start` — say the goal in one sentence, for example "a task tracker
   with login, lists and due dates". The producer asks the stack and
   constraints, then writes the brief.
2. `/brief` — the producer turns the goal into a one-page brief.
3. `/spec` — the technical director turns the brief into a spec: data
   model, API contract, tasks and risks.
4. `/crud` + `/page` — the developers build it task by task, one module at a time:
   route, service, repository, schema and test.
5. `/tdd` — the test engineer builds the behaviour test-first.
6. `/review` — the code reviewer checks the change for correctness,
   security basics, readability and test coverage.
7. `/release` — the release skill prepares the changelog, version and deploy
   checklist. **The Shield gate runs first:** `python3 scripts/peak_shield.py`
   must be green, or the security-director grants a written, dated, owned
   exception — a red Shield result blocks the tag.
8. `/shield` — before a release, scan your own project the same way the
   studio scans itself: `python3 scripts/peak_shield.py --project <path>`
   flags hidden instructions, over-broad permissions, secrets, and unsafe
   defaults, with file + line + reason and no secret ever printed back.
9. `/deploy` — deploy the reviewed change with the deploy checklist:
   gates, build from the reviewed tag, migrations before the switch,
   live check, record. A failed live check rolls back — see
   [SHIP.md](SHIP.md). For a small service, the same order runs locally
   with `python3 scripts/peak_ship.py deploy --version <v> --source
   ./build --port <port>`: the version installs under
   `.devpeak/ship/releases/<v>/`, the `current` link switches, the
   service starts, and the health check proves it. A bad version fails
   health and rolls back to the previous version on its own.

That loop is the whole studio: brief to shipped, following the same rules
every time. The full list of 110 commands lives in
[COMMANDS.md](COMMANDS.md).

## 3. Learn the workflow

[WORKFLOWS.md](WORKFLOWS.md) explains each skill in the loop, what it
needs and what "done" means. The full skill catalogue is 227 skills
after the Build backend slice and grows to 320 in the Grand Plan v6; the shape never changes.
Commands drive the studio on purpose: 110 slash commands in 7 groups after
Phase 5, each chaining named agents and skills into one run — see
[COMMANDS.md](COMMANDS.md) for the one-page list. The docs system
itself — the 16 Docs and handover skills, the 12 Growth and product
skills, the 8 Integrations skills, and the 180 templates — is
explained in [DOCS.md](DOCS.md).

## 4. Know the rules

Thirty-five rules are always on after Phase 8: coding-standards,
test-standards, security-baseline, git-workflow, frontend-code, api-code,
database-code, typescript-standards, python-standards, go-standards, php-standards, rust-standards,
cache-code, queue-code, e2e-standards, eval-standards, prototype-code,
secrets-handling, privacy-baseline, module-structure, naming,
pr-standards, release-standards, env-and-secrets, error-handling,
observability, logging-standards, performance-budget, seo-baseline,
documentation, accessibility-baseline, admin-and-config, ai-code,
memory-etiquette, and research-standards.
They live in `core/rules/` and are copied into every
harness view. No agent may override them.

Two rules matter most on day one:

- **Never commit secrets.** The hook blocks a write that contains a
  secret-like string. Keep real secrets in environment variables and
  commit a `.env.example` with placeholder names only.
- **Never hand-edit a generated file.** `.claude/`, `.agents/`,
  `.codex-plugin/`, `AGENTS.md` and `CLAUDE.md` are generated by
  `scripts/sync_harnesses.py`. Change `core/`, re-run sync, commit both.

## 5. End every session with a summary

When the work stops, run `/summary`. The studio writes
`.devpeak/memory/sessions/YYYY-MM-DD-<slug>.md` from the session log —
goal, decisions with reasons, files changed, tests run, open risks with
owners. A first summary looks like this:

```markdown
# Session 2026-12-01 — task-tracker

## Goal

Ship the task tracker with login, lists and due dates. Reached: yes.

## Decisions

- Deploys go through git pull on the server only (reason: a hand copy
  served the old build twice).

## Files changed

- `src/tasks/list.ts` — list page with overdue sorting.
- `src/tasks/form.ts` — create form with validation.

## Tests

- 10/10 tests pass (8 CRUD + 2 test-first).

## Open risks

- Rate limit untested (owner: you).
```

The next session reads it before planning — with `/recall` — so it does
not re-argue the decisions or re-make the mistakes. That is Peak Memory;
see [MEMORY.md](MEMORY.md) for the full guide.

## 6. Research before you build, pack before a long run

Before a spec cites anything the studio has not used, run `/research`:

```
/research — a queue for the task tracker: BullMQ or a Postgres table?
```

The research-lead writes the brief (one question per unfamiliar item),
the researcher checks the current official docs (docs-check), and
evidence-pack assembles the citation pack the spec may cite — source
URL, version, date checked, verifying skill. The spec then cites the
pack, never memory. A spec whose unfamiliar items have no citations is
refused by the research-first gate — run it on a spec file directly:

```bash
python3 scripts/peak_research.py gate --spec design/spec.md
```

Before a long run, pack the context it needs with `/context` instead of
pasting whole files into the run:

```bash
python3 scripts/peak_context.py pack build \
  --files design/spec.md src/tasks/service.ts \
  --pin-text "Decision: deploys go through git pull on the server only" \
  --budget 4000 --slug tasks
```

The pack holds pins (decisions, contracts, test results), summaries
(one per file), filed exploration output, and what was left out. The
old way — full skills plus whole files pasted — costs far more for the
same answer: for the three research skills above, descriptions-first
costs 176 tokens against 3,583 for full loads, and the pack costs 217
against 476 for the two files pasted whole — 4,059 tokens down to 393,
a 90.3% saving, measured by `peak_context.py compare` in the Phase 8
proof run. Prune on a schedule and before every long run — a prune keeps
every pinned item and records itself in the pack's history. See
[CONTEXT-ENGINE.md](CONTEXT-ENGINE.md) and [RESEARCH.md](RESEARCH.md).

## 7. Build a mobile screen and a RAG feature

A mobile screen starts with `/mobile`:

```
/mobile — a loans list screen: loading, content, empty, and error states
```

The screen is built from the mobile-screen template in the project's
stack, checked against the navigation map, wired to the state map and
the API client, and proven by the mobile-testing skill in all four
states — including the offline path: write offline, reconnect, watch
the queue drain. The proof run for Phase 10 did exactly this for a
loans list screen, and its logic runs 10/10 tests with Node. See
[MOBILE.md](MOBILE.md).

An AI feature starts with `/ai-feature` — prompt, evals, and
guardrails first, then the endpoint:

```
/ai-feature — a loan summary: three lines, and never an invented number
```

For a RAG feature, index the documents and ask — no model call, no
external service, just retrieval over plain files:

```bash
python3 scripts/peak_rag.py index --docs docs/
python3 scripts/peak_rag.py ask --query "How do I deploy?"
python3 scripts/peak_rag.py eval --eval-set core/ai/rag-eval-set.json --docs docs/
```

`ask` prints the ranked chunks with file, line, score, and snippet.
`eval` runs an eval set — questions with expected source files — and
exits 1 on any failure. A question the documents cannot answer
returns "I do not know", never an invented answer. See [AI.md](AI.md).

## 8. Run a security review

A security review starts with `/shield` — the scan plus the full
review:

```
/shield — review the saas-starter example
```

Or run the tool directly. One example, with the checklist result
per check:

```bash
python3 scripts/peak_security.py review --example saas-starter
```

All 12 worked examples, plus the studio-level signing check:

```bash
python3 scripts/peak_security.py review-all
```

The scripted pentest for one example — it boots the server and
runs the black-box checks from the example's
`PENTEST-TARGETS.json`:

```bash
python3 scripts/peak_security.py pentest --example api-only
```

Each check prints PASS or FAIL with its evidence. The proof run for
Phase 11 did exactly this: review-all 12/12 PASS, the pentest
green on all 9 server examples, and a planted-hole test on a copy
of saas-starter — a secret, an over-broad permission, and an
unauthenticated endpoint — failing the review naming C1 and C5,
then passing again after the fix. The pentest is scripted checks
against a local server, not a live external test — book one with
`/pentest-prep` before a real launch. See [SECURITY.md](SECURITY.md).

## 9. Write the README with /readme

After any change that moves a command, a step, or a number in the
README, run `/readme`:

```
/readme — refresh the README after the loans list endpoint landed
```

The technical-writer reads the repo as it is — the router for the
endpoints, the test files for the test counts, the scripts for the
commands — rewrites the README from that evidence, and the
doc-review skill checks every claim in the result before it is
saved. The proof run for Phase 12 did exactly this for a loans
list endpoint: the README it wrote listed the endpoint, the test
command, and the test count, and a stranger ran every command in
it from a clean checkout — all green. The README template is
`core/templates/readme.md`; the full docs system is in
[DOCS.md](DOCS.md).

## 10. Prove a skill with /golden

Before you trust a new skill — or before you claim one works — run
its golden run with `/golden`:

```
/golden — prove the build-component skill against its golden run
```

The eval-engineer reads the skill's golden run (fixed input,
expected output, pass criteria, cost, context), runs the skill
against the input, and grades the output against the pass criteria.
A skill that fails its golden run twice is deleted or rewritten,
not patched a third time — the two-loss rule, recorded in
[core/shield/REMOVAL-LOG.md](../core/shield/REMOVAL-LOG.md). The
full eval system — the golden-run matrix across all three harnesses,
the 1074-check studio-tests suite, the enforced context budget, and
the published report with the true counts — is in
[EVALS.md](EVALS.md).

## 11. Next steps

- Read the [FAQ](FAQ.md) — including what v1 does not do yet.
- Read [FUTURE-STUDIOS.md](FUTURE-STUDIOS.md) to see where the studio
  grows next: design, content, marketing and business studios on the
  same skeleton.
- If you want to contribute, read `CONTRIBUTING.md` in the repo root.
