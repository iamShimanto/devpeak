---
name: capacity-plan
description: Size the team's available capacity per sprint — people, hours, and focus — against the planned load, so a sprint is filled with what fits; use it before every sprint-plan, and whenever the team changes.
invoked-by: model
cost: low
---

## Purpose

A sprint filled against wished-for capacity is a sprint that fails on capacity, and the failure looks like a delivery problem when it was a planning one. Capacity is the supply side: who is here, for how many hours, with how much of their attention actually on this work — after leave, meetings, support, and the other project are subtracted. The capacity plan writes that number down per sprint, honestly, so sprint-plan fills a box that exists instead of one the team wishes existed.

The neighbours draw the boundary of this skill. estimate sizes the work — the demand. capacity-plan sizes the team's available time — the supply — and the two meet in sprint-plan when a sprint is filled. sprint-plan consumes the capacity; it does not measure it. And task-breakdown sizes nothing; it splits the work into tasks that the estimate sizes and the capacity absorbs. When the question is how big the work is, use estimate; when it is how much the team can carry, use this skill.

## Inputs

- The team roster for the sprint: who is on it, and who is away.
- The hours each person actually has for this work, after leave, meetings, and support.
- The focus factor: how much of those hours is real building time, not context-switching.
- The other work competing for the same people in the same sprint.

## Steps

1. List the people on the team for this sprint, and mark who is away and when.
2. For each person, write their available hours for this work — after leave, meetings, support, and other projects.
3. Apply the focus factor: planned hours are not building hours, and the factor says how much survives. Start at 0.7 for a team with meetings and support, 0.8 for a team with little else — and after two sprints, replace the guess with the measured ratio of building hours to planned hours.
4. Add the capacity up, in the same unit the estimate uses — task-points, days, or hours — so the two can meet.
5. Name the single biggest drain on capacity this sprint, and what would free it.
6. Compare capacity to the planned load: if the load exceeds the capacity, say so now, before sprint-plan fills the sprint.
7. Hand the number to sprint-plan, and update it the moment the team changes — a departure, a leave, a new commitment.

## Outputs

- The capacity for this sprint, in the estimate's unit, with its workings shown.
- The biggest drain on capacity, and what would free it.
- The load-versus-capacity verdict: fits, or how much over.
- The updated number, whenever the team changes.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The team is full-time, so capacity is obvious | Full-time is not full attention — meetings, support, and the other project take their share before the sprint starts |
| A focus factor is pessimism | Planned hours without a focus factor are the optimistic number, and the sprint fails against the optimistic number every time |
| Capacity can be estimated during the sprint | During the sprint the capacity is already spent; the number is needed before the sprint is filled, not after |
| One person leaving does not change the plan | One person leaving changes the box the sprint was filled against — the plan must change with it, or the sprint silently overflows |

## Red flags

- Capacity is written as headcount, not hours in the estimate's unit.
- Leave, meetings, and support are not subtracted.
- No focus factor is applied — planned hours are treated as building hours.
- The load exceeds the capacity and the sprint was filled anyway.
- The biggest drain is unnamed.
- The capacity was not updated when the team changed.

## Golden run

- **Input:** a three-person team for a two-week sprint on monthly statements: one person on leave for three days, support taking a quarter of one person's time.
- **Expected output:** the capacity in task-points with its workings, the biggest drain named, and the load-versus-capacity verdict.
- **Pass criteria:** leave, meetings, and support are subtracted, a focus factor is applied, the number is in the estimate's unit, and the verdict says whether the load fits.
- **Cost:** low — a written capacity number with its workings, no code.
- **Context:** ~1257 tokens to load the full skill; ~50 tokens descriptions-first.

## Done means

- [ ] Capacity is written in the estimate's unit, with its workings shown.
- [ ] Leave, meetings, support, and other projects are subtracted.
- [ ] A focus factor is applied to planned hours.
- [ ] The biggest drain on capacity is named, with what would free it.
- [ ] The load-versus-capacity verdict is stated before the sprint is filled.
- [ ] The number is handed to sprint-plan.
- [ ] The capacity is updated the moment the team changes.
- [ ] No sprint is filled against a capacity that does not exist.
