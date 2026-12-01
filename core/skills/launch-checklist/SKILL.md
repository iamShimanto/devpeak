---
name: launch-checklist
description: Write and run the launch checklist for one release or launch — the steps in order, the gates, and the sign-off — so nothing ships half-ready; use it before every launch.
invoked-by: model
cost: low
---

## Purpose

A launch is a hundred small things, and the one that is forgotten
is the one that breaks in front of users. A checklist turns the
hundred things into a list that is followed in order, with a gate
at each step — so the launch is either ready or it is not, and
nobody has to guess which.

This skill writes the checklist for one launch and runs it. It is
not the deploy checklist: that skill covers the deploy itself.
This one covers the launch around it — the pages, the comms, the
support, and the sign-off.

## Inputs

- The launch: what ships, to whom, and when.
- The things that must be true before it ships: pages, docs,
  support, monitoring, and the rollback.
- The people who sign off, and what each one checks.

## Steps

1. List everything that must be true before the launch: the
   feature works, the docs are true, the pricing is right, the
   support page is ready, the monitoring watches it.
2. Order the list: what must be checked first, what depends on
   what, and what is checked last, closest to the launch.
3. Give each item an owner and a check — a name, and the proof
   that it is done, not a tick from memory.
4. Run the checklist in order. An item that fails stops the
   launch; a launch that ships with a failed item is a launch
   that ships broken.
5. Get the sign-off from each owner, and record it with the date.
   The launch ships when the list is green, not when the date
   arrives.

## Outputs

- The launch checklist, run and signed off.
- The list of items that failed, and what fixed them.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We have done this before." | Done before is how the forgotten item is forgotten — the list exists because memory fails. |
| "The date is fixed." | A fixed date with a red checklist is a broken launch on a fixed date. The list decides, not the calendar. |
| "That item is minor." | Minor is a judgement the checklist makes after the check, not before it. |
| "Sign-off is bureaucracy." | Sign-off is the name of the person who checked. Without it, nobody checked. |

## Red flags

- A launch with no checklist.
- An item ticked from memory instead of checked.
- A failed item waived because the date is near.
- A launch shipped without sign-off.

## Golden run

- **Input:** the loans search launch: the feature, the docs, the
  pricing, the support FAQ, and the monitoring must all be ready;
  the docs item fails on the first run.
- **Expected output:** the checklist names the failed docs item,
  the launch waits, the docs are fixed, and the checklist goes
  green with sign-off.
- **Pass criteria:** every item has an owner and a check; the
  failed item stopped the launch; sign-off is recorded.
- **Cost:** low — one list, one run.
- **Context:** ~812 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] Every item has an owner and a check.
- [ ] The checklist ran in order.
- [ ] A failed item stopped the launch until fixed.
- [ ] Sign-off is recorded with dates.
