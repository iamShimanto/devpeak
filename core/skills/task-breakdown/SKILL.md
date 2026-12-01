---
name: task-breakdown
description: Split a milestone into one-job tasks in build order — each with its inputs, outputs, and done-checklist; use it when the plan exists and the next run needs its task list.
invoked-by: model
cost: medium
---

## Purpose

A milestone is not a task list — it is a destination, and a team that starts building from a milestone alone invents the steps as it goes, in the wrong order, with jobs hidden inside jobs. Task breakdown turns the milestone into the list: one job per task, each finishable in one run, ordered so each one builds on the last, each with its inputs, its outputs, and the checklist that says it is done. The list is the contract between the plan and the build — a run takes the next task, not the next guess.

The neighbours draw the boundary of this skill. dependency-map records what blocks what across the list; task-breakdown produces the list itself, in build order, and hands it to the map. sprint-plan selects which tasks from the list fit one sprint; it does not split them. estimate sizes the milestone from the spec; the breakdown is what makes the sizing countable. And crud-module builds one module from its task; task-breakdown is the list of tasks, not the building of any one of them. When the milestone is not yet defined, define it with milestone-plan first.

## Inputs

- The milestone, with its exit criteria and its scope in and out.
- The spec section behind the milestone.
- The stack and the module rules the tasks must follow.
- The dependency-map, if one already exists for this work.

## Steps

1. Read the milestone's exit criteria — every task must serve one of them, or it does not belong on the list.
2. Split the milestone into tasks, one job per task: a task that needs two runs is two tasks.
3. For each task, write its inputs (what it needs), its outputs (what it produces), and its done-checklist.
4. Order the tasks so each one builds on the last — data before API, API before page, page before polish.
5. Check the order against dependency-map: a task that depends on a later task is ordered wrong, not blocked.
6. Name the tasks that are still unclear, and mark them so — an unclear task is a question, not a task to start.
7. Hand the list to the user with the count. A list nobody has seen is a private guess, not a plan.

## Outputs

- The task list: one job per task, in build order.
- Per task: inputs, outputs, and a done-checklist.
- The unclear tasks, marked as questions.
- The count, so the plan can be sized and tracked.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The team can split the work as it goes | Splitting as you go produces tasks in the order they were thought of, not the order they build on each other |
| One task can hold two jobs if they are small | Two jobs in one task finish together or not at all — the first job's delay hides inside the second |
| The done-checklist can be added when the task is done | A task without a done-checklist is never clearly done; it is declared done when time runs out |
| Unclear tasks can be started and clarified later | An unclear task started is a run spent discovering the task instead of doing it |

## Red flags

- A task hides two jobs behind one name.
- A task has no inputs, outputs, or done-checklist.
- A task depends on a task later in the list.
- A task serves no exit criterion of the milestone.
- An unclear task is listed as ready to start.
- The list was never shown to the user.

## Golden run

- **Input:** the milestone "statement data ready" for monthly statements: loan data in statement shape, with its exit criteria and spec section.
- **Expected output:** a task list of one-job tasks in build order, each with inputs, outputs, and a done-checklist, unclear tasks marked.
- **Pass criteria:** every task is one job finishable in one run, the order builds on itself, every task serves an exit criterion, and no task depends on a later task.
- **Cost:** medium — a full task list with checklists, no code.
- **Context:** ~1135 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] Each task is one job, finishable in one run.
- [ ] Tasks are ordered so each one builds on the last.
- [ ] Every task has inputs, outputs, and a done-checklist.
- [ ] Every task serves an exit criterion of the milestone.
- [ ] No task depends on a task later in the list.
- [ ] Unclear tasks are marked as questions, not listed as ready.
- [ ] The list was shown to the user with its count.
- [ ] No task hides two jobs behind one name.
