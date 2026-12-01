---
name: dependency-map
description: Record what blocks what — task on task, task on decision, task on the outside world — so the build order is real and no task waits on a surprise; use it whenever a plan has more than a few tasks, and before any sprint is filled.
invoked-by: model
cost: low
---

## Purpose

A task list in build order looks safe until the build starts — then a task waits on a decision nobody made, a task waits on data nobody fetched, a task waits on another team that was never told. The dependency map is the list of those waits, written before the build: every edge from a task to what it needs, what kind of need it is, and who owns the other end. With the map, the order is real; without it, the order is a hope that nothing is missing.

The neighbours draw the boundary of this skill. task-breakdown produces the task list in build order; dependency-map records the edges between its tasks and the outside, and it can reorder the list when an edge proves the order wrong. roadmap orders the themes; the map records the actual edges — a theme's dependency on another theme is one edge among many. And sprint-plan fills a sprint from the list; the map is what it checks before filling, so a sprint never holds a task whose dependency sits later in the same sprint. When the list itself does not exist yet, use task-breakdown first.

## Inputs

- The task list, in build order, from task-breakdown.
- The decisions the work needs, and who makes each one.
- The external things the work needs: data, access, approvals, other teams.
- The milestones and their exit criteria, so cross-milestone edges are visible.

## Steps

1. For each task, ask what it needs before it can start: a task, a decision, data, access, or an external event.
2. Record each need as an edge: from the task, to what it needs, of what kind, owned by whom.
3. Mark the kind plainly: task, decision, data, access, or external — a decision edge is not a task edge, and waiting on a person is not waiting on code.
4. Check the order: any task whose edge points to a later task is ordered wrong — reorder the list, do not just note it.
5. Name the edges with no owner: a need with nobody on the other end is a plan hole, not a dependency.
6. Draw the critical path: the longest chain of edges, and the milestone it gates.
7. Hand the map to sprint-plan before every sprint fill, and update it when a new edge appears.

## Outputs

- The map: every edge with its kind, its target, and its owner.
- The reordered task list, where an edge proved the order wrong.
- The ownerless edges, named as plan holes.
- The critical path and the milestone it gates.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The build order already implies the dependencies | The order implies them only when nothing is missing — the map is how missing ones are found |
| Decision edges are not real dependencies | A decision is the most common blocker in a project; hiding it in the task list does not make the decision happen |
| External needs will be handled when the task starts | When the task starts is the worst moment to discover an external need — the wait starts then, with the task already open |
| The critical path can be felt, it does not need drawing | A felt critical path is one person's guess; the drawn one is checkable by everyone |

## Red flags

- A task starts before its dependency exists, and nobody noticed.
- An edge has no owner on the other end.
- A decision edge is recorded as a task edge, so nobody chases the decider.
- The task list was never reordered after an edge proved it wrong.
- The critical path is unknown — nobody knows what gates the milestone.
- The map was written once and never handed to sprint-plan.

## Golden run

- **Input:** the task list for monthly statements: data shaping, rendering, PDF generation, delivery — with the PDF library choice undecided and borrower emails incomplete.
- **Expected output:** a map of every edge with kind, target, and owner, the list reordered where an edge proved it wrong, ownerless edges named, and the critical path.
- **Pass criteria:** every task's needs are edges with kinds and owners, no task depends on a later task, ownerless edges are named as plan holes, and the critical path is drawn.
- **Cost:** low — a written map over an existing task list, no code.
- **Context:** ~1234 tokens to load the full skill; ~57 tokens descriptions-first.

## Done means

- [ ] Every task's needs are recorded as edges with kind, target, and owner.
- [ ] Decision, data, access, and external edges are marked by kind, not blurred.
- [ ] No task depends on a task later in the list.
- [ ] Ownerless edges are named as plan holes.
- [ ] The critical path is drawn, with the milestone it gates.
- [ ] The task list was reordered where an edge proved it wrong.
- [ ] The map is handed to sprint-plan before every sprint fill.
- [ ] The map is updated when a new edge appears.
