---
name: poc-to-production
description: Promote a proof of concept to production safely, or kill it; use it whenever a working PoC is proposed as the real thing.
invoked-by: model
cost: high
---

## Purpose

A proof of concept proves an idea can work. It does not prove
it can run in production. This skill is the gate between the
two: the checks a PoC must pass before it may ship, and the
kill decision when it cannot. A PoC that fails a check is not
fixed in place — it is either rebuilt properly or killed.

The checks belong to other skills; this skill runs the gate
and records the verdict, it does not redo their work. Tests
are the test-engineer's job, security review is
security-review's job, the deploy is deploy's job, and the
undo is rollback-plan's job.

## Inputs

- The PoC, and the question it proved.
- The production surface it would touch: routes, data, users.
- The cost of it failing in production, and who pays it.

## Steps

1. List every shortcut the PoC took — fake data, missing
   auth, no tests, hardcoded values — and name what each one
   would cost in production.
2. Demand the tests a production feature needs: unit tests
   for the logic, integration tests across the boundaries,
   and the failing case the PoC never met. No tests, no ship.
3. Demand the security pass: security-review over the new
   surface, secrets-audit over every credential the PoC
   touched, and no secret carried over from the PoC.
4. Demand the data decision: what the PoC stored, how it
   migrates to the real schema, and what is deleted. A PoC
   that wrote real data without a migration plan is killed.
5. Demand reversibility: the deploy through deploy, and the
   rollback-plan that undoes it in one step. Then give the
   verdict: ship, rebuild properly, or kill — in writing.

## Outputs

- The shortcut list, with the production cost of each.
- The verdict: ship, rebuild properly, or kill — with the
  checks passed and the checks failed.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "It already works, so it is production-ready." | Working is what a PoC proves; production-ready is tests, security, data, and reversibility — a different list. |
| "We will add the tests after launch." | Tests after launch are tests after the first incident — the PoC ships unproven and the users do the proving. |
| "The PoC data is only a few rows." | A few rows of real data with no migration plan is a data incident waiting for the first real user. |
| "We can always roll back by deleting it." | Deleting is not a rollback plan — a rollback restores the old behaviour, the old data, and the old routes. |

## Red flags

- A shortcut with no named production cost.
- A PoC proposed for ship with no tests.
- Real user data already written by the PoC.
- No rollback plan, or a rollback that nobody has tried.

## Golden run

- **Input:** a PoC for the loans list that proves filtering by
  status works, built with hardcoded loan rows and no auth.
- **Expected output:** the shortcut list (hardcoded rows, no
  auth, no tests), the failed checks named, and the verdict:
  rebuild properly — with real data, auth, and tests — not
  ship.
- **Pass criteria:** every shortcut listed with its cost;
  tests, security, data, and reversibility each checked;
  verdict written as ship, rebuild, or kill.
- **Cost:** high — four gates, one verdict.
- **Context:** ~958 tokens to load the full skill; ~30 tokens descriptions-first.

## Done means

- [ ] Every PoC shortcut is listed with its production cost.
- [ ] Tests exist for the logic, the boundaries, and the failing case.
- [ ] security-review and secrets-audit have passed.
- [ ] The data migration and deletion plan is written.
- [ ] A rollback-plan exists that undoes the deploy in one step.
- [ ] The verdict is written: ship, rebuild properly, or kill.
