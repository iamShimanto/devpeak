---
name: laravel-queues
description: Add one Laravel queue job the standard way — job, retry policy, idempotency, and visible failures — with a test; use it when the spec calls for background work in Laravel.
invoked-by: model
cost: medium
---

## Purpose

Background work is a job with a contract: what it does, what it retries, when it gives up, and how its failure is seen. This skill adds exactly one queue job per run: the job, its retry policy, its idempotency guard, and the test that proves it behaves. If the spec lists three jobs, run it three times.

A job that fails silently is worse than a job that never ran: the user believes the work happened, and nobody knows it did not. Every job in this skill fails loudly, in a place someone watches.

## Inputs

- The approved spec section for the background work: what it does, what triggers it, and what must happen when it fails.
- The data the job needs, and where it comes from.
- The project's queue setup: the driver, the queues, and the retry and failure conventions.
- The service the job calls, so the job stays thin and the rules stay testable.

## Steps

1. Read the spec section for the background work. Note what triggers the job, what it does, and what must happen when it fails. If the trigger or the failure behaviour is unclear, stop and raise it — do not invent a retry policy.
2. Decide the queue and the retry policy, in writing, before building: how many tries, what backoff, and what happens when the tries run out. Record the decision so a later reader can tell whether a retry is by design or by accident.
3. Write the job thin: it loads its inputs, calls the service that owns the rules, and records the result. Business rules live in the service, never in the job.
4. Make the job idempotent: running it twice must not do the work twice. Give it a guard — a unique key, a status check, or a dedupe — and write down which one, and why it is enough.
5. Make failures visible: a failed job lands in the dead-letter queue or the failure log the team watches, with the input that failed and the error that stopped it. A job that fails silently is unfinished.
6. Write the test for the job, as the php-laravel-testing-specialist defines 'tested': the job runs, retries as stated, gives up as stated, does not duplicate its work on a second run, and its failure is visible.
7. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
8. Hand the job to code-review with the spec section, the retry policy, and the test results attached. Do not merge, and do not start the next job, until the review verdict is in.

## Outputs

- One complete queue job: the job, its retry policy, its idempotency guard, and its visible failure path.
- A written retry policy for the job, with the reason.
- A test covering the job's run, retry, give-up, and idempotency, handed to code-review with the test results attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The job can retry forever, it will succeed eventually | A job that retries forever blocks the queue and hides the failure that should have been fixed |
| Idempotency can be added later | The second run happens before later arrives, and the work is done twice — charged twice, emailed twice, created twice |
| A failed job can just disappear | A job that fails silently is a promise the project believes and cannot keep |
| The rules can live in the job, it is only one job | The rules in the job cannot be reused or tested without running the queue |

## Red flags

- The job has no stated retry policy, or retries forever.
- Running the job twice does the work twice.
- A failed job leaves no trace in the dead-letter queue or the failure log.
- Business rules live in the job instead of the service.
- The job's failure behaviour was never tested.
- The queue the job runs on is not named anywhere.

## Golden run

- **Brief/input:** the spec asks for a job that sends a receipt email after an order is placed — retried three times with backoff, never sent twice, and visible in the failure log if it gives up.
- **Expected output shape:** a thin job calling the email service, a written retry policy (three tries, backoff, dead-letter on give-up), an idempotency guard on the order, and a test covering run, retry, give-up, and no-duplicate.
- **Pass criteria:** the job runs, retries as stated, gives up as stated, a second run sends nothing twice, the failure is visible, and all tests pass.
- **Cost:** medium — one focused run, local only, no external calls.
- **Context:** ~1338 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] The job matches the spec: the right trigger, the right work, the right failure behaviour.
- [ ] The retry policy is written down with the reason.
- [ ] The job is idempotent: a second run does not do the work twice.
- [ ] Failures are visible in the dead-letter queue or the failure log, with the input and the error.
- [ ] Business rules live in the service, not the job.
- [ ] The job's test covers run, retry, give-up, and idempotency, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass; spec gaps were raised, not hidden.
- [ ] The job has been handed to code-review and not merged before its verdict.
