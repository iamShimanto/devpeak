---
name: offline-sync
description: Make the app work without a connection — a visible queue, a sync that drains it, and a conflict rule decided in advance; use it when the app must work offline.
invoked-by: both
cost: high
---

## Purpose

A phone loses its connection in a lift, a tunnel, a village. Offline-sync makes the app keep working anyway: the user writes, the write goes into a queue the user can see, and when the connection returns the queue drains — in order, once each, with a conflict rule that was decided before the conflict happened.

The conflict rule is the whole skill. Two copies of the same record changed in two places is not an edge case, it is the normal case for an offline app, and a sync with no conflict rule either loses one copy silently or asks the user to choose every time.

## Inputs

- The writes the app must accept offline, and the order they must run in.
- The conflict rule: last write wins, server wins, or the user chooses — per record type.
- What the user sees while offline: the queue, the pending state, the last synced time.
- The sync trigger: on reconnect, on open, and on a manual pull.

## Steps

1. List the writes from the mobile-offline-sync-plan template, and name the queue each one goes into.
2. Decide the conflict rule per record type and write it down — a rule decided in a meeting is a rule; a rule decided in code during a conflict is a guess.
3. Build the queue: every offline write is stored with its order, its payload, and its state — pending, syncing, failed — and the user can see the pending count.
4. Build the drain: on reconnect the queue runs in order, once per write, and a failed write stays queued with its error instead of being dropped.
5. Handle conflicts by the rule: apply it, record what was chosen, and show the user what happened where the rule says the user must know.
6. Prove it with the mobile-testing skill: offline write, reconnect, drain in order, a conflict resolved by the rule, and a failed write that stays queued.

## Outputs

- An offline queue with visible pending state.
- A drain that runs in order, once per write, on reconnect.
- A conflict rule per record type, applied and recorded.
- A sync status the user can read: last synced, pending count.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Offline is rare, the user can wait for signal." | Offline is the normal state of a phone in a lift, a tunnel, or a village; an app that stops without signal is an app the user stops using. |
| "Conflicts are rare, we will handle them when they happen." | Conflicts are the normal case for an offline app; a conflict with no rule loses data silently, and silent loss is the worst failure an app can have. |
| "The queue can be invisible, it just works." | An invisible queue is a user who does not know whether their work is saved; the pending count is shown, always. |

## Red flags

- A write made offline that is lost instead of queued.
- A queue that drains out of order, or runs a write twice.
- A conflict resolved by whatever the code happened to do.
- A failed write dropped silently instead of staying queued.
- No sync status — the user cannot tell what is saved and what is waiting.

## Golden run

- **Input:** A loans app: a loan application written offline, a loan note edited on the phone and on the web, and a reconnect.
- **Expected output:** The application queued and drained in order on reconnect; the note conflict resolved by the last-write-wins rule and recorded; the sync status shows the last synced time and zero pending.
- **Pass criteria:** The queued write arrives once, the conflict follows the written rule, and the tests cover offline write, drain, conflict, and failed write.
- **Cost:** high — queue, drain, conflict rule, sync status, and tests.
- **Context:** ~1096 tokens to load the full skill; ~39 tokens descriptions-first.

## Done means

- [ ] Every offline write is queued, in order, with its state visible.
- [ ] The drain runs once per write, in order, on reconnect.
- [ ] A conflict rule exists per record type, and it is applied and recorded.
- [ ] A failed write stays queued with its error; nothing is dropped silently.
- [ ] The sync status shows last synced and pending count.
- [ ] Tests cover offline write, drain, conflict, and failed write, and they pass.
- [ ] The plan came from the mobile-offline-sync-plan template.
