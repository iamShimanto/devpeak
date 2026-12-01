---
name: logging-setup
description: Set up structured logging for one service — what is logged, at which level, in which shape, and where the logs go; use it when a service starts and whenever debugging means guessing.
invoked-by: both
cost: medium
---

## Purpose

A service without logs is a service that cannot be debugged, and a service with noisy logs is a service that cannot be debugged either. Logging-setup gives the service one log shape: structured lines with time, level, service, request id, and message, at levels that mean something — error for failures, warn for trouble ahead, info for what happened, debug only when asked. A log line that cannot be searched by request id is a log line that helps nobody.

The setup also draws the line around what logs may never hold. Secrets, tokens, passwords, and personal data never appear in a log line — the logger redacts them by field name before the line is written, and the setup proves it with a test that logs a fake secret and checks the output. A secret in a log is a secret in a store that keeps everything.

## Inputs

- The service and its runtime.
- The log levels the team uses, and what each level means.
- Where the logs go: a file, a collector, or the platform's log stream.
- The fields that must never be logged: secrets, tokens, passwords, personal data.

## Steps

1. Pick the log shape from the logging-config template in core/templates/logging-config.md: one JSON line per event, with time, level, service, request id, and message — the same shape in every service.
2. Wire the logger into the service's entry point so every request gets an id at the edge, and the id follows the request through services, queues, and jobs.
3. Set the levels: error for failures, warn for trouble ahead, info for what happened, debug behind a flag. A level that is used for everything is a level that means nothing.
4. Add the redaction list — secret, token, password, and personal-data field names — and prove it: log a fake credential through the logger and check the output holds the field name and a redacted marker, never the value.
5. Point the logs at their destination — file, collector, or platform stream — and confirm a line written by the service appears there within seconds. A log that goes nowhere is a log that does not exist.
6. Record the shape, the levels, and the destination in the runbook, so the next person reading the logs knows what each line means and where to find it.

## Outputs

- A logger wired into the service, with the standard shape and levels.
- A redaction proof: a fake credential logged, and the output holding only the marker.
- A confirmed destination where the service's lines appear.
- A runbook note naming the shape, the levels, and the destination.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Console prints are logging, we can add structure later." | Unstructured prints cannot be searched by request id; the shape is set now, before the first incident needs it. |
| "Debug logs can stay on, more detail is always better." | Debug everywhere drowns the errors; debug is behind a flag, and the flag is off in production. |
| "Nobody would log a secret on purpose." | Secrets reach logs by accident — a request body, an error dump; the redaction list is what catches the accident. |
| "The logs go to the console, that is enough." | A console that nobody reads after the process ends is not a destination; the logs land somewhere they can be searched later. |

## Red flags

- Log lines have no request id, or no consistent shape across services.
- A secret, token, or password appears in a log line.
- Debug logging is on in production, or levels are used without meaning.
- The logs have no confirmed destination, or the destination is never checked.
- The runbook does not say what the log shape is or where the logs live.

## Golden run

- **Input:** a Node service that prints unstructured messages, with no request id and no log destination.
- **Expected output:** a structured logger with the standard shape, request ids from the edge, a redaction proof with a fake credential, and lines visible at the destination.
- **Pass criteria:** every line carries time, level, service, request id, and message; the redaction proof shows the marker and never the value; a line written by the service appears at the destination.
- **Cost:** medium — logger, redaction proof, destination check.
- **Context:** ~1254 tokens to load the full skill; ~45 tokens descriptions-first.

## Done means

- [ ] Every log line carries time, level, service, request id, and message in one shape.
- [ ] Levels mean what the team says they mean, and debug is off in production.
- [ ] The redaction proof shows a fake credential reduced to a marker, never the value.
- [ ] A line written by the service appears at its destination within seconds.
- [ ] The runbook names the shape, the levels, and the destination.
- [ ] The setup came from the logging-config template, and any change to the template is named.
