---
name: sprint-plan
description: Fill one fixed-length sprint from the groomed backlog within the team's capacity — what is in, what waits, and the done line; use it when the team works in fixed-length sprints and the backlog is groomed.
invoked-by: both
cost: low
---

## Purpose

A sprint that holds what is wished for instead of what fits is a sprint that fails on day one — the team knows it, the user finds out two weeks later. Sprint planning is the honest fit: take the groomed backlog in order, take the capacity the team actually has, and fill the sprint until it is full — then stop, and name plainly what waits. The done line is a testable state, not a date: the sprint is done when the work is in that state, and everyone knows what that state is before the sprint starts.

The neighbours draw the boundary of this skill. task-breakdown splits a milestone into one-job tasks in build order; sprint-plan selects which of those tasks fit this sprint, it does not split them. capacity-plan sizes the team's available time — the supply sprint-plan fills against. backlog-groom keeps the backlog ordered and ready; sprint-plan consumes the groomed backlog, it does not groom it. And milestone-plan defines the checkpoint the sprint serves; sprint-plan is the box of work inside it. When the backlog is not groomed, groom it first — planning from an ungroomed backlog is guessing.

## Inputs

- The groomed backlog, in order, with sizes.
- The capacity for this sprint, from capacity-plan.
- The sprint length, and what is already in flight.
- The milestone this sprint serves, and its exit criteria.

## Steps

1. Read the capacity for this sprint — people, hours, focus — and write it down as the box.
2. Walk the groomed backlog in order and take tasks until the box is full. Do not take a task that does not fit by hoping.
3. Name what waits: the first tasks that did not fit, in order, so nobody wonders.
4. Write the done line: the testable state the sprint ends in — features working, tests green, reviewed.
5. Check the sprint against the milestone's exit criteria: does this sprint move the milestone, or only fill time.
6. Name the dependencies inside the sprint, using dependency-map — a task blocked on another task in the same sprint must be ordered, not discovered.
7. Show the plan to the user before the sprint starts. A sprint the user has not seen is a private bet.

## Outputs

- The tasks in this sprint, in build order, within capacity.
- The tasks waiting, named in order.
- The done line, as a testable state.
- The dependencies inside the sprint, ordered.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The sprint can hold a little more, the team will stretch | A stretched sprint fails late and quietly; a full sprint that fits fails never on capacity |
| What waits does not need naming | Unnamed waiting work is assumed done by the user and forgotten by the team — it becomes the next argument |
| The done line can be the date | A date is not a state; the sprint ends on the date either way, and nobody knows whether it worked |
| Dependencies inside the sprint will sort themselves out | They sort themselves out on the last day, when the blocked task has no time left |

## Red flags

- The sprint holds more than the capacity allows.
- Waiting tasks are not named.
- The done line is a date, not a testable state.
- The sprint does not move any milestone's exit criteria.
- A task depends on another task later in the same sprint.
- The user never saw the plan before the sprint started.

## Golden run

- **Input:** the groomed backlog for monthly statements, capacity of 8 task-points for a two-week sprint, milestone "statements delivered".
- **Expected output:** tasks in the sprint within 8 points, waiting tasks named in order, a testable done line, and dependencies ordered.
- **Pass criteria:** the sprint fits the capacity, waiting tasks are named, the done line is a testable state, and no task depends on a later task in the sprint.
- **Cost:** low — one sprint filled from a groomed backlog, no code.
- **Context:** ~1161 tokens to load the full skill; ~51 tokens descriptions-first.

## Done means

- [ ] The sprint holds what fits the capacity, not what is wished for.
- [ ] Waiting tasks are named, in order, not dropped silently.
- [ ] The done line is a testable state, not a date alone.
- [ ] The sprint moves a milestone's exit criteria.
- [ ] Dependencies inside the sprint are ordered.
- [ ] The capacity the sprint was filled against is written down.
- [ ] The user saw the plan before the sprint started.
- [ ] No task depends on another task later in the same sprint.
