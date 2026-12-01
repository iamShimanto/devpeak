# Observability

Observability is the ability to answer, from outside the system, "is it working, and if not, what is wrong?" Build it in from the start; it cannot be bolted on during an outage.

## Structured logs

- Logs are structured: one event per line, with named fields — time, level, service, request id, message. No free-form paragraphs that a tool cannot parse.
- Why: a human reads one log line; a team reads thousands. Structured fields are what let a search find the five lines that matter.
- Every request carries an id through the whole system, and the id appears in every log line for that request.
- Why: without a shared id, a request's story is scattered across services and cannot be reassembled when it fails.

## What to log, and what never to log

- Log what happened and what was decided: requests, key business events, errors with context. Do not log secrets, passwords, tokens, or personal data.
- Why: logs are copied, kept for months, and read by people who should never see a credential. A secret in a log line is a secret in every backup.
- Log errors with enough context to act on them, and log successes sparingly. A system that logs everything logs nothing useful.

## Health and metrics

- Every service has a health endpoint that answers honestly: up, down, or degraded, with its dependencies checked.
- Why: a health check that always says "up" is a decoration. It must fail when the database is down, or it will hide the outage it exists to reveal.
- Metrics answer "is it working": request rate, error rate, latency, queue depth, and the health of each dependency. If a metric cannot answer a question the team actually asks, it is noise.
