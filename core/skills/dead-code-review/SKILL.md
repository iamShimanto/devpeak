---
name: dead-code-review
description: Find code nothing calls and remove it safely — reachability proven, tests green, deletion recorded — before it rots further; use it when a module is suspected of carrying dead code, and on a schedule.
invoked-by: both
cost: medium
---

## Purpose

Dead code is not harmless: it is read in every review, it is fixed in every refactor, it is copied into every new feature — and it does nothing. A function nothing calls, a branch nothing reaches, an export nothing imports: each costs attention forever and misleads the next reader about what the system does. Dead-code-review finds code nothing calls, proves it is dead, and removes it in one change with the tests green and the deletion recorded.

The review starts from proof, not suspicion. A function that looks unused may be called by a test, a script, or a dynamic import — the review proves reachability before anything is deleted, and deletes only what the proof covers. Deletion without proof is a bug with a delay; proof without deletion is a list nobody acts on.

The neighbours draw the boundary of this skill. refactor restructures code that is alive — dead-code-review removes code that is not, and never restructures what stays. code-review reviews a change as it arrives — dead-code-review sweeps a module on a schedule, finding what accumulated between changes. test-review reviews the tests themselves — dead-code-review checks whether dead code is kept alive only by a test that guards nothing.

## Inputs

- The module or area under review, with its call graph or a way to build one.
- The test suite for the module, so removal is proven green.
- The git history, so a deletion can be undone and its reason read later.
- The spec, so code that looks dead but serves a promised behaviour is not removed.

## Steps

1. Build the reachability picture: every function, export, and branch in the module, and what calls each one — static search, the call graph, and the test suite. A candidate is dead only when nothing in the codebase, the tests, the scripts, or the config calls it.
2. Check the false friends: dynamic imports, string-named handlers, framework conventions, and code called from outside the repo. A candidate called by any of these is alive — record why, so the next sweep does not re-open it.
3. Check the spec before deleting: code that serves a promised behaviour — a feature flag that is off, a migration path, a deprecated endpoint still under contract — is not dead, whatever the call graph says. Removing it breaks a promise.
4. Delete in one change per module: remove the dead code, its tests if they guarded only the dead code, and its imports. Keep the change small enough to review — a sweep across the whole codebase in one change cannot be reviewed.
5. Prove the removal: run the full test suite for the module and the callers around it, and run the build. Tests green is the proof; a test that fails because it called the dead code is itself a finding — the test guarded nothing.
6. Record the deletion: what was removed, how it was proven dead, and the commit. A deletion with no record is a deletion the next reader will re-add, thinking it was lost.
7. Report the sweep: lines removed, what share of the module that is, and what was kept alive and why. A sweep that removes nothing is still a result — the module is clean, and the next sweep has a baseline.

## Outputs

- The dead-code list: every candidate with its proof of deadness, or its reason for staying alive.
- The deletion change: the code removed, the tests green, the record written.
- The sweep report: lines removed, share of the module, and what was kept and why.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| It might be needed later | Code that might be needed later lives in git history — keeping it in the codebase costs every reader, every review, every refactor |
| Deleting it is risky | Deleting with proof — reachability, tests green, one change — is safer than keeping code nobody understands |
| The tests cover it, so it is alive | A test that guards dead code guards nothing — the test is part of the dead code |
| We will clean it up in the refactor | A refactor that restructures dead code wastes the refactor — the dead code goes first, then the refactor |

## Red flags

- Code deleted without a reachability proof.
- A deletion that breaks a test — the test guarded nothing, or the code was alive.
- A dynamic import, string-named handler, or framework convention missed in the sweep.
- Code removed that served a promised behaviour under a flag or a contract.
- A sweep across the whole codebase in one change.
- A deletion with no record of what was removed and why.

## Golden run

- **Input:** the loans module, 1,200 lines. The sweep finds 340 dead lines: an unused `calculateLegacyInterest` function (120 lines), an unreachable branch after an early return (40 lines), and 3 unused exports (180 lines). No test calls any of them. The module's suite has 16 tests.
- **Expected output:** a dead-code list with all 3 candidates and their proof (no caller in code, tests, scripts, or config); a deletion change removing 340 lines — 28% of the module — with the suite 16/16 green after; and a sweep report recording the removal and the commit.
- **Pass criteria:** every candidate was proven dead by reachability, false friends were checked, the spec was checked, the deletion was one change per module, the tests ran green after, and the totals add up: 120 + 40 + 180 = 340 lines, 28% of 1,200.
- **Cost:** medium — one reachability sweep plus a deletion and a test run.
- **Context:** ~1566 tokens to load the full skill; ~50 tokens descriptions-first.

## Done means

- [ ] Every candidate was proven dead by reachability, not by suspicion.
- [ ] Dynamic imports, string-named handlers, and framework conventions were checked.
- [ ] The spec was checked — no promised behaviour was removed.
- [ ] The deletion was one change per module, small enough to review.
- [ ] The test suite ran green after the deletion.
- [ ] The deletion is recorded: what, why, and the commit.
- [ ] The sweep report states lines removed, share of the module, and what stayed alive and why.
- [ ] No dead code remains that the sweep proved dead.
