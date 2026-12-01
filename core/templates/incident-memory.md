<!--
When to use: recording one incident as durable memory — what broke, why, what fixed it, and what now prevents it.
When not to use: for a bug that was fixed without a lesson (that belongs in the session summary); for blame — the record is about the cause, not the person.
-->

# Incident — <short name>

Date: <YYYY-MM-DD>
Severity: <what it cost the user or the project, in one line>

## What broke

<What the user saw, and what the system did instead.>

## Cause

<The root cause, with the evidence that proves it — not the first suspect, the cause.>

## Fix

<What fixed it, with the file or change reference.>

## Prevention

<What now stops it happening again: the instinct, the test, or the check — with its reference. If nothing prevents it yet, say so plainly instead of inventing one.>

## Related

- Session: <.devpeak/memory/sessions/YYYY-MM-DD-<slug>.md>
- Fact: <.devpeak/memory/facts.md — the entry this incident changed or added>
- Instinct: <.devpeak/memory/instincts/approved/<id>.md, if one was approved>
