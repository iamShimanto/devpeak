---
name: debug
description: "Find the cause of something broken when the cause is unknown: reproduce it, narrow it with evidence, fix the cause; use it when a failure has no clear owner yet."
cost: medium
model_tier: default
group: quality
---

## Purpose

Find the cause of something broken when the cause is unknown: reproduce it, narrow it with evidence, fix the cause; use it when a failure has no clear owner yet.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:debugger | Reproduces first, narrows the cause with evidence. |
| 2 | skill:root-cause | Runs the root-cause flow: evidence, five-whys, fix at the cause, guard. |

## Inputs

- The failure, with when it happens and what was tried.
- Logs and the code around the failure.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: cause found and fixed — evidence, five-whys, fix at the cause, guard in place.
```

## Done means

- [ ] The failure was reproduced, not guessed at.
- [ ] The cause is backed by evidence, not by the first plausible story.
- [ ] A guard stops the same failure returning silently.
