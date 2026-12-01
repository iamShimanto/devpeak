---
name: rollback
description: Roll back a deploy: restore the last good version, reverse the migrations it brought, and prove the service works again; use it when a deploy fails its live check.
cost: medium
model_tier: strong
group: ship
---

## Purpose

Roll back a deploy: restore the last good version, reverse the migrations it brought, and prove the service works again; use it when a deploy fails its live check.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:database-engineer | Reverses the migrations the deploy brought, in order. |
| 2 | skill:migration | Runs the rollback the migration note describes. |
| 3 | skill:release | Records the rollback in the release notes. |

## Inputs

- The failed deploy and its rollback plan.
- The last good version.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: rollback printed — last good version serving, migrations reversed, service proven working.
```

## Done means

- [ ] The last good version is serving traffic again.
- [ ] Migrations were reversed in the right order.
- [ ] The service is proven working after the rollback, not assumed.
