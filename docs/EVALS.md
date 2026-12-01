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

Then four global checks, run as subprocesses:

- `scripts/validate_core.py` — structure, naming, links, no harness
  model names in `core/`.
- `scripts/sync_harnesses.py` twice — the generated views
  (`.claude/`, `.agents/`, `.codex-plugin/`, plus `AGENTS.md` and
  `CLAUDE.md`) must hash identically, proving zero sync drift.
- `core/hooks/studio-check.py` over the repo — the 24 hook checks.
- `scripts/peak_shield.py` — the studio scans itself clean.

## Usage

```bash
python3 scripts/run_evals.py
```

Output is one line per skill — `EVAL <skill>: PASS|FAIL (cost: <tier>)`
with a failure reason on FAIL lines — then the global lines and a
summary, `EVALS: X/Y skills passed`. Exit 1 on any failure.
Standard library only.

## Cost

Every eval run records the skill's `cost` tier beside its result.
Cost is part of quality: a skill that works but costs ten times what
it should is a different decision from a skill that works cheaply.
The full cost record — tokens and time per harness — comes with the
live-harness evals in Phase 13.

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
