# Evals

Every skill in DevPeak carries a golden run — a fixed input, the
expected output, and the pass criteria. The eval harness,
`scripts/run_evals.py`, is the system that checks those golden runs
exist and that the catalogue around them is sound. It is the Phase 4
slice of the eval system in the Grand Plan v6; the live-harness eval —
actually running each golden run through Claude Code, Codex, and
Antigravity and judging the output — still needs a real harness run.

## What it checks

For every skill in `core/skills/`, without running any AI harness:

1. Frontmatter is valid: `name` equals the directory name,
   `description` present, `invoked-by` in {user, model, both},
   `cost` in {low, medium, high}.
2. A golden-run section is present.
3. Skip-excuses, red-flags, and done-checklist sections are present.
4. Every `core/templates/<name>.md` path mentioned in the skill body
   exists.
5. Every `core/skills/<name>/` path mentioned in the skill body
   exists.
6. Every relative `.md` link resolves.

Then the global checks, run as subprocesses:

- `scripts/validate_core.py` — structure, naming, links, no harness
  model names in `core/`.
- `scripts/sync_harnesses.py` twice — the generated views
  (`.claude/`, `.agents/`, `.codex-plugin/`, plus `AGENTS.md` and
  `CLAUDE.md`) must hash identically, proving zero sync drift.
- `core/hooks/studio-check.py` over the repo — the 25 hook checks.
- `scripts/peak_shield.py` — the studio scans itself clean.
- `scripts/peak_memory.py self-test` — the memory CLI proves its own
  flow in a fresh temp dir.
- `scripts/peak_context.py self-test` — the context CLI proves its
  own flow in a fresh temp dir.
- `scripts/peak_research.py self-test` — the research-first gate
  proves itself in a fresh temp dir.
- `scripts/peak_ship.py self-test` — the ship tool proves its own
  flow in a fresh temp dir: a good version deploys, a bad version
  fails health and rolls back on its own, a manual rollback returns
  to the good version.
- `scripts/peak_rag.py self-test` — the RAG tool proves its own flow
  in a fresh temp dir: index, ask, eval, and a question the docs
  cannot answer returning nothing.
- `scripts/peak_rag.py eval --eval-set core/ai/rag-eval-set.json
  --docs docs/` — the RAG eval set: ten questions about the studio's
  own docs, each with the doc file the answer must come from; a
  question passes when its expected source is in the top 5 retrieved
  chunks.
- The context-metrics check — `scripts/context-metrics.json` must
  match what `peak_context.py measure` produces now, cover every
  skill on disk, and the top context users are printed so a bloated
  skill is visible in CI.
- `scripts/peak_shield.py --test-fixtures`, `--check-provenance`,
  and a per-skill provenance coverage check.
- `scripts/peak_security.py self-test` — the security-review tool
  proves its own flow in a fresh temp dir: a clean example passes,
  a planted secret, an over-broad permission, and an
  auth-disabled server each fail the review naming the check, sign
  then verify passes, verify fails on a tampered file.
- `scripts/peak_security.py review-all` — the full Shield +
  security review pass on all 12 worked examples, plus the
  studio-level signing check; exits 1 if any example or the
  signing check fails. It boots the example servers, so it needs
  Node — CI sets Node up before the eval step.
- `docs/COMMANDS.md` lists all 110 commands.
- The template-coverage global — 180 templates in 13 groups, every
  group at its Grand Plan v6 §12 target, no template in two groups,
  no ungrouped template, total at or over 180. The check is the
  same data `validate_core.py` uses (`scripts/validate_data.py`
  `TEMPLATE_GROUPS`), so the two cannot drift apart.

## Usage

```bash
python3 scripts/run_evals.py
```

Output is one line per skill — `EVAL <skill>: PASS|FAIL (cost: <tier>)`
with a failure reason on FAIL lines — then the global lines and a
summary, `EVALS: X/Y skills passed`. Exit 1 on any failure.
Standard library only.

## Cost and context

Every eval run records the skill's `cost` tier beside its result.
Cost is part of quality: a skill that works but costs ten times what
it should is a different decision from a skill that works cheaply.
Since Phase 8, every golden run also records the context it used —
the tokens to load the full skill, and the tokens descriptions-first —
in a `Context:` line, and the per-skill table lives in
`scripts/context-metrics.json`, checked by the harness. A skill over
the 2,000-token full-load budget is listed in the CI report, not
deleted on the spot: the prune owns the fix. The full cost record —
tokens and time per harness — comes with the live-harness evals in
Phase 13.

## The two-loss rule

A skill that loses its eval twice — fails its golden run on two
separate runs after a fair fix attempt — is deleted or rewritten from
scratch, not patched a third time. Eval losses are published, not
hidden: the loss, the input, and the wrong output go into the skill's
notes. See the `eval-standards` rule in `core/rules/`.

## In CI

The eval harness runs on every pull request
(`.github/workflows/validate.yml`). A failing skill, or a failing
global check, fails the PR.
