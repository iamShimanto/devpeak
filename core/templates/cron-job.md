<!--
When to use: when work must run on a clock — a nightly cleanup, a daily digest, an hourly sync — rather than in response to a request.
When not to use: for work triggered by a user action or an incoming event — use the queue-job or event-handler template; for a one-off task, run it by hand.
-->

# Cron job: <JobName>

This spec defines one scheduled job, `<JobName>` — its schedule, what it does, its overlap rules, and what happens when it fails.

## Schedule

- Runs at `<cron-expression>` in timezone `<timezone>` — write the expression and the plain-English reading together.
- Expected duration: under `<minutes>`; the job must finish well before its next run.
- The schedule is defined in `<where, e.g. the scheduler config / deployment>`; changing it needs no code change, only a config change.
- Daylight-saving changes: the job runs on `<wall-clock-or-UTC-rule>`; state the rule, because a missed or doubled run matters here.

## What it does

- Step 1: `<step, e.g. select <records> matching <condition>>`.
- Step 2: `<step, e.g. process each one with <service-or-job>>`.
- Step 3: `<step, e.g. write a summary row to <table> with counts>`.
- The job's scope is bounded: at most `<n>` items per run; anything beyond that waits for the next run.
- The job never sends user-facing output directly — it enqueues work or writes records that other code sends.

## Overlap rules

- If the previous run is still going when the next is due, the new run `<skips | queues | waits>`, because `<reason>`.
- Overlap is prevented by `<mechanism, e.g. a lock row in <table> with a <minutes> expiry>`; a stale lock from a crashed run expires after `<minutes>`.
- A skipped run is logged as a skip, not as a failure, and the next run picks up the missed work by `<how, e.g. processing everything older than <cutoff>>`.
- Never run the same job from two servers at once unless this spec explicitly allows it and says how they split the work.

## Failure behaviour

- One bad item never fails the whole run: log it, count it, and continue with the next item.
- If more than `<n>` items fail, or the job itself crashes, the run is marked failed and `<alert-channel>` is notified within `<minutes>`.
- A failed run is safe to re-run by hand from `<how>`; re-running processes only the items the failed run missed, never duplicates.
- The job's last-run status — started, finished, items processed, items failed — is stored in `<where>` and visible in `<dashboard>`.

## Data and safety

- The job reads and writes only `<tables-or-services>`; it never touches `<out-of-scope>`.
- Destructive steps (deletes, bulk updates) are limited to `<limit>` per run and logged with the affected ids.
- The job runs as `<service-account-or-role>` with only the permissions it needs.
- A dry-run mode exists (`<how-to-run-it>`) that reports what would change without changing anything.

## Tests to write

- A run over an empty set, a run over a full set, a run where one item fails, and a run where the lock is already held.
- A run that is interrupted half-way, then re-run — no item is processed twice and none is missed.
- The dry-run mode: it changes nothing and its report matches what a real run would do.
