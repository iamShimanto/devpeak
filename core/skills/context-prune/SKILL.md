---
name: context-prune
description: Prune a context pack or a bloated skill — drop the exploration output, keep every pinned item intact, and record the prune with its reason and date; use it on a schedule and before every long run.
invoked-by: model
cost: low
---

## Purpose

Context grows quietly: a pack that started at 1,200 tokens is at
3,800 a month later, and a skill that started at 1,300 tokens is at
2,600. Pruning is the scheduled correction: it drops the filed
exploration output from the pack, keeps every pinned item intact,
and records the prune with its reason and date — so the pack shows
what it used to hold and when it stopped holding it.

Pruning never deletes a filed file. It removes the entry from the
pack; the filed output stays on disk for retrieval. A prune that
removes a pinned item is a bug, not a prune: this skill checks the
pinned list before and after, and the proof for a prune is that the
pinned items are unchanged.

The same rule prunes a bloated skill: split it into two skills, or
move its long examples into a pack the skill retrieves on demand.
The token budget for a full skill is 2,000; a skill over it is
listed in the CI report, and this skill owns the fix.

## Inputs

- The pack to prune, or the skill over its budget.
- The pinned list, as recorded in the pack.
- `scripts/peak_context.py` — the tool that prunes (`prune`) and
  measures (`measure`, `report`).
- The policy (`core/context/POLICY.md`).

## Steps

1. Read the pinned list first, and write it down. The prune is
   judged against this list: every pinned item must be present
   after the prune, byte for byte in meaning.
2. Run `peak_context.py prune --pack <id> --reason <why>`: the
   script drops the filed entries from the pack, keeps the pinned
   items, and records the prune in the pack's History with the
   reason and the date.
3. Verify the pinned list after the prune: same items, same
   sources. If a pinned item moved or vanished, restore it and
   say so — the prune failed, and the failure is recorded.
4. For a bloated skill: measure it first (`peak_context.py
   measure`), then split it or move its long examples into a pack.
   Re-measure after the split. A skill still over budget after a
   prune is a skill that needs a second prune, not a bigger budget.
5. Record the prune in the pack's History, or in the CHANGELOG for
   a skill: what was removed, why, and the tokens saved. A prune
   with no record is a trim nobody can audit.
6. Report the tokens saved to the context-measure skill, so the
   metrics show the improvement.

## Outputs

- The pruned pack: filed entries dropped, pinned items unchanged,
  History updated.
- The tokens saved, recorded.
- For a skill: the split or the moved examples, and the new
  measurement under budget.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The pack still fits, pruning can wait." | Fitting now is how a pack grows to 3,800 tokens. Pruning on a schedule is the discipline that keeps it fitting. |
| "Deleting the filed entries loses the work." | Nothing is deleted — the filed files stay on disk. Only the pack entries are dropped, and History records it. |
| "The skill is only a little over budget." | A little over budget is over budget. The CI report lists it, and this skill owns the fix. |
| "I will raise the budget instead." | A budget raised to fit the bloat is not a budget. Split the skill or move the examples. |

## Red flags

- A prune that removes a pinned item.
- A prune with no History entry.
- Filed files deleted instead of dropped from the pack.
- A skill over budget with no prune planned.
- A budget raised to fit the bloat.

## Golden run

- **Input:** the loans pack at 3,800 tokens, with two filed search
  results two sessions old and four pinned items.
- **Expected output:** the prune drops both filed entries, keeps
  all four pinned items unchanged, records the prune in History
  with the reason and the date, and reports the tokens saved
  (about 1,900). The filed files remain on disk for retrieval.
- **Pass criteria:** pinned list identical before and after, filed
  entries dropped, History updated, filed files still on disk,
  tokens saved recorded.
- **Cost:** low — one pack pruned, one record written.
- **Context:** ~1149 tokens to load the full skill; ~49 tokens descriptions-first.

## Done means

- [ ] The pinned list was written down before the prune.
- [ ] Filed entries dropped; pinned items identical after.
- [ ] History records the prune with reason and date.
- [ ] Filed files remain on disk for retrieval.
- [ ] Tokens saved are recorded.
