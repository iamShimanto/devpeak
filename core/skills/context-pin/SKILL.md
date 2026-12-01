---
name: context-pin
description: Decide what stays pinned in a run — decisions, contracts, and test results — and record the pin list the pack must keep; use it before a pack is built and whenever a run must not lose a fact.
invoked-by: model
cost: low
---

## Purpose

A run loses facts in two ways: it never loads them, or it loads
them and they are pushed out by everything else. Pinning is the
answer to the second way: it names the decisions, contracts, and
test results the run must not lose, and records them in a pin list
the pack must keep — so the pack builder, the pruner, and the next
session all know what is load-bearing and what is filed.

Pinning is a judgement, not a copy: the skill decides what pins,
and says why. A run that pins everything has pinned nothing — the
pin list is short on purpose, and a pack with more pinned items
than filed ones is a pack that was not pruned.

## Inputs

- The run and what it must not lose.
- The decisions (with reasons), the contracts (API shapes and
  status codes), the test results (what passed, what failed, the
  numbers).
- The policy (`core/context/POLICY.md`) for what may pin.

## Steps

1. List the decisions the run depends on, with their reasons. A
   decision without its reason is a rumour; it does not pin.
2. List the contracts the build must match: the API shapes, the
   status codes, the error shapes. A contract the build may drift
   from is not a contract.
3. List the test results that gate the run: what passed, what
   failed, the numbers. A result without its numbers is a claim,
   not a result.
4. Cut the list down: keep only what the run would get wrong
   without. Everything else is filed, not pinned. If the list is
   longer than a dozen items, it was not cut — cut it again.
5. Write the pin list with each item's source (file and line, or
   session and date), and hand it to the context-pack skill. The
   pack records the list under `## Pinned`, with the same sources.
6. When a decision changes, update the pin list in the same
   conversation it changed. A stale pin is worse than no pin: the
   run trusts it.

## Outputs

- The pin list: decisions, contracts, test results — each with its
  source.
- The cut list: what was considered and filed instead, so the
  choice is visible.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Everything in this run matters, I will pin it all." | A run that pins everything has pinned nothing. The list is short on purpose. |
| "The pin list is in my head, the pack can use it." | A pin list nobody wrote down is a pin list the pruner cannot check. Write it down. |
| "This decision is obvious, it does not need a reason." | A decision without its reason is a rumour. It does not pin. |
| "I will update the pins later." | Later means after the run trusted a stale pin. Update in the same conversation. |

## Red flags

- A pin list longer than a dozen items.
- A pinned item with no source.
- A pinned decision with no reason.
- A pin list that was never written down.
- A stale pin left in place after the decision changed.

## Golden run

- **Input:** the loans build run, with the deploy decision, two
  API contracts, and the test result to protect.
- **Expected output:** the pin list names four items — the deploy
  decision (with its reason), both contracts (with status codes),
  the test result (8/8 pass) — each with its source; the cut list
  names the search results and the draft spec as filed, not pinned.
- **Pass criteria:** every pinned item has a source, decisions
  carry reasons, contracts carry status codes, results carry
  numbers, the list is short, the cut list is visible.
- **Cost:** low — one list decided, one list written.
- **Context:** ~1034 tokens to load the full skill; ~47 tokens descriptions-first.

## Done means

- [ ] Decisions, contracts, and test results are listed with sources.
- [ ] Decisions carry reasons; contracts carry status codes; results carry numbers.
- [ ] The list is short — cut twice if it is longer than a dozen.
- [ ] The cut list names what was filed instead.
- [ ] The pin list is handed to context-pack with its sources.
