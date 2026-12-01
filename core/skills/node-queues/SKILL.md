---
name: node-queues
description: Add one BullMQ background job to a Node service — job definition, queue, retry and backoff policy, idempotency, and failure visibility; use it when a request must hand slow work to a worker instead of doing it inline.
invoked-by: model
cost: medium
---

## Purpose

Some work does not belong in the request: sending an email, generating a file, calling another service, or anything slow enough that the user should not wait for it. This skill adds exactly one BullMQ job to a Node service in one run — one job definition, one queue, one retry and backoff policy, one idempotency rule, and one place where failures are seen. A job that runs silently, retries forever, or runs twice without anyone noticing is worse than no job at all, because the failure is invisible until a user complains.

The request enqueues the job and returns; the worker does the work. The job's payload is small and plain data — ids, not whole records — so a retry works from the same payload. For the generic first-time queue setup, use the queue-setup skill instead; this skill goes deeper on the BullMQ job itself — its retries, its idempotency, and what "done" and "failed" mean for it.

## Inputs

- The approved spec, with the job's purpose, its trigger, its payload, and what "done" means for it.
- The project's BullMQ setup: the connection, the queue the job belongs to, and how workers run.
- The data model the job reads or writes.
- The project's logging and alerting, so failures have somewhere visible to go.
- The service the job belongs to, and the request that enqueues it.

## Steps

1. Read the spec for the job. Note its purpose, its trigger, its payload, and what "done" means. If any of those are missing, stop and raise it — do not invent the payload while writing the worker.
2. Define the job in one place: its name, its payload shape, and the worker function that does the work. The payload carries ids, not whole records, and only plain data that survives a round trip through the queue. BullMQ custom job ids must not contain `:` — BullMQ rejects them (`Custom Id cannot contain :`) — so build ids and idempotency keys from characters BullMQ accepts.
3. Create or reuse the queue, with its name and connection written down. One queue per kind of work; do not share a queue across unrelated jobs.
4. Set the retry and backoff policy and write it down: how many attempts, how long between them, and which failures are retryable. A failure that will never succeed on retry — a bad payload, a missing record — must not retry.
5. Make the job idempotent: the worker must be safe to run twice with the same payload, and the second run must change nothing. Give the job a stable idempotency key derived from the work itself, and check it before doing anything irreversible.
6. Wire the enqueue call into the request: the request validates its input, enqueues the job with its payload, and returns. The request never waits for the worker and never does the job's work inline.
7. Make failures visible: a job that gives up logs the failure with the job id, the payload id, and the last error, and the failure is visible where the team watches — a dead-letter queue, a dashboard, or an alert — not only in a log file nobody reads.
8. Write the tests: the job does the work when the payload is good, retries as stated when the work fails transiently, gives up as stated when it fails for good, and running it twice with the same payload changes nothing the second time. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
10. Hand the job to code-review with the retry policy, the idempotency rule, and the test results attached. Do not merge, and do not add the next job, until the review verdict is in.

## Outputs

- One BullMQ job: definition, queue, worker, and enqueue call.
- A written retry and backoff policy, including which failures do not retry.
- An idempotency rule, with a stable key and a double-run test.
- Failure visibility: a job that gives up is logged and visible where the team watches.
- Passing tests for the job, including retry, give-up, and double-run cases.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The payload can carry the whole record, it is simpler | A stale record retries against old data; an id retries against the truth |
| Retries can be the default, the policy does not need writing down | An unwritten policy retries a hopeless failure forever and hides it as "still trying" |
| This job runs once, it does not need to be idempotent | Queues redeliver; "runs once" is a hope, not a guarantee, and the second run must be safe |
| Failures can stay in the log, the team will check | Nobody checks a log file nobody reads; a failure with no watcher is a silent failure |

## Red flags

- The request waits for the worker or does the job's work inline.
- The payload carries a whole record instead of an id.
- A failure that can never succeed still retries.
- Running the job twice with the same payload changes something twice.
- A job that gives up leaves no trace where the team watches.
- The job was added without a test for the give-up case.

## Golden run

- **Brief/input:** the spec asks for a welcome-email job: after signup, the request enqueues a job with the new user's id; the job sends one email, retries up to 3 times with backoff on transient failures, and never retries a missing user.
- **Expected output shape:** a job definition with an id payload, a queue, a worker, an enqueue call in the signup request, a written retry policy, an idempotency key on the user id, and tests covering success, transient retry, give-up on a missing user, and a double run that sends one email.
- **Pass criteria:** every test passes, lint and type checks pass, a double run sends exactly one email, and a job that gives up is logged with its job id and visible where the team watches.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1831 tokens to load the full skill; ~54 tokens descriptions-first.

## Done means

- [ ] The job is defined in one place, with its name, payload shape, and worker.
- [ ] The payload carries ids and plain data only, not whole records.
- [ ] The retry and backoff policy is written down, including which failures do not retry.
- [ ] The job is idempotent, with a stable key and a double-run test proving the second run changes nothing.
- [ ] The request enqueues the job and returns; it never waits for the worker.
- [ ] A job that gives up is logged with its job id and payload id, and visible where the team watches.
- [ ] Tests cover success, transient retry, give-up, and double run, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass; job gaps were raised, not hidden.
- [ ] The job has been handed to code-review and not merged before its verdict.
