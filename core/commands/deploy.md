---
name: deploy
description: "Deploy one service with its stack's deploy specialist: production build, migrations, health check and the live check that proves it worked; use it when a reviewed change is ready for production."
cost: medium
model_tier: default
group: ship
---

## Purpose

Deploy one service with its stack's deploy specialist: production build, migrations, health check and the live check that proves it worked; use it when a reviewed change is ready for production.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:devops-engineer | Owns the deploy: gates, switch, live check, and record; picks the stack deploy specialist for the stack-specific steps. |
| 2 | skill:deploy | Runs the deploy in order — build, migrations, switch, live check. |
| 3 | skill:deploy-verification | Proves the live service works; a failed check rolls back. |
| 4 | skill:release | Records the deploy in the release checklist. |

## Inputs

- The reviewed change and its release checklist.
- The deploy target and its health endpoint.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: deploy printed — build, migrations, health, live check: all green, or the first failure named.
```

## Done means

- [ ] The deploy ran from the reviewed change, not from a local copy.
- [ ] Migrations ran before the new code served traffic.
- [ ] The live check proved the deploy worked; a failed check rolls back.
