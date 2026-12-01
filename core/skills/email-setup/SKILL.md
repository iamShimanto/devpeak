---
name: email-setup
description: Set up the project's own email sending — templates, a sending service, and bounce handling — so the product sends mail reliably and failures are visible; use it when the spec calls for the product sending email.
invoked-by: model
cost: medium
---

## Purpose

A product that sends email needs more than a send call: the message has to look right, reach the inbox, and leave a trace when it does not. This skill sets up the project's own email sending in one run — the templates, the sending service, the queue that carries the mail, and the bounce handling that makes failures visible. A welcome mail, a payment reminder, or a loan decision that silently never arrives is a broken promise the user only discovers too late.

The distinction matters: email-integrate connects one email provider — its account, its keys, its send call. This skill is the project-side sending workflow built on top of that connection: which templates exist, what triggers each one, how sending is queued so a slow provider never blocks a request, and what happens when a message bounces or is rejected. Integrating a provider gives the project a way to send; this skill gives it a sending system.

## Inputs

- The approved spec, with the emails the product sends, what triggers each one, and who receives it.
- The email provider already integrated, or the provider this setup will use, with its sending limits.
- The data model: the users, loans, and payments the templates draw their facts from.
- The project's queue setup, so sending runs in the background instead of inside a request.
- The project's logging and alerting, so a failed send has somewhere visible to go.
- The sender identity: the from address, the reply-to address, and the domain the mail is sent from.

## Steps

1. Read the spec for the emails. Note each message, its trigger, its recipient, and the facts it must contain. If a trigger or a recipient is missing, stop and raise it — do not invent who gets a loan decision mail.
2. Write one template per email, in one place, with the subject, the body, and the placeholders it needs. A template takes plain data — names, amounts, dates — never a whole record, and never a secret such as a password or a token.
3. Wire the sending service: the from and reply-to addresses, the domain, and the provider connection. Sending must go through the provider's authenticated path; never send from an unverified address the provider will reject.
4. Queue every send as a background job, with a retry policy for transient failures and no retry for a rejected address. The request that triggers the mail returns at once; it never waits for the provider.
5. Handle bounces and rejections: record the bounce against the recipient, stop sending to an address that hard-bounces, and surface the failure where the team watches. A bounce that is ignored becomes a repeat send to a dead address.
6. Add the safeguards: a rate limit that keeps the project inside the provider's limits, and a suppression check so the same trigger never sends the same mail twice to the same person.
7. Write the plain-text version of every template alongside the formatted one, and check that links, amounts, and dates render correctly in both. A mail that only works in one format reaches only some recipients.
8. Test the sending path without sending real mail: templates render with the right facts, the queue job sends once, a transient failure retries as stated, a hard bounce is recorded and suppresses the next send, and a bad address never retries forever.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
10. Hand the setup to code-review with the template list, the triggers, and the bounce policy attached. Do not merge, and do not add the next email, until the review verdict is in.

## Outputs

- One template per email, in one place, with subject, body, and placeholders.
- A sending service wired with the sender identity and the provider connection.
- Queued sending with a written retry policy for transient failures.
- Bounce handling: bounces recorded, hard-bouncing addresses suppressed, failures visible.
- A rate limit and a duplicate-send guard for every trigger.
- A plain-text version of every template, checked alongside the formatted one.
- Passing tests for rendering, single send, retry, bounce suppression, and bad addresses.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The request can send the mail inline, it is only one call | A slow provider then blocks the request, and a provider outage fails the user's action |
| Templates can live where they are sent from | The same mail is then written twice with two different wordings, and one of them is wrong |
| Bounces can be ignored, the mail was attempted | A dead address is retried forever, the provider's reputation falls, and real mail starts landing in spam |
| One format is enough, everyone reads the formatted mail | Some recipients only ever see the plain-text version, and it carries the wrong facts or no facts at all |
| A duplicate send is harmless, the user can delete it | A second loan decision or payment reminder looks like a second decision or a second charge |

## Red flags

- A request waits for the provider before it returns.
- A template is written inline at the send site instead of living in one place.
- A bounce leaves no record and changes nothing about the next send.
- A transient failure and a rejected address are retried the same way.
- A template renders a secret, a token, or a whole record.
- An email was added without a test for the bounce case.

## Golden run

- **Input:** the loans API spec asks for a payment-due reminder: three days before a payment is due, the borrower gets one email with the loan id, the amount due, and the due date; a hard bounce must suppress further mail to that address.
- **Expected output:** a payment-due template with subject, body, and placeholders, a queued send triggered three days before the due date, a retry policy for transient failures, bounce recording with suppression, and tests covering rendering, a single send, retry, and bounce suppression.
- **Pass criteria:** every test passes, lint and type checks pass, the rendered mail carries the right loan id, amount, and due date, a double trigger sends exactly one mail, and a hard bounce suppresses the next send.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1862 tokens to load the full skill; ~52 tokens descriptions-first.

## Done means

- [ ] Every email in the spec has one template in one place, with subject, body, and placeholders.
- [ ] The sending service is wired with the sender identity and the provider connection.
- [ ] Every send is queued; no request waits for the provider.
- [ ] The retry policy is written down, and a rejected address never retries forever.
- [ ] Bounces are recorded, hard-bouncing addresses are suppressed, and failures are visible.
- [ ] A rate limit and a duplicate-send guard cover every trigger.
- [ ] Templates render correctly in both formats, with the right facts and no secrets.
- [ ] Tests cover rendering, single send, retry, and bounce suppression, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] The setup has been handed to code-review and not merged before its verdict.
