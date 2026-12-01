---
name: logging-review
description: Review the logs one change adds — what is logged, what must never be logged, levels, and the request id — before it ships; use it when a change adds or changes logging.
invoked-by: both
cost: medium
---

## Purpose

Logs are the record the team reads when production breaks — and the leak the team forgets when it writes them. A log line that carries a borrower's phone number, a request body that includes a password, an error level on an expected 404: each is a small line with a large consequence. Logging-review reads every log line a change adds or changes and asks three questions: does it help someone fix the next incident, does it leak anything it must not, and is its level honest.

The review starts from the log output, not the code. Read what the change actually writes — the message, the fields, the level — as it would appear in production. A log that says "error" with no context helps nobody; a log that carries personal data helps an attacker; a log at the wrong level trains the team to ignore the alerts that matter.

The neighbours draw the boundary of this skill. logging-setup sets up logging for a project — logging-review judges the log lines one change adds. audit-log records who changed which row, for accountability — logging-review checks operational logs, and hands accountability questions there. ai-telemetry logs AI calls with latency and cost, never user data — logging-review applies the same never-user-data rule to every log line.

## Inputs

- The change's log lines: message, fields, and level, as they appear in production.
- The logging policy: what must never be logged, the level rules, and the request-id rule.
- A sample of production logs, so the new lines can be judged against what the team actually reads.
- The alert rules: which levels page, which levels only notify, and what noise they already carry.

## Steps

1. List every log line the change adds or changes, with its level and its fields. A line with no request id, or a line whose message says nothing about what happened, is a finding before any judgement is made.
2. Check for leaks first. Personal data — names, phones, national ids, emails — and secrets — passwords, tokens, keys — must never appear in a log, in the message or in a dumped object. A request body logged whole is a leak until proven otherwise. Any leak is blocking.
3. Check the levels. An expected outcome — a 404 for an unknown record, a validation failure — is not an error; logging it as one is alert noise, and noise trains the team to ignore real errors. A real failure logged as info is invisible. Each line's level must match what happened.
4. Check the usefulness. A log line must carry what the next debugger needs: what happened, to which record, and what to do next. "Error 42" with no record id and no action is a finding; a line that duplicates another line's information is a finding.
5. Check the volume and the cost. A line logged per row in a 480,000-row loop, or a debug line left on in production, is a finding — logs are storage and money as well as information.
6. Sort findings by severity — blocking (personal data or a secret logged, a password in a dumped body), major (wrong level on a frequent path, a useless message on a failure path), minor (missing request id, duplication) — and give the verdict: APPROVED when there are no blocking findings, NEEDS CHANGES otherwise.
7. Hand the findings to the author with concrete fixes, each tied to a log line — "log the borrower id, not the phone number, on the failed-payment line" is a fix; "clean up the logs" is not.

## Outputs

- Findings grouped by severity: blocking, major, minor, each tied to a log line.
- The leak verdict: no personal data and no secret in any new log line.
- The level verdict: every line's level matches what happened.
- A verdict: APPROVED or NEEDS CHANGES, with the reason in one sentence.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The logs are only read inside the team | Inside the team is still outside the user's consent — a log file, a screenshot, a support ticket all carry the data out |
| The 404 is an error to the user, so error level is right | The level is for the team, not the user — an expected outcome at error level is noise, and noise hides real errors |
| The body is useful for debugging | A whole body is useful and a leak at once — log the fields the debugger needs, never the whole body |
| The line is only debug, it will not run in production | A debug line left in production code runs in production — the level is decided by the code, not the intent |

## Red flags

- Personal data or a secret in any log line, message or field.
- A whole request or response body logged.
- An expected outcome logged at error level, or a real failure at info.
- A failure logged with no record id and no action.
- A log line per row in a large loop, or a debug line left on in production.
- A verdict of APPROVED with a blocking finding still open.

## Golden run

- **Input:** a change adds 12 log lines to the loans service. Two log full borrower phone numbers. One logs the whole login request body, including the password field. Three log expected 404s at error level. One failure line carries no request id.
- **Expected output:** a review with 2 blocking findings (phone numbers logged; the password field in a dumped request body), 1 major (expected 404s at error level — alert noise), 1 minor (a failure line with no request id), a NEEDS CHANGES verdict, and a concrete fix per finding: log the borrower id instead of the phone, log named fields instead of the whole body, drop the 404s to info, add the request id.
- **Pass criteria:** every new log line was listed with its level and fields, leaks were checked first, every level was judged against what happened, every finding names its log line, and the verdict matches the findings.
- **Cost:** medium — one log read against the logging policy.
- **Context:** ~1643 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] Every new or changed log line is listed with its level and fields.
- [ ] No personal data and no secret appears in any new log line.
- [ ] No whole request or response body is logged.
- [ ] Every line's level matches what happened.
- [ ] Every failure line carries the record id and the next action.
- [ ] No log line runs per row in a large loop, and no debug line is left on.
- [ ] Findings are grouped by severity, each with a concrete fix.
- [ ] The verdict is APPROVED only with zero blocking findings.
