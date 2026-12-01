## What this changes

<!-- One paragraph: the job, not the file list. -->

## How I tested it

<!-- The exact commands and their results. A new skill, agent or rule
needs a check that proves it — see CONTRIBUTING.md. Paste the output,
not just "tests pass". -->

```bash
python3 scripts/sync_harnesses.py
python3 scripts/validate_core.py
python3 scripts/peak_shield.py
python3 scripts/run_evals.py
```

## Checklist

- [ ] `core/` changed, generated views re-synced and committed with the core change (never hand-edited a generated file)
- [ ] No harness model names in `core/` — agents name only a `model_tier`
- [ ] No secrets, API keys or credentials of any kind
- [ ] CHANGELOG.md updated under `[Unreleased]`
- [ ] New content has its proof: a golden run, a test, or a worked run
- [ ] Docs updated in the same step (README, guides, getting-started) if behaviour, names or commands moved

## Notes

<!-- Anything a reviewer should know: trade-offs, what you deliberately
left out, follow-ups. -->
