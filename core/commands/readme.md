---
name: readme
description: "Write or refresh the project's README: what it is, how to run it, how to test it; use it when a project starts and whenever the README stops being true."
cost: low
model_tier: fast
group: memory-docs
---

## Purpose

Write or refresh the project's README: what it is, how to run it, how to test it; use it when a project starts and whenever the README stops being true.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:technical-writer | Owns the README: writes it from the repo as it is, not from memory. |
| 2 | skill:readme | Writes the README from the template, proving every command and link. |
| 3 | skill:doc-review | Reviews the README: every claim checked, blocking findings stop the ship. |

## Inputs

- What the project is and how it runs.
- The readme template from core/templates/readme.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: README written — what it is, how to run it, how to test it, all true.
```

## Done means

- [ ] The README describes the project as it is, not as it was planned.
- [ ] Run and test steps work from a clean checkout.
- [ ] No dead links, no stale claims.
