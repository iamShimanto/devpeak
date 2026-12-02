---
name: docs
description: "Write or refresh the project's documentation: guides, references and examples that run; use it when docs drift from the code."
cost: medium
model_tier: default
group: memory-docs
---

## Purpose

Write or refresh the project's documentation: guides, references and examples that run; use it when docs drift from the code.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:technical-writer | Owns the docs: structure, accuracy, examples that run. |
| 2 | skill:doc-structure | Designs the structure: what docs exist, where each lives, what each answers. |
| 3 | skill:doc-sync | Fixes every doc the change made stale, in the same step as the code. |
| 4 | skill:doc-review | Reviews the docs: every claim checked, blocking findings stop the ship. |

## Inputs

- The code the docs must describe.
- The documentation rule, which is always on.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: docs refreshed — guides, references, examples, all true and all runnable.
```

## Done means

- [ ] Docs change with the code, in the same step.
- [ ] Every example runs.
- [ ] No dead links.
