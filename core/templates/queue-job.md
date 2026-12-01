<!--
When to use: when a request must hand slow or unreliable work to the background — an email, a report, a third-party call — instead of doing it inline.
When not to use: for work the user is waiting on in the same request — do it inline; for work on a fixed schedule, use the cron-job template instead.
-->

# Queue job: <JobName>

This spec defines one background job, `<JobName>` — its trigger, payload, retry policy, idempotency, and how failures stay visible.

## Trigger and purpose

- Triggered by `<trigger, e.g. <Service> after a <Resource> is created, or the webhook receiver for <Event>>`.
- The job does `<work, in one sentence>` and nothing else; a job that grows a second purpose is split.
- Enqueueing happens inside `<transaction-or-step, e.g. the same database transaction as the record it acts on>` so the job and its record cannot disagree.
- The job's queue is `<queue-name>`; its priority relative to other jobs is `<priority>`.

## Payload

- Payload fields: `<field>` (`<type>`, `<meaning>`), one line per field — ids and references only.
- Never put a full record, a file's bytes, a password, or a secret into the payload; the job re-reads what it needs from the database.
- Payload size stays under `<bytes>`; anything larger is stored first and referenced by id.
- The payload is versioned as `<version>`; a job with an unknown version is dead-lettered, not guessed at.

## Processing steps

- Step 1: load `<record>` by id; if it is gone, finish successfully — the work is already moot.
- Step 2: `<main-step, e.g. call <external-service> with <arguments>>`.
- Step 3: `<follow-up-step, e.g. mark the record <state> and emit <event>>`.
- Each step is safe to run twice; the idempotency section below says how.

## Retry policy

- On a transient failure: retry `<n>` times with `<backoff, e.g. exponential backoff starting at <seconds>, capped at <minutes>>`.
- On a permanent failure (`<examples, e.g. 400 from the provider, record deleted>`): do not retry — fail at once.
- After the last retry, the job moves to `<dead-letter-queue-or-table>` and an alert fires per the failure-visibility section.
- A retry never re-sends a side effect that already succeeded; guard each effect with the idempotency key below.

## Idempotency

- Idempotency key: `<key, e.g. <record-id>:<action>>`, stored in `<storage>` before the side effect runs.
- If the key already exists, the job returns success without repeating the side effect.
- Keys are kept for `<retention>`; after that, a duplicate delivery is treated as new and must still be harmless.
- Concurrent runs of the same job for the same key are prevented by `<lock-mechanism>`; the loser exits quietly, not as a failure.

## Failure visibility

- Every attempt logs `<log-fields, e.g. job id, key, attempt number, error>`; the final failure logs the full error.
- A dead-lettered job is visible in `<dashboard-or-table>` and alerting goes to `<channel>` within `<minutes>`.
- A human can retry a dead-lettered job from `<how>`; retrying reuses the original payload and key.
- The job's success rate and retry count are measured in `<metrics-place>`; a rate below `<threshold>` pages on-call.

## Tests to write

- Happy path, missing record, transient failure then success on retry, and permanent failure with no retry.
- The same payload processed twice, and two concurrent runs for the same key — the side effect happens exactly once.
- A job that fails all retries lands in the dead-letter store and raises the alert.
