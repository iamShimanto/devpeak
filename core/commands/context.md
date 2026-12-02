---
name: context
description: "Pack the context a run needs: decisions, contracts and test results pinned, exploration filed for retrieval on demand; use it when a run is drowning in context or about to start a long job."
cost: low
model_tier: default
group: memory-docs
---

## Purpose

Pack the context a run needs: decisions, contracts and test results pinned, exploration filed for retrieval on demand; use it when a run is drowning in context or about to start a long job.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:context-engineer | Owns the pack: decides the pin list with skill:context-pin — decisions, contracts, test results. |
| 2 | skill:context-pack | Builds the pack from the files, within its budget, in the pack format. |
| 3 | skill:context-prune | Prunes the filed exploration output before a long run, pinned items intact. |
| 4 | skill:context-measure | Records the context the run used, so the cost is on the record. |

## Inputs

- The run and what it needs to know.
- The decisions, contracts and test results that matter.
- The pack budget (default 4,000 tokens).

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: context pack written — pinned decisions, contracts and test results; the rest filed for retrieval.
```

## Done means

- [ ] Decisions, contracts and test results stay pinned.
- [ ] Exploration output is filed, not pasted whole.
- [ ] The pack says what it left out and where it lives.
- [ ] The pack is within its budget.
- [ ] The context the run used is recorded.
