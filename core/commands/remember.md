---
name: remember
description: Record one durable fact about the project: a decision, a convention, or a lesson, so the studio does not learn it twice; use it whenever a decision is made or a mistake is found.
cost: low
model_tier: fast
group: memory-docs
---

## Purpose

Record one durable fact about the project: a decision, a convention, or a lesson, so the studio does not learn it twice; use it whenever a decision is made or a mistake is found.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Writes the fact down with its reason and its date. |
| 2 | skill:project-brief | Keeps the record tied to the brief it came from. |

## Requires

Peak Memory is Phase 6; until then this command records to the session log and the project's memory files, under the memory-etiquette rule.

## Inputs

- The fact, its reason, and what it changes.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: fact recorded — what, why, when, in the session log and memory files.
```

## Done means

- [ ] The fact is written down, not left in chat.
- [ ] The reason is recorded with the fact.
- [ ] No secret, credential or personal data is recorded.
