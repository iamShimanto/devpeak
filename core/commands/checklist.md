---
name: checklist
description: "Run the release checklist for a change: tests, reviews, changelog, version, rollback plan; use it before any deploy or release."
cost: low
model_tier: default
group: ship
---

## Purpose

Run the release checklist for a change: tests, reviews, changelog, version, rollback plan; use it before any deploy or release.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:quality-director | Owns the checklist verdict: every item checked or the release waits. |
| 2 | skill:deploy-checklist | Runs the deploy checklist from its template, with gates and owners. |
| 3 | skill:release | Runs the release checklist from the release skill. |

## Inputs

- The change and its release notes.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: checklist printed — every item checked, or the missing items named.
```

## Done means

- [ ] Tests are green, reviews are in, changelog is written.
- [ ] The rollback plan exists before the deploy.
- [ ] No item is checked from memory; each cites its evidence.
