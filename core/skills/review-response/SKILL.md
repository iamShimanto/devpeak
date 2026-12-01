---
name: review-response
description: Answer review findings as the author — fix what is right, push back on what is not with a reason, and re-request review clean; use it when a review comes back NEEDS CHANGES.
invoked-by: both
cost: low
---

## Purpose

A review that comes back NEEDS CHANGES is not a failure — it is the review working. Review-response is the author's half of the review: read every finding, fix what is right, push back on what is not with a reason the reviewer can judge, and re-request review with the record clean. A finding fixed silently, a finding ignored, or a pushback with no reason all break the loop — the reviewer cannot tell what was done, and the same finding comes back on the next change.

The response starts from the findings, not the ego. Each finding gets one of three answers: fixed, with the commit; pushed back, with the reason; or deferred, with the owner and the date. A finding with no answer is a finding the author hopes the reviewer forgot — and the reviewer did not forget.

The neighbours draw the boundary of this skill. code-review writes the findings — review-response answers them. bug-fix fixes one reported failure at its cause — review-response fixes findings, which are not all bugs: some are questions, some are style, some are wrong. build-fix fixes a broken build or CI run — review-response fixes what a reviewer found, which may have nothing to do with the build.

## Inputs

- The review findings, grouped by severity, each tied to a file and a line.
- The change itself, so each fix can be made where the finding points.
- The spec, so a pushback can cite what was promised instead of what was preferred.
- The reviewer, for the questions that need asking before the fix is written.

## Steps

1. Read every finding once, in severity order, before touching any code. A finding read halfway is a finding fixed halfway — and a fix that misses the finding comes back.
2. Sort the findings into three piles: fix now, push back, defer. A finding that is right goes in the first pile whatever its severity. A finding that conflicts with the spec, or asks for something the change must not do, goes in the second — with the reason written down. A finding that is right but out of scope goes in the third — with the owner and the date it will be done, never "later".
3. Fix the first pile, one finding at a time, in the change itself — not in a new change, not in a comment. Each fix names the finding it closes, so the reviewer can check it without hunting.
4. Write the pushbacks, each with a reason the reviewer can judge: the spec section it conflicts with, the measurement that disagrees, or the trade-off that was already decided. "I disagree" is not a reason; "the spec says the list caps at 50, and the review asks for 100" is.
5. Record the deferrals where the team will see them — the debt register (tech-debt) for a shortcut, the backlog for a real task — with the owner and the date. A deferral with no owner and no date is a finding ignored politely.
6. Re-run the tests and the review checks on the fixed change: the suite green, the findings closed, no new findings introduced by the fixes. A fix that breaks a test is a fix that did not happen.
7. Re-request review with the record: what was fixed and where, what was pushed back and why, what was deferred and to whom. The reviewer reads the record first and the diff second.
8. If the reviewer pushes back on a pushback, do not argue in the thread — ask for the decision: the spec owner, the tech lead, or the user decides, and the decision is recorded. A review loop that goes around twice without a decision is a decision nobody made.

## Outputs

- The response record: every finding answered — fixed with its commit, pushed back with its reason, or deferred with its owner and date.
- The fixed change: tests green, findings closed, no new findings introduced.
- The re-request: the record handed to the reviewer with the change.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The minor findings can be fixed later | A minor finding fixed later is a minor finding forgotten — the response answers every finding now, even the minor ones |
| The reviewer is wrong, I will just fix it their way | Fixing a wrong finding silently teaches the reviewer the wrong thing — the pushback with a reason is what keeps the next review right |
| The deferral does not need an owner | A deferral with no owner and no date is a finding ignored politely — the register or the backlog holds it |
| Re-requesting review is slow | A re-request with a clean record is fast — the reviewer reads the record, checks the fixes, and moves on |

## Red flags

- A finding with no answer: not fixed, not pushed back, not deferred.
- A pushback with no reason, or a reason the reviewer cannot judge.
- A deferral with no owner and no date.
- A fix made in a comment instead of in the change.
- A fix that breaks a test, or introduces a new finding.
- A review loop that goes around twice with no decision.

## Golden run

- **Input:** a review of the loans list change comes back NEEDS CHANGES with 9 findings: 2 blocking, 4 major, 3 minor. The author fixes 7 (both blocking, 3 major, 2 minor), pushes back on 2 with reasons (1 major: the review asks for a page cap of 100, but the spec caps the list at 50 — recorded, spec owner asked; 1 minor: a naming preference, kept with the reason recorded), and defers 0.
- **Expected output:** a response record answering all 9 findings — 7 fixed with their commits, 2 pushed back with reasons the reviewer can judge — the suite green after the fixes, no new findings introduced, and a re-request handing the record to the reviewer.
- **Pass criteria:** every finding was answered exactly once, every fix names its finding, every pushback has a reason the reviewer can judge, the totals add up: 7 fixed + 2 pushed back = 9 findings, and the re-request carries the record.
- **Cost:** low — one findings read, one fix pass, one re-request.
- **Context:** ~1668 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] Every finding was read in severity order before any fix was written.
- [ ] Every finding was answered exactly once: fixed, pushed back, or deferred.
- [ ] Every fix names the finding it closes and lives in the change itself.
- [ ] Every pushback has a reason the reviewer can judge.
- [ ] Every deferral has an owner, a date, and a home in the register or the backlog.
- [ ] The tests ran green after the fixes, with no new findings introduced.
- [ ] The re-request carries the full record.
- [ ] A loop that goes around twice ends in a recorded decision, not an argument.
