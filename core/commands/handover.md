---
name: handover
description: "Write a handover: what was done, what is in flight, what is blocked, and what the next person must know; use it when work changes hands or a session ends mid-flight."
cost: low
model_tier: default
group: memory-docs
---

## Purpose

Write a handover: what was done, what is in flight, what is blocked, and what the next person must know; use it when work changes hands or a session ends mid-flight.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:producer | Owns the handover: done, in flight, blocked, what the next person must know. |
| 2 | skill:handover-doc | Writes the handover document from the repo and Peak Memory, tested by a fresh reader. |

## Inputs

- What was done, what is in flight, what is blocked.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: handover written — done, in flight, blocked, next steps, all named.
```

## Done means

- [ ] Done work names its evidence.
- [ ] In-flight work names its state and its next step.
- [ ] Blocked work names its blocker and who can unblock it.
