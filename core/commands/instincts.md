---
name: instincts
description: "Propose one small behaviour rule learned from a correction — an instinct — for the user to approve, edit or delete; use it when the same correction has happened more than once."
cost: low
model_tier: default
group: memory-docs
---

## Purpose

Propose one small behaviour rule learned from a correction — an instinct — for the user to approve, edit or delete; use it when the same correction has happened more than once.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:memory-keeper | Drafts the instinct as a small readable file, with the correction it came from. |
| 2 | skill:instinct-create | Proposes the instinct into `.devpeak/memory/instincts/pending/` — never straight into approved. |
| 3 | agent:instinct-reviewer | Checks the proposal — evidence, testability, scope, conflicts — and puts the verdict to the user. |

## Inputs

- The correction the instinct comes from.
- The user's approval, before the instinct is stored as a rule. Approval is recorded by the instinct-review skill — no agent approves its own instinct.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: instinct proposed — one small rule, its evidence, awaiting the user's approval.
```

## Done means

- [ ] The instinct is a small readable file the user can edit or delete.
- [ ] It cites the correction it came from.
- [ ] Nothing is stored without the user's approval.
