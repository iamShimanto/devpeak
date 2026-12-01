---
name: error-handling-review
description: Review the error paths in one change — every failure answered, nothing swallowed, no leak, a message the user can act on — before it ships; use it when a change adds or moves error handling.
invoked-by: both
cost: medium
---

## Purpose

The happy path is the easy half of a feature; the error paths are where users are lost and data is corrupted. A failure swallowed in an empty catch, a validation error answered with a 500, a stack trace handed to the user — each is a small line that decides what happens when something goes wrong. Error-handling-review reads every error path in a change and asks: is the failure answered, is it answered correctly, and can the user or the caller act on the answer.

The review starts from the failures, not the successes. List every way the change can fail — bad input, missing record, failed dependency, bad state — and check each one has a path: a status, a code, a message, and no silent swallow. A failure with no path is a finding before any judgement is made, because a failure with no path is a failure the user discovers alone.

The neighbours draw the boundary of this skill. error-handling defines one API's error shape — error-handling-review judges whether the change's error paths follow that shape. error-states builds the failure UI for a page — error-handling-review checks the paths behind that UI, including the ones with no screen. bug-fix fixes one reported failure at its cause — error-handling-review checks the paths before a failure is ever reported.

## Inputs

- The change's error paths: every failure it can hit, and what happens on each.
- The agreed error shape (error-handling): codes, statuses, and the body.
- The spec section naming the failure cases the feature must handle.
- The previous error behaviour, where the change touches an existing path.

## Steps

1. List every way the change can fail: bad input, missing record, failed dependency, bad state, timeout. A failure with no path — no catch, no check, no answer — is a finding before any judgement is made.
2. Check for swallowed failures. An empty catch, a catch that logs and returns null, a promise with no rejection handler — each hides a failure from the caller and from the team. Any swallowed failure is blocking.
3. Check the status and the code on each path against the agreed shape. A validation failure answered 500, a missing record answered 200 with an empty body, an error with no code a client can switch on — each is a finding.
4. Check what leaks. A stack trace, an internal message, a database error, or a file path in the response tells an attacker how the system works. Any leak in an error response is blocking.
5. Check the message on each path: it says what happened and what to do next, in words the user or the caller can act on. "Error 42" with no action is a finding; a message that blames the user for a system failure is a finding.
6. Check the state after each failure: the change leaves no half-written data, no half-charged payment, no lock held. A failure that leaves the system dirty is a finding, whatever its message says.
7. Sort findings by severity — blocking (swallowed failure, leaked internals, dirty state after failure), major (wrong status or missing code, message with no action), minor (wording) — and give the verdict: APPROVED when there are no blocking findings, NEEDS CHANGES otherwise.
8. Hand the findings to the author with concrete fixes, each tied to a failure path — "return 400 with code LOAN_AMOUNT_INVALID on a negative amount, instead of 500" is a fix; "handle errors better" is not.

## Outputs

- Findings grouped by severity: blocking, major, minor, each tied to a failure path.
- The failure table: every way the change can fail, and what happens on each.
- A verdict: APPROVED or NEEDS CHANGES, with the reason in one sentence.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The failure cannot happen in practice | A failure with no path happens exactly when nobody expects it — the path is the proof it was considered |
| Logging the error is enough | A log helps the team; the caller still got silence — the failure must be answered, not only recorded |
| The stack trace helps the user report the bug | A stack trace helps an attacker map the system — the report needs a code, not the internals |
| The 500 is fine, the client retries | A 500 for a validation failure tells the client the server is broken — the client retries a failure it caused |

## Red flags

- An empty catch, or a catch that logs and returns null.
- A promise with no rejection handler.
- A validation failure answered 500, or a missing record answered 200.
- A stack trace, database error, or file path in an error response.
- A failure that leaves half-written data or a held lock.
- A verdict of APPROVED with a blocking finding still open.

## Golden run

- **Input:** a loan-creation service has 6 error paths: a negative amount, a missing borrower, a failed database write, a timeout on the payment gateway, a duplicate loan number, and an invalid date. Two paths swallow the failure in an empty catch and return null. The negative amount is answered 500. The duplicate loan number returns "Error 42" with no code. The other two paths are correct.
- **Expected output:** a review with 2 blocking findings (the two swallowed failures), 1 major (the negative amount answered 500 instead of 400 with code LOAN_AMOUNT_INVALID), 1 minor (the duplicate error message "Error 42" with no actionable code), a NEEDS CHANGES verdict, and a concrete fix per finding.
- **Pass criteria:** every failure path was listed, swallowed failures were checked, every status and code was checked against the agreed shape, leaks were checked, every finding names its failure path, and the verdict matches the findings.
- **Cost:** medium — one failure table plus a path-by-path check.
- **Context:** ~1630 tokens to load the full skill; ~47 tokens descriptions-first.

## Done means

- [ ] Every way the change can fail is listed with its path.
- [ ] No failure is swallowed, logged-only, or left unhandled.
- [ ] Every path returns the agreed shape with the right status and code.
- [ ] No stack trace, internal message, or file path leaks in a response.
- [ ] Every message says what happened and what to do next.
- [ ] No failure leaves half-written data or a held lock.
- [ ] Findings are grouped by severity, each with a concrete fix.
- [ ] The verdict is APPROVED only with zero blocking findings.
