---
name: background-worker
description: Run one background worker process — its supervision, its scale, and its dead-letter handling — so queued work keeps running when a job fails; use it when queued work needs a process that owns it.
invoked-by: model
cost: medium
---

## Purpose

A queue with no worker is a pile of work nobody does, and a worker that dies silently is the same pile with better paperwork. This skill sets up exactly one background worker process in one run — one process that owns one queue, runs its jobs, restarts when it crashes, scales by a stated rule, and puts work it cannot finish somewhere visible instead of dropping it. The web process stays free to answer requests, and the queued work keeps running even when one job fails.

That process is what makes this skill different from node-queues: node-queues is one job — its definition, its retries, and its idempotency — while background-worker is the worker process that runs jobs, the supervision that keeps it alive, and the scale that decides how many of it there are. A job definition says what to do; the worker process is what actually does it, again and again, while the service is running.

One worker process owns one queue in one run — one kind of work, one concurrency, one dead-letter rule. A worker that pulls from every queue at once cannot be scaled, stopped, or reasoned about per kind of work.

## Inputs

- The approved spec, with the queue the worker owns and the jobs it runs.
- The project's queue setup: the connection, the queue name, and how jobs are defined.
- The job definitions the worker will run, and what "done" and "failed" mean for each.
- The project's process supervision: how processes start, restart, and shut down.
- The project's logging, metrics, and alerting, so worker health has somewhere visible to go.
- The deployment shape: where the worker runs, and how many copies of it may run at once.

## Steps

1. Read the spec for the worker. Note the queue it owns, the jobs it runs, and the concurrency it needs. If any of those are missing, stop and raise it — do not point a worker at a queue the spec never named.
2. Define the worker process in one place: its entry point, the queue it consumes, and the job handlers it registers. The process owns one queue; it never pulls work from a queue it was not given.
3. Wire the supervision: the process starts with the service, restarts on crash, and stops gracefully — finishing the job in hand, or returning it to the queue, before it exits. A worker killed mid-job must not lose that job.
4. Set the concurrency and write it down: how many jobs run at once, and why that number is safe for the work and the database. Concurrency is a decision, not a default left at whatever the library ships.
5. Handle failure where the worker can see it: a job that fails retries under its own policy, and a job that gives up goes to the dead-letter queue with its id, its payload id, and its last error — never dropped, never retried forever.
6. Make the worker's health visible: a job that gives up is logged and visible where the team watches, the queue depth is measurable, and a worker that has stopped processing is noticeable before users complain.
7. Decide the scale rule and write it down: when a second worker is added, how many may run at once, and what stops two workers from doing the same job. Scale is stated before it is needed, not invented during an outage.
8. Write the tests: the worker runs a job to completion, returns a failed job to the queue on a crash, sends a given-up job to the dead-letter queue, and shuts down gracefully without losing a job in hand. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
10. Hand the worker to code-review with the concurrency, the scale rule, the dead-letter rule, and the test results attached. Do not merge, and do not build the next worker, until the review verdict is in.

## Outputs

- One worker process: entry point, queue, and registered job handlers.
- Written supervision: start, restart on crash, and graceful shutdown.
- A written concurrency, with the reason that number is safe.
- Dead-letter handling: a given-up job is kept, with its id and last error.
- Visible health: failures logged, queue depth measurable, a stalled worker noticeable.
- Passing tests for completion, crash return, dead-letter, and graceful shutdown.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The web process can run the jobs too, it is already running | Slow work in the web process is slow responses for users, and a deploy kills the job in hand |
| A crash can just restart the process, the job will come back | A restart without a graceful shutdown loses the job in hand, or runs it twice with no record |
| Dead-letter handling can wait, failures are rare | Rare failures with nowhere to go are the ones nobody notices until a user complains |
| Concurrency can stay at the default, it worked in development | Development load is not production load; an unwritten concurrency is a guess that breaks under load |
| One worker can pull from every queue, it is simpler to run | Simpler to run, impossible to scale or stop per kind of work — and one bad queue starves the rest |

## Red flags

- The worker pulls from a queue the spec never named.
- A crash loses the job in hand, or leaves no record it ran twice.
- A job that gives up is dropped, or retries forever.
- A stalled worker is invisible until users complain.
- Concurrency or scale is unwritten, or left at a library default.
- Two workers can do the same job with nothing stopping them.
- The worker was added without a test for the graceful-shutdown case.

## Golden run

- **Input:** the spec asks for a worker for a loans API with users, loans, and payments: one process owns the payment-reminder queue, runs up to 5 reminders at once, restarts on crash, and sends given-up reminders to the dead-letter queue.
- **Expected output:** a worker process with its entry point, queue, and handler, written supervision and concurrency of 5, dead-letter handling with job id and last error, visible queue depth, and tests covering a completed reminder, a crash that returns the job, a given-up reminder in the dead-letter queue, and a graceful shutdown.
- **Pass criteria:** every test passes, lint and type checks pass, a crashed job returns to the queue, a given-up job lands in the dead-letter queue with its id and last error, and a graceful shutdown loses no job in hand.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1969 tokens to load the full skill; ~48 tokens descriptions-first.

## Done means

- [ ] The worker process is defined in one place, owning one queue.
- [ ] Supervision is wired: start, restart on crash, and graceful shutdown.
- [ ] Concurrency is written down, with the reason that number is safe.
- [ ] A job that gives up goes to the dead-letter queue with its id and last error.
- [ ] Worker health is visible: failures logged, queue depth measurable, stalls noticeable.
- [ ] The scale rule is written down, including what stops two workers doing the same job.
- [ ] The worker runs jobs only; job definitions live with the jobs, not in the process.
- [ ] Tests cover completion, crash return, dead-letter, and graceful shutdown, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass; spec gaps were raised, not hidden.
- [ ] The worker has been handed to code-review and not merged before its verdict.
