---
name: smoke
description: "Smoke-check a change or a deploy at the surface: health endpoint, main pages load, login works, no console errors; use it after every change and every deploy."
cost: low
model_tier: fast
group: quality
---

## Purpose

Smoke-check a change or a deploy at the surface: health endpoint, main pages load, login works, no console errors; use it after every change and every deploy.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:qa-tester | Runs the surface check by hand where automation cannot see. |
| 2 | skill:smoke-check | Runs the smoke-check flow. |

## Inputs

- The change or deploy to check.
- The app running, or the deploy target.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: smoke check printed — health, main pages, login, console: pass or the first failure named.
```

## Done means

- [ ] The health endpoint answers.
- [ ] Main pages load and login works.
- [ ] The console is clean; the first failure is named, not hidden.
