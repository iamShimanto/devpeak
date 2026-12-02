---
name: restore
description: "Restore a project's data from a backup: pick the copy, restore it to a safe place first, prove it, then cut over; use it when data is lost or corrupted."
cost: medium
model_tier: strong
group: ship
---

## Purpose

Restore a project's data from a backup: pick the copy, restore it to a safe place first, prove it, then cut over; use it when data is lost or corrupted.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:database-engineer | Restores the copy and proves it before cutover. |
| 2 | skill:restore-runbook | Runs the restore — safe place first, proof, then cutover. |
| 3 | skill:deploy-verification | Proves the restored service works after the cutover. |

## Inputs

- The backup copy to restore from.
- A safe place to restore to first.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: restore printed — copy restored to a safe place, proven, cut over, service working.
```

## Done means

- [ ] The restore was proven on a safe copy before cutover.
- [ ] The restored data is the data the backup promised.
- [ ] The service is proven working after the restore.
