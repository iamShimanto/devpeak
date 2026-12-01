---
name: billing-setup
description: Build the project's billing domain — plans, invoices, and dunning — so the product charges correctly and failed payments are handled; use it when the spec calls for charging users.
invoked-by: model
cost: medium
---

## Purpose

Charging users is a domain, not a single payment call: a plan says what a user pays for, an invoice says what they owe and when, and dunning says what happens when the payment fails. This skill builds the project's billing domain in one run — the plans, the invoices, and the dunning flow — so the product charges correctly, every charge leaves a record, and a failed payment is handled instead of silently ignored.

The distinction matters: payment-integrate connects one payment provider — its account, its charge call, its refunds. This skill is the project's billing domain built on top of that connection: which plans exist and what each includes, how invoices are raised and settled, and how failed payments are chased until they succeed or the plan is paused. Integrating a provider gives the project a way to take money; this skill gives it a billing system that knows what is owed, by whom, and what happens next.

## Inputs

- The approved spec, with the plans, their prices, what each plan includes, and the billing cycle.
- The data model: the users, their plans, their invoices, and their payments.
- The payment provider already integrated, or the provider this setup will use.
- The project's tax and currency rules, so an invoice states the right amount in the right currency.
- The project's email setup, so invoices and payment reminders reach the user.
- The project's logging and alerting, so a failed charge is visible the day it fails.

## Steps

1. Read the spec for the plans. Note each plan, its price, its billing cycle, and what it includes. If a price, a cycle, or an included limit is missing, stop and raise it — do not guess what a borrower is charged for a servicing plan.
2. Define the plans in one place: each plan has a name, a price, a cycle, and its limits, and the code reads the plan instead of hardcoding prices in routes. A price that lives in two places will disagree in one of them.
3. Write the invoice flow: when a cycle starts, an invoice is raised with the plan, the period, the amount, and the currency; when the charge succeeds, the invoice is marked paid with the payment reference. An invoice is the record of what was owed, not a side effect of a charge.
4. Wire the charge to the invoice: the charge attempt references the invoice, and the result — success or failure — is recorded against it. A charge with no invoice is money the project cannot explain.
5. Handle proration and plan changes in one place: when a user changes plan mid-cycle, the change produces a credit or a charge that is written down, not a silent adjustment. If the spec does not state the proration rule, stop and raise it.
6. Write the dunning flow: a failed payment retries on a written schedule, the user is told after each failure, and after the last retry the plan is paused or cancelled as the spec states. A failed payment that is never chased is revenue the project gives away.
7. Add the safeguards: a user is never charged twice for the same invoice, a refund references the invoice it reverses, and an invoice is never edited after it is paid — a correction is a new credit note, not a rewrite.
8. Write the tests: a plan change produces the stated credit or charge, an invoice is raised with the right amount and period, a successful charge marks the invoice paid, a failed charge retries on schedule and pauses the plan after the last retry, and charging the same invoice twice charges once.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
10. Hand the billing domain to code-review with the plan list, the invoice flow, and the dunning schedule attached. Do not merge, and do not add the next plan, until the review verdict is in.

## Outputs

- A plan list, defined in one place, with price, cycle, and limits per plan.
- An invoice flow: invoices raised per cycle, marked paid with the payment reference.
- Charges tied to invoices, with every result recorded against the invoice.
- A written proration and plan-change rule, applied in one place.
- A dunning flow: a written retry schedule, user notices, and a pause or cancel after the last retry.
- Safeguards: no double charge per invoice, refunds referencing their invoice, no edits to paid invoices.
- Passing tests for invoices, charges, proration, dunning, and double-charge prevention.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The charge is the invoice, a separate record is overhead | A charge with no invoice is money the project cannot explain when the user asks what they paid for |
| Prices can live in the routes, plans rarely change | A price in two places disagrees in one of them, and the disagreement is discovered by a user |
| Dunning can be a single retry, users will pay when reminded | One retry catches only the failures that fix themselves; the rest become silent lost revenue |
| A paid invoice can be edited, it is only a record | An edited paid invoice rewrites history; the correction must be a new credit note |
| A double charge is rare, the user can ask for a refund | A user charged twice for one invoice learns the product cannot be trusted with their money |

## Red flags

- A charge is made with no invoice behind it.
- A price is hardcoded in a route instead of read from the plan list.
- A failed payment is never retried, or never tells the user it failed.
- A plan change mid-cycle adjusts the amount silently, with no credit or charge recorded.
- The same invoice can be charged twice.
- Billing was added without a test for the dunning give-up case.

## Golden run

- **Input:** the loans API spec asks for a monthly loan-servicing plan: a borrower on the standard plan is invoiced monthly, a failed payment retries after 3 days and again after 7 days, then the plan is paused and the borrower is told.
- **Expected output:** a standard servicing plan with its monthly price, a monthly invoice with the right amount and period, a charge tied to the invoice, a dunning schedule of two retries then pause, user notices after each failure, and tests covering the invoice, the charge, the retries, and the pause.
- **Pass criteria:** every test passes, lint and type checks pass, the invoice carries the right amount and period, a failed payment retries after 3 and 7 days and then pauses the plan, and charging the same invoice twice charges once.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1926 tokens to load the full skill; ~45 tokens descriptions-first.

## Done means

- [ ] The plans are defined in one place, with price, cycle, and limits each.
- [ ] An invoice is raised per cycle with the plan, period, amount, and currency.
- [ ] Every charge references its invoice, and every result is recorded against it.
- [ ] Proration and plan changes follow one written rule, applied in one place.
- [ ] A failed payment retries on the written schedule, the user is told after each failure, and the plan pauses or cancels after the last retry.
- [ ] The same invoice is never charged twice, and a paid invoice is never edited.
- [ ] Tests cover invoices, charges, proration, dunning, and double-charge prevention, and all tests pass.
- [ ] A refund references the invoice it reverses.
- [ ] Lint and type checks pass on the new files.
- [ ] The billing domain has been handed to code-review and not merged before its verdict.
