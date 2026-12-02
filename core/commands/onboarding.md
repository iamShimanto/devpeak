---
name: onboarding
description: "Write the onboarding guide for a new contributor: setup, first run, first task, who to ask; use it when a project gains contributors or the setup stops working first try."
cost: medium
model_tier: default
group: memory-docs
---

## Purpose

Write the onboarding guide for a new contributor: setup, first run, first task, who to ask; use it when a project gains contributors or the setup stops working first try.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:technical-writer | Owns the guide: setup, first run, first task, who to ask. |
| 2 | skill:contribution-guide | Writes the guide and proves it with a stranger's first change. |
| 3 | skill:onboarding-flow | Designs the flow to the first success, so the new contributor succeeds before they stall. |

## Inputs

- How the project is set up and run.
- The first task a new contributor should take.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: onboarding guide written — setup, first run, first task, who to ask, all verified first-try.
```

## Done means

- [ ] Setup works first try from a clean checkout.
- [ ] The first task is small and well defined.
- [ ] Who to ask is named, not assumed.
