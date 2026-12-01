---
name: cost-monitor
description: Watch what a service costs to run — compute, storage, traffic, and third-party calls — against the budget the project set; use it every month and whenever a bill surprises.
invoked-by: both
cost: medium
---

## Purpose

A service that nobody prices is a service whose bill arrives as a surprise. Cost-monitor reads what the service actually spends — compute hours, storage, traffic, and every third-party call — and compares it with the budget the project set, so a rising cost is seen while it is still small. A bill read only when it hurts is a bill that has been hurting for months.

The monitor also separates the cost of the service from the cost of the research. This skill watches running costs — what the live service spends; the cost-scan skill prices options before they are chosen. A running cost and a decision cost are different numbers, and mixing them hides both.

## Inputs

- The services and what they run on.
- The budget the project set, per service and in total.
- The bills or usage reports the costs come from.

## Steps

1. List the costs the service carries: compute, storage, traffic, and each third-party call — with the unit each one is priced in. A cost with no unit is a cost that cannot be compared.
2. Read the current spend from the bills or the usage reports, per service, for the current period. Record the numbers with their period, so next month compares like with like.
3. Compare each service against its budget, and the total against the project's budget. Name the services over budget, and by how much — the overrun is a number, not a feeling.
4. Find the driver of any overrun: the service, the resource, and the change that moved it — a new feature, a retry loop, a log flood, a cache that stopped working. A driver named as "traffic" is a driver not yet found.
5. Write the fix as a change with an owner and a date: a limit, a cache, a cheaper tier, or a feature that costs less to run. A cost with no fix is a cost that keeps growing.
6. File the month's numbers with the budget, so the trend is visible — three months of rising cost is a decision waiting to be made, and the record is what makes it.

## Outputs

- A cost table per service, with units and periods, against the budget.
- Named overruns with their drivers and their fixes, each with an owner and a date.
- A filed record showing the trend across months.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The bill is small, it does not need watching." | A small bill unwatched grows quietly; the monitor exists so the growth is seen while it is small. |
| "The overrun is traffic, nothing to do about it." | Traffic is the start of the answer, not the end; the driver is the resource and the change that moved it. |
| "We will look at costs when the bill hurts." | A bill read when it hurts has been hurting for months; the monitor reads it every month, on a schedule. |
| "Cutting cost means cutting the service." | Cutting cost means a limit, a cache, or a cheaper tier — the fix is a change with an owner, not a smaller service. |

## Red flags

- A cost is listed without its unit or its period.
- An overrun has no driver, or its driver is only "traffic".
- An overrun has no fix, owner, or date.
- The numbers are not filed, so no trend is visible.
- Running costs and decision costs are mixed, hiding both.

## Golden run

- **Input:** a project with two services and a monthly budget, one service 40% over after a new feature.
- **Expected output:** a cost table per service, the overrun named with its driver (a retry loop in the new feature), and a fix with an owner and a date.
- **Pass criteria:** every cost carries a unit and a period, the driver is the change that moved the number, and the fix has an owner and a date.
- **Cost:** medium — table, comparison, driver, fix, filing.
- **Context:** ~1100 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] Every cost is listed with its unit and its period.
- [ ] Every service is compared against its budget, and the total against the project's.
- [ ] Every overrun names its driver — the resource and the change.
- [ ] Every fix has an owner and a date.
- [ ] The month's numbers are filed with the budget, showing the trend.
- [ ] Running costs are kept apart from decision costs — the cost-scan skill prices options, this skill watches what runs.
