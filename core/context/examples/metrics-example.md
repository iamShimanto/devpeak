# Metrics example

Two records the Context Engine keeps: the per-run log in a user
project, and the per-skill table for the studio itself. Both use the
same token estimate — characters divided by 4 — and both say so.

## Per-run log — `.devpeak/context/metrics/runs.jsonl`

One JSON object per line, appended by `peak_context.py record`:

```json
{"skill": "crud-module", "context": 1240, "mode": "packed", "result": "pass", "date": "2026-12-01"}
{"skill": "crud-module", "context": 8120, "mode": "full", "result": "pass", "date": "2026-11-30"}
{"skill": "studio-help", "context": 6952, "mode": "full", "result": "pass", "date": "2026-12-01"}
```

The two `crud-module` lines are the point of the log: the same skill,
the same result, one run at 8,120 tokens (full files pasted) and one
at 1,240 (packed). The packed run cost about a sixth of the full run
for the same pass. `studio-help` is the studio's one honest
over-budget skill — it lists the whole roster, so its size is the
roster itself, and it is flagged, not hidden.

## Per-skill table — `scripts/context-metrics.json`

Written by `peak_context.py measure` over `core/skills/`, checked by
`run_evals.py`. One row per skill:

```json
{
  "budget": 2000,
  "estimate": "characters divided by 4",
  "skills": [
    {"name": "crud-module", "full_tokens": 1925, "description_tokens": 48, "over_budget": false},
    {"name": "studio-help", "full_tokens": 6952, "description_tokens": 52, "over_budget": true}
  ]
}
```

- `full_tokens` — the tokens to load the whole skill file.
- `description_tokens` — the tokens to load the description only.
  This is what a run pays when it scans the catalogue first and
  loads full skills only on a match.
- `over_budget` — true when `full_tokens` is over the 2,000-token
  budget. Over-budget skills are listed in the CI report, and the
  context-prune skill owns the fix.
