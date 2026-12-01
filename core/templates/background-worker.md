<!--
When to use: when a service needs a long-lived process that drains one or more queues — emails, jobs, events — separate from the web server.
When not to use: for a job that runs on a clock — use the cron-job template; for a single job type, the queue-job template covers the job itself.
-->

# Background worker: <WorkerName>

This spec defines one worker process, `<WorkerName>` — the queues it drains, its concurrency, shutdown, and crash behaviour.

## Purpose and queues

- `<WorkerName>` drains these queues, in this priority order: `<1. <queue> — <what-it-carries>>`, `<2. <queue> — <what-it-carries>>`.
- It handles these job types: `<JobName>` (see its queue-job spec), `<JobName>`, `<JobName>`.
- The worker does no HTTP serving and takes no direct requests; the web server only enqueues.
- A queue the worker does not drain is a configuration bug: every queue in the system names its worker here or in another worker's spec.

## Concurrency

- Concurrency: `<n>` jobs at once; the number comes from `<basis, e.g. the downstream service allows <n> parallel calls / the database pool has <n> connections>`.
- Long jobs and short jobs `<share one pool | run in separate pools>`, because `<reason>`.
- A single job type may take at most `<n>` of the slots, so one flood cannot starve the others.
- Concurrency is set by `<config, e.g. env var <VAR>>`; changing it needs a restart, not a code change.

## Startup and shutdown

- On startup the worker connects to `<queue-store>` and `<database>`, logs its version and queue list, and starts draining.
- On shutdown signal (`SIGTERM`): it stops taking new jobs, waits up to `<seconds>` for running jobs to finish, then exits.
- A job still running after the wait is `<abandoned-and-retried | allowed to finish>` — pick one; the job's own retry policy covers the abandoned case.
- The process exits with code `<code>` on a clean shutdown and `<code>` on a crash; the supervisor restarts it per `<restart-policy>`.

## Crash behaviour

- If the worker crashes mid-job, the job is `<retried by the queue after <timeout> | marked failed>`; it is never silently lost.
- A crash loop (more than `<n>` restarts in `<minutes>`) stops the restarts and pages `<channel>` — restarting forever hides the cause.
- The worker logs startup, shutdown, each job start and finish, and every crash with `<log-fields>`.
- State the worker keeps in memory is `<what, e.g. nothing — all state is in the queue and database>`; a restart loses nothing it needs.

## Health and visibility

- Health is reported by `<mechanism, e.g. a heartbeat row updated every <seconds> / an HTTP /health endpoint on port <port>>`.
- A worker that has not heartbeated for `<seconds>` is treated as down and alerted on `<channel>`.
- Queue depth, jobs processed, jobs failed, and processing time are visible in `<dashboard-or-metrics>`.
- The worker's version is logged at startup and exposed in `<where>`, so a deploy can be confirmed as actually running.

## Tests to write

- The worker drains a queued job end to end, drains two queues in priority order, and respects its concurrency cap.
- SIGTERM mid-job: no new job starts, the running job finishes or is safely retried, and the process exits cleanly.
- A crashing job does not kill the worker, and a crash loop triggers the alert instead of restarting forever.
