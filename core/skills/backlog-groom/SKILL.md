---
name: backlog-groom
description: Keep the backlog ordered, sized, and ready — refine the top items, order them by value, drop what is stale; use it on a schedule between sprints, so sprint-plan never fills from an unready list.
invoked-by: model
cost: low
---

## Purpose

A backlog that is never groomed is a pile: items nobody remembers, sizes nobody trusts, order nobody believes — and sprint-plan fills the sprint from the top of the pile, which is the oldest work, not the most valuable. Grooming is the regular work of keeping the list ready: the top items refined until they are clear enough to build, sized well enough to plan from, ordered by value, and the stale ones dropped instead of carried forever. A groomed backlog means the next sprint can be planned in one sitting, from a list everyone trusts.

The neighbours draw the boundary of this skill. roadmap is the themes the backlog items serve; backlog-groom orders the items themselves, it does not set the themes. sprint-plan consumes the groomed backlog and fills one sprint; it does not refine or reorder the list. task-breakdown splits one milestone into tasks; grooming refines and orders backlog items, which are bigger than tasks and may become several. And estimate sizes the items so the order can be weighed against cost; grooming uses those sizes, it does not produce them. When the next sprint is being filled, use sprint-plan; when the list itself needs work, use this skill.

## Inputs

- The backlog, as it stands, with its items, sizes, and order.
- The roadmap, so items are ordered against the themes they serve.
- The estimate for the items that have one, and the items that still need sizing.
- The decisions and discoveries since the last groom, which may reorder everything.

## Steps

1. Drop the stale items: anything that no longer serves a theme, a criterion, or a user — dropped, not parked, with the reason recorded.
2. Refine the top of the list: the next two sprints' worth of items must be clear enough to build, with acceptance criteria, or they are not ready.
3. Size what is unsized at the top, using estimate — an item without a size cannot be ordered against cost.
4. Order the list by value first, then by dependency: the most valuable ready item is on top.
5. Check the order against the roadmap: the top items must serve the current theme, or the theme and the list have drifted apart.
6. Mark the items that are not ready, and say what would make them ready.
7. Run grooming on a schedule — between sprints, not during one — and record what changed, so the order has a history.

## Outputs

- The groomed backlog: ordered, sized at the top, stale items dropped.
- The not-ready items, with what would make them ready.
- The record of what changed in this groom, and why.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The backlog can be ordered when the sprint is planned | Ordering during planning is planning under pressure — the order becomes whatever is on top, not what is most valuable |
| Dropping items loses work | Dropping a stale item loses nothing; carrying it costs the team the attention of reading past it every sprint |
| The top does not need refining yet | An unrefined top item becomes a sprint task that is really a question, and the sprint pays for the discovery |
| Grooming on a schedule is overhead | Ungroomed, the backlog decays a little every week; scheduled grooming is the only thing that reverses it |

## Red flags

- The top of the backlog has items without sizes or acceptance criteria.
- The order follows age, not value.
- Stale items have been carried for months, never dropped.
- The top items serve a theme the roadmap has already left behind.
- Grooming happens only when a sprint cannot be planned.
- What changed in a groom was never recorded.

## Golden run

- **Input:** the backlog for the loans app after statements ship: reminders, exports, self-service, and three stale items from before the statements work, unsized and unordered.
- **Expected output:** a groomed backlog ordered by value with the top sized and refined, stale items dropped with reasons, and not-ready items marked.
- **Pass criteria:** the top two sprints' worth is sized with acceptance criteria, the order follows value, stale items are dropped with reasons, and changes are recorded.
- **Cost:** low — a regular grooming pass over the list, no code.
- **Context:** ~1242 tokens to load the full skill; ~48 tokens descriptions-first.

## Done means

- [ ] Stale items are dropped with their reasons recorded.
- [ ] The top two sprints' worth is refined with acceptance criteria.
- [ ] The top is sized, so order can be weighed against cost.
- [ ] The list is ordered by value, then dependency — not by age.
- [ ] The top items serve the current roadmap theme.
- [ ] Not-ready items are marked with what would make them ready.
- [ ] Grooming ran on its schedule, not only in a crisis.
- [ ] What changed in this groom is recorded.
