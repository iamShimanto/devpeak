---
name: adr
description: "Record one architecture decision: context, options, decision and consequences; use it whenever a technical decision is made that later readers will question."
cost: low
model_tier: default
group: memory-docs
---

## Purpose

Record one architecture decision: context, options, decision and consequences; use it whenever a technical decision is made that later readers will question.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:technical-director | Owns the decision: context, options, decision, consequences. |
| 2 | skill:adr-writer | Writes the ADR from the template, filed and linked from the architecture overview. |

## Inputs

- The decision, its context and the options considered.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: decision recorded — context, options, decision, consequences.
```

## Done means

- [ ] The context states the problem the decision solves.
- [ ] Options considered are listed, with why each lost.
- [ ] Consequences are written down, good and bad.
