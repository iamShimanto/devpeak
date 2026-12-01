---
name: instinct-prune
description: Review the approved instincts on a schedule — remove the stale, the duplicated, and the superseded — with the user approving each removal; use it when the project changes, or once a month.
invoked-by: user
cost: medium
---

## Purpose

Instincts go stale. A project changes its stack, its deploy target, its
conventions — and the rules learned from the old project keep firing,
blocking plans for reasons nobody remembers. A memory that only grows is
a memory that slowly becomes wrong. This skill prunes it: on a schedule,
it reviews every approved instinct and proposes removals for the stale,
the duplicated, and the superseded — and the user approves each removal,
one at a time.

Pruning is removal with a record. A pruned instinct is not deleted
silently: it moves to `rejected/` with the reason "pruned: <why>" and the
date, so the record shows what the studio used to believe and when it
stopped believing it. A rule deleted without a trace will be proposed
again.

## Inputs

- Every approved instinct in `.devpeak/memory/instincts/approved/`, with
  its rule, evidence, and date.
- The current project facts (`facts.md`) and the recent session summaries,
  to judge what is still true.
- The user's decision for each proposed removal.

## Steps

1. List every approved instinct with its age and its evidence. If there
   are none, say so and stop — an empty prune is a pass, not a gap.
2. For each instinct, ask three questions: does the evidence still hold
   (is the correction it came from still a correction)? does the rule
   still match the project (stack, deploy, conventions as they are now)?
   does another approved instinct already say the same thing?
3. Propose removals only for instincts that fail one of the three
   questions: stale evidence, changed project, or duplicate. A rule that
   is merely old is not stale — age alone is never a reason to prune.
4. Present each proposal with its reason, one at a time. The user approves
   or rejects each removal; a removal the user rejects stays approved,
   and the rejection is noted so it is not proposed again next month.
5. Record each approved removal with `scripts/peak_memory.py prune
   --id <id> --reason "<why>"`: the file moves to `rejected/` with the
   reason "pruned: <why>" and today's date, and `status: rejected`.
   Never delete the file outright.
6. After the prune, read back the approved folder and confirm the count:
   the rules that remain are all live, all evidenced, and none duplicated.

## Outputs

- The approved instincts that remain, each still evidenced and live.
- Pruned instincts in `rejected/` with their reasons and dates.
- A short summary to the user: kept, pruned (with reasons), rejected
  removals.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "More rules is better — keep them all." | A memory that only grows slowly becomes wrong: stale rules block good plans, and nobody remembers why they exist. |
| "It's old, so prune it." | Age alone is not staleness. A rule learned a year ago that still matches the project is still a rule. |
| "I'll just delete the file." | A deleted instinct leaves no trace, so the studio will propose the same rule again — and the user will have to judge it twice. |
| "Prune them all at once, in bulk." | A bulk prune is a bulk decision nobody read. Each removal gets its own decision, like each approval did. |

## Red flags

- An instinct pruned for age alone, with no evidence check.
- A removal approved in bulk without being read.
- A pruned instinct deleted outright instead of moved to `rejected/`.
- A duplicate instinct left approved beside the original.
- A stale instinct left approved because "it might still matter".
- A removal the user rejected, proposed again at the next prune.

## Golden run

- **Input:** three approved instincts — one whose evidence still holds
  (git-pull-only deploys), one superseded by a newer deploy rule, one
  whose stack no longer exists in the project.
- **Expected output:** the first is kept; the second moves to `rejected/`
  with "superseded by <id>"; the third moves to `rejected/` with
  "pruned: stack no longer in use"; the user approved both removals.
- **Pass criteria:** each removal got its own decision, each pruned file
  carries its reason and date, nothing was deleted outright, and the
  approved folder holds only live, evidenced rules.
- **Cost:** medium — one review pass over the approved folder.
- **Context:** ~1258 tokens to load the full skill; ~47 tokens descriptions-first.

## Done means

- [ ] Every approved instinct was checked against its evidence and the current project.
- [ ] Each proposed removal got its own user decision.
- [ ] Pruned instincts are in `rejected/` with reasons and dates.
- [ ] Nothing was deleted outright; nothing was bulk-approved.
- [ ] The approved folder holds only live, evidenced, non-duplicated rules.
- [ ] A rejected removal is noted so it is not proposed again.
- [ ] No secret, credential, or personal data was recorded.
