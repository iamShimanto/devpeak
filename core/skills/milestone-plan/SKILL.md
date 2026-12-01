---
name: milestone-plan
description: Define one milestone — its date, its exit criteria, what is in and out, and what it depends on; use it when a theme from the roadmap needs turning into a checkpoint the team can aim at.
invoked-by: model
cost: medium
---

## Purpose

A milestone that is only a name and a date is a wish with a deadline — the team works toward it without knowing what counts as reaching it, and the date arrives with an argument about whether it was met. A milestone plan makes the checkpoint real: the exit criteria that say it is done, the scope in and the scope out, the date it is aimed at, and what it depends on. The criteria are testable states, not efforts — "statements render for every borrower" is a criterion, "work on statements" is not.

The neighbours draw the boundary of this skill. roadmap orders the themes and milestones; milestone-plan defines one of them, it does not order the list. sprint-plan fills one fixed-length sprint of work; the milestone is the checkpoint the sprints serve, and one milestone usually takes several sprints. And project-brief records the milestones a goal needs; milestone-plan writes the definition of one milestone in full. When the question is what follows the current milestone, use roadmap instead.

## Inputs

- The theme or goal the milestone serves, from the roadmap or the brief.
- The exit criteria the user would accept — or the conversation that sets them.
- The scope: what is in, what is out, and what would expand it.
- The dependencies: what must exist before this milestone can be met.

## Steps

1. Name the milestone in one phrase that states the outcome, not the activity — "statements delivered", not "work on statements".
2. Write the exit criteria: three to five testable states, each checkable without asking anyone's opinion.
3. Write the scope: the in-list, the out-list, and the trigger that would expand it.
4. Set the date the milestone is aimed at, and say what the date depends on.
5. List the dependencies, using dependency-map where they cross milestones.
6. Check the milestone against the success-criteria: it must serve at least one, or it does not belong on the roadmap.
7. Show the milestone to the user. A milestone the user has not agreed to is a target nobody owns.

## Outputs

- The milestone: name, date, and dependencies.
- Exit criteria: three to five testable states.
- Scope in, scope out, and the expansion trigger.
- The success criterion it serves.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Exit criteria can be agreed when the date arrives | Agreed at the date, they are negotiated to match what was built — the milestone is met by definition |
| The date is enough, the team knows what done means | Every person on the team knows a different done; the criteria are the one shared meaning |
| Scope out does not need writing, it is obvious | What is obvious to the writer is invisible to the reader — the out-list is where scope creep is stopped |
| Dependencies can be found during the work | A dependency found during the work is a blocker found late; listed early, it is a plan |

## Red flags

- The milestone name states an activity, not an outcome.
- An exit criterion cannot be checked without asking someone's opinion.
- The out-list is missing or empty.
- The date has no dependency behind it.
- The milestone serves no success criterion.
- The user never agreed to the milestone.

## Golden run

- **Input:** the roadmap theme "monthly statements" for the loans app, needing a first checkpoint before delivery can start.
- **Expected output:** a milestone "statement data ready" with a date, three to five testable exit criteria, scope in and out, and dependencies.
- **Pass criteria:** every exit criterion is checkable without opinion, the out-list is explicit, the date names its dependency, and the milestone serves a success criterion.
- **Cost:** medium — one milestone defined in full, no code.
- **Context:** ~1119 tokens to load the full skill; ~46 tokens descriptions-first.

## Done means

- [ ] The milestone name states an outcome, not an activity.
- [ ] Three to five exit criteria are written, each testable without opinion.
- [ ] Scope in and scope out are both explicit.
- [ ] The expansion trigger is written down.
- [ ] The date names what it depends on.
- [ ] Dependencies are listed, not discovered later.
- [ ] The milestone serves at least one success criterion.
- [ ] The user agreed to the milestone.
