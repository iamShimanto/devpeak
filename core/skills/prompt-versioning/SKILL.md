---
name: prompt-versioning
description: Version every prompt like code — a registry, a change log, and a rollback that works — so a prompt change can be compared, reverted, and blamed; use it when a prompt changes.
invoked-by: both
cost: medium
---

## Purpose

A prompt changes more often than code and is versioned less often than anything. Prompt-versioning treats the prompt like code: every version is recorded, every change says why, and the previous version is one step away — so a prompt that made the answers worse can be reverted in minutes, not reconstructed from memory.

The eval run is what decides between versions. A new prompt is better only when the eval set says so; a new prompt that feels better and scores worse is a worse prompt, and the registry says so.

## Inputs

- The prompts to version, and where they live today.
- The eval set each prompt is judged against.
- The change: what changed, and why.
- The rollback rule: when a version is reverted, and by whom.

## Steps

1. Register every prompt in one place: its name, its current version, and where it is used.
2. Record each change with its reason and its eval result — the new version's score against the old version's score, on the same eval set.
3. Promote a version only when its eval score beats the old one; a version that feels better and scores worse does not ship.
4. Keep the previous version live as the rollback: one step to revert, and the revert is rehearsed, not hoped for.
5. Run the A/B where the traffic allows it: the new version on a share of the traffic, the old version on the rest, and the numbers deciding.
6. Retire a version only when nothing uses it anymore, and record the retirement.

## Outputs

- A prompt registry: every prompt, its version, and where it is used.
- A change log with eval scores for every version.
- A rollback that is one step, rehearsed.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Prompts are small, they do not need versions." | A small prompt that made the answers worse is a small prompt that needs a revert; the registry is the revert. |
| "The new prompt feels better, that is enough." | Feels better is not better; the eval set decides, on the same cases, with the numbers recorded. |
| "We can keep the old prompt in a chat message." | A prompt in a chat message is a prompt that is lost; the registry is the only place a version lives. |

## Red flags

- A prompt with no version, or a version with no record.
- A change with no reason and no eval score.
- A new version shipped on feeling instead of on the eval set.
- No rollback — the old prompt cannot be restored.
- Two versions of the same prompt in use, and nobody knows which is live.

## Golden run

- **Input:** A loan-summary prompt at version 3, changed to version 4 with a new rule, judged on the ten-case eval set.
- **Expected output:** Version 4 recorded with its reason and its eval score against version 3; version 4 promoted because it scored higher; version 3 kept as the rollback.
- **Pass criteria:** The registry names both versions, the scores are recorded, and the rollback to version 3 works.
- **Cost:** medium — registry, change log, eval comparison, and a rehearsed rollback.
- **Context:** ~913 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] Every prompt is registered with its version and where it is used.
- [ ] Every change has a reason and an eval score against the old version.
- [ ] A version ships only when its eval score beats the old one.
- [ ] The previous version is the rollback, and the rollback works.
- [ ] Retired versions are recorded, and nothing uses them.
