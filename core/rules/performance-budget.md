# Performance budget

Performance is a feature with a number attached. A budget says, in advance, how fast is fast enough — and makes slowness a decision, not an accident.

## Budgets named per surface

- Every surface has a named budget: pages have a load-time and size budget, APIs have a response-time budget, database queries have a time budget. The numbers live with the code they govern, not in someone's head.
- Why: "make it fast" is not a requirement. A named number is something a change can be judged against.
- Budgets are realistic and written down where the team can find them: in the repo, next to the surface they cover.

## Measured in CI

- Budgets are measured in CI, on every change. A page that grows past its size budget or an endpoint that slows past its time budget fails the check.
- Why: performance measured only by hand gets measured only when someone remembers. A check in CI measures it every time, for every change.
- Measurements use the same setup every time: same data size, same environment, same tool. A budget that moves with the machine is not a budget.

## A broken budget is a blocking finding

- A change that breaks the budget is a blocking finding in review. It does not merge with a promise to fix it later; it is fixed, or the budget is deliberately raised with a reason written down.
- Why: "later" never comes, and budgets that are ignored once are ignored always. The budget only works if it sometimes says no.
- When a budget is raised, the reason is recorded: what changed, why the old number no longer fits, and what the new number is.
- Why: a budget raised silently is a budget that drifts upward forever, until it stops meaning anything.
