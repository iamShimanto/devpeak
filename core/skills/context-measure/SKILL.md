---
name: context-measure
description: Measure the context a run or a skill used — record it per run, report the top users, and flag what is over budget; use it after every golden run and whenever a run's cost is in question.
invoked-by: model
cost: low
---

## Purpose

What is not measured grows quietly. This skill measures the
context a run or a skill used, records it, and reports it: the
per-run log in the user's project (`.devpeak/context/metrics/
runs.jsonl`), the per-skill table for the studio
(`scripts/context-metrics.json`), and the CI report that lists the
top users with the over-budget skills flagged. The estimate is
characters divided by 4, and the skill says so everywhere — an
estimate, honestly labelled, beats a precise number nobody can
reproduce.

Measurement is not a judgement. A run that used a lot of context
may have needed it; the report says what it used, and the
context-prune skill decides what to do about it. The measure
skill's job is that the number exists, is recorded, and is visible.

## Inputs

- The run or the skill to measure.
- `scripts/peak_context.py` — `record` for a run, `measure` for
  the skill table, `report` for the top users.
- The policy (`core/context/POLICY.md`) for the budgets.

## Steps

1. Decide what is being measured: one run (its pack plus the
   skills it loaded) or one skill (its file, full load, and its
   description, descriptions-first).
2. Record the run with `peak_context.py record --skill <name>
   --context <tokens> --mode full|packed --result pass|fail`: one
   JSON line in `metrics/runs.jsonl`. The mode matters — a packed
   run and a full run with the same result are not the same cost.
3. Measure the skill table with `peak_context.py measure --out
   scripts/context-metrics.json`: one row per skill, full tokens,
   description tokens, over-budget flag. The file is generated,
   never hand-edited.
4. Report the top users with `peak_context.py report --metrics
   scripts/context-metrics.json`: the biggest skills, the biggest
   runs, and every over-budget item, with its number. The report
   prints; it does not block — visibility is the point, and the
   prune owns the fix.
5. Compare with the last measurement where one exists. A skill
   whose size jumped sharply after a change is reviewed before it
   merges, the same as a failing test would be — the eval-standards
   rule says so.
6. Hand the numbers to the run's record: the golden run carries its
   context in its `Context:` line, and the eval carries the cost
   beside the result.

## Outputs

- The per-run record: skill, context used, mode, result, date.
- The per-skill table: full tokens, description tokens,
  over-budget flag per skill.
- The report: top users and over-budget items, with numbers.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The run passed, its cost does not matter." | A run that passes at ten times the context it needed is a different decision from a run that passes cheaply. Cost is part of quality. |
| "The estimate is rough, so measuring is pointless." | A rough estimate that is the same everywhere is comparable everywhere. That is what a measurement is for. |
| "Nobody reads the metrics." | Nobody reads metrics that are never reported. The report is the reading. |
| "The skill is big because the job is big." | Then the report says so, with the number, and the prune decides whether the size is earned or bloat. |

## Red flags

- A golden run with no context recorded.
- A run recorded without its mode (full or packed).
- A metrics file hand-edited instead of generated.
- A size jump after a change with no review.
- An over-budget skill with no prune planned.

## Golden run

- **Input:** the loans golden run (crud-module, packed) and the
  studio's skill table.
- **Expected output:** the run recorded as 1,240 tokens, mode
  packed, result pass; the table lists all skills with full and
  description tokens; the report names the top five users and flags
  one over-budget skill (studio-help, about 6,950 tokens) with its
  recorded reason.
- **Pass criteria:** run recorded with mode and result, table
  covers every skill, report lists top users and flags the
  over-budget skill, numbers reproducible from the files.
- **Cost:** low — one record, one table, one report.
- **Context:** ~1172 tokens to load the full skill; ~46 tokens descriptions-first.

## Done means

- [ ] The run is recorded with skill, context, mode, and result.
- [ ] The table covers every skill on disk.
- [ ] The report lists the top users and flags over-budget items.
- [ ] A size jump after a change is reviewed before merging.
- [ ] The golden run carries its context in its `Context:` line.
