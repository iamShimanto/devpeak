<!--
When to use: before a launch, after a scaling change, or whenever slowness is suspected — one load test, one traffic shape, one breaking point.
When not to use: do not run a load test against production without explicit approval, and never load-test a third-party API beyond its stated limits.
-->

# Load test plan: <Service or endpoint>

This plan defines one load test: the traffic shape, the limits it must hold, and the breaking point it is trying to find.

## Target

- Target: <e.g. `GET /api/<resource>` on `<environment>` — never production unless approved below>.
- Environment: <staging / a load-test copy> — data: <e.g. <n> rows, seeded to match production shape>.
- Approval to run: <who approved it, and the date — required before any run against shared infrastructure>.

## Traffic shape

- Users: <e.g. ramp from 0 to <n> virtual users over <n> minutes, hold <n> minutes, ramp down>.
- Requests: <e.g. <n> requests per second at peak, mix: 70% reads, 20% writes, 10% searches>.
- Think time: <e.g. 1–3 seconds between requests per user — real users pause>.
- Duration: <e.g. 30 minutes at peak load>.

## Limits to hold

| Metric | Limit |
| ------ | ----- |
| p95 latency | <e.g. under 300ms> |
| p99 latency | <e.g. under 800ms> |
| Error rate | <e.g. under 0.1%> |
| Throughput | <e.g. at least <n> requests per second> |
| CPU / memory | <e.g. under 70% on the app servers> |
| Database | <e.g. under 50 active connections> |

## Breaking point

- The test keeps raising load past the limits until: <the first limit breaks, or the service errors>.
- Record the breaking point: <users, requests per second, and which limit broke first>.
- The breaking point is the finding — a test that never breaks only proves the load was too low.

## What is measured

- Latency percentiles, error rate, throughput, CPU, memory, database connections, queue depth.
- Baseline: <the numbers from the last run, for comparison>.
- Tool: <e.g. k6 / locust> — script at `<path>`.

## Safety

- Run against: <staging or an isolated copy — never production data>.
- Third-party calls are: <mocked / rate-limited / excluded — say which>.
- Abort rule: <stop the run if error rate passes <n>% or latency passes <n>ms for <n> minutes>.
- Notify: <who is told before the run, e.g. `#<channel>`>.

## Results

- Run date: <date> — result: <pass / fail>.
- Breaking point found: <numbers> — first limit broken: <which one>.
- Fix: <what changed after the run, or "none needed">.
- Next run: <date or trigger, e.g. before the next launch>.
