---
name: mobile-state
description: Decide what state lives where in the app — local, server, and what survives a restart — and wire it once; use it when a screen needs state that outlives itself.
invoked-by: both
cost: medium
---

## Purpose

State is where mobile apps rot: a screen holds what the app should hold, a server value is copied into local state and never refreshed, a restart wipes what the user just did. Mobile-state decides once, for the whole app, what lives where — local state for the screen, server state for the truth, persisted state for what must survive — and wires it so a screen never decides alone.

The rule is simple and it is enforced: the server is the truth, the phone is a cache. A screen that writes to the server and also keeps its own copy is a screen that will disagree with the server, and the disagreement always shows up in front of the user.

## Inputs

- The data each screen needs, and whether it comes from the server or the phone.
- What must survive a restart — drafts, the queue, the session.
- The state library the project uses, if one is chosen.
- The offline-sync plan, for the state that must work without a connection.

## Steps

1. List the state each screen needs and sort it: screen-local, app-wide, server truth, persisted.
2. Name the owner of each piece: one owner, one writer, and every reader reads from the owner — never from a copy.
3. Wire the server state through the mobile-api-client skill, with a refresh rule: when the screen opens, when the app returns to the foreground, and never more often than that without a reason.
4. Wire the persisted state through the offline-sync skill, so what must survive a restart does, and what must not does not.
5. Check for copies: any value held in two places is a bug to remove, not a pattern to keep.
6. Record the state map in the project, so the next screen reads it instead of inventing its own.

## Outputs

- A state map naming every piece of state, its owner, and where it lives.
- Server state wired with a refresh rule; persisted state wired through offline-sync.
- No value held in two places.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Copying the server value locally is faster." | A copy is faster until it is stale, and then it is wrong in front of the user; the screen reads from the owner, and the owner refreshes on a rule. |
| "State can live in the screen, it is only used there." | State that lives in a screen dies with the screen — the next screen re-fetches, re-renders, and disagrees; if two screens need it, it is app state. |
| "We will sort the state out when the app grows." | State sorted out late is state rewritten everywhere; the map is written when the second screen arrives, not the twentieth. |

## Red flags

- The same value held in two places, and the two disagree.
- Server state copied into local state with no refresh rule.
- A draft or a queue that a restart wipes.
- A screen that owns state another screen needs.
- No state map — each screen invents its own.

## Golden run

- **Input:** A loans app: the loans list from the server, a loan application draft that must survive a restart, and a filter that is only for the list screen.
- **Expected output:** A state map: loans as server truth with a refresh-on-open rule, the draft persisted, the filter screen-local; no value held twice.
- **Pass criteria:** Every piece of state has one owner, the draft survives a restart, and the list refreshes from the server on open.
- **Cost:** medium — state map and wiring for one app's state.
- **Context:** ~978 tokens to load the full skill; ~40 tokens descriptions-first.

## Done means

- [ ] Every piece of state has one owner and one writer.
- [ ] Server state has a refresh rule, and it is followed.
- [ ] What must survive a restart does survive a restart.
- [ ] No value is held in two places.
- [ ] The state map is recorded in the project.
