---
name: performance-review
description: Review a change against the performance budget — page, API, and query timings, profiling, and concrete fixes; use it when a change could make something slow.
invoked-by: both
cost: medium
---

## Purpose

A performance review checks one change against the budget before it ships: how fast the page must load, how fast the API must answer, how fast the queries must run. A change adding a query per row, a tripled payload, or a blocking render can pass every functional test and still make the product worse. The review catches that while it is cheap to fix. It works from measurements, not feelings: a query is slow when the profile says so, on realistic data, before and after.

## Inputs

- The change under review: the full diff, not a summary.
- The performance budget: page, API, and query timings.
- Profiling results or timings for the change, on realistic data.
- The performance-engineer agent, which performs this workflow.

## Steps

1. Read the diff for cost: new queries, network calls, larger payloads, heavier renders, work per row. List every cost first.
2. Check the budget. If there is none, agree one with the owning lead first — a review without a budget is an opinion.
3. Measure on realistic data: same workload, same size, before and after. A measurement on an empty database proves nothing.
4. Profile the hot spots found. Rank by measured cost; the fix belongs at the top.
5. Check the traps: query per row, list without a limit, payload with unrendered fields, render recomputing per keystroke, cache without lifetime or invalidation.
6. Write findings with numbers: timing before and after, budget, gap. Each gets a concrete fix — index, limit, smaller payload, fewer round trips.
7. Give the verdict: within budget, over budget with a fix and date, or blocking. A failing budget with no plan is blocking; with a plan, a recorded decision.
8. Record the numbers with the review, so the next question finds measurements, not memories.

## Outputs

- Findings with before-and-after timings, the budget, and the gap.
- A concrete fix for each finding, ranked by measured cost.
- A verdict: within budget, over budget with a plan, or blocking.
- The measurements, recorded with the review.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "It feels fast on my machine." | A developer machine with ten rows is not the user's machine, data, or network. |
| "Data will stay small, so query per row is fine." | Data grows; a query per row fine at ten is a timeout at ten thousand. |
| "Optimising now is premature." | A slow shape shipped today becomes the shape everything is built on. |

## Red flags

- A new query runs once per row, or a list is fetched without a limit.
- Timings were measured on empty or tiny data, or only before the change.
- A finding has no number and no concrete fix.
- Over budget and shipping with no plan.
- A cache was added with no lifetime and no invalidation.

## Golden run

- **Input:** a diff adding a borrower detail page, budget 200 ms for the API, profile showing one query per loan plus one per payment.
- **Expected output:** a finding with before-and-after timings, a concrete fix (one query with a join, or a batched fetch), verdict over budget with a plan.
- **Pass criteria:** numbers on realistic data, top hot spot named, every finding fixed concretely.
- **Cost:** medium — one change, one profile, local only.
- **Context:** ~991 tokens to load the full skill; ~39 tokens descriptions-first.

## Done means

- [ ] Diff read for every performance cost.
- [ ] Budget named, or its absence raised.
- [ ] Timings measured before and after, on realistic data.
- [ ] Hot spots profiled and ranked by cost.
- [ ] Classic traps checked.
- [ ] Every finding has a number, budget, concrete fix.
- [ ] The verdict is within budget, over budget with a plan, or blocking.
- [ ] Measurements recorded with the review.
- [ ] No fix accepted on looks alone.
