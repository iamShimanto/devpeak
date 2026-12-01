# Queue code

A queue moves slow work out of the request so the user gets an answer now and the work still happens. These rules keep that work reliable.

## Jobs are idempotent

- Every job can run twice and produce the same result as running once. Use a unique key per job and check it before doing the work.
- Why: queues redeliver. A job that is not safe to repeat will charge a customer twice, send an email twice, or create a duplicate record the moment a worker restarts mid-job.
- A job takes its inputs as plain data in the payload, not by reading request state or in-memory values that will not exist when the worker picks it up.

## Retry and backoff

- Every job names its retry limit and its backoff in the job definition: how many tries, and how long the wait grows between them.
- Why: a job with no limit retries forever and burns the queue; a job that retries instantly hammers a failing service at the worst moment.
- Retries are for transient failures — a timeout, a busy service — not for bad input. A job that fails because its data is wrong goes to the dead-letter queue, not back into the retry loop.
- Why: retrying bad data is a slow way of doing nothing, and it hides the real bug behind a wall of identical failures.

## Dead letters and visibility

- Every queue has a dead-letter queue, and someone watches it. A job that exhausts its retries lands there with its payload and its error, and the team is told.
- Why: a failed job nobody sees is a customer whose order never shipped and nobody knows why.
- No business logic hides in the queue configuration. The queue decides when and how often a job runs; the job itself decides what the work means.
- Why: rules buried in queue settings are invisible to the person reading the code, so they get changed by accident and nobody can review them.
