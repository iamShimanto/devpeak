<!--
When to use: for one kind of AI failure — copy it, write the steps for this failure, and run it the moment the failure happens.
When not to use: for a failure nobody has seen; the runbook is written from the first incident, while it is fresh.
-->

# AI incident runbook — <failure kind>

## Failure

- What it looks like: <the wrong answer / abusive output / leak>
- Who sees it: <the user>

## Stop the harm

1. <disable the feature, or the input that triggers it>
2. <tell the users — the incident-comms skill owns the message>

## Record

- Input: <what was sent>
- Output: <what came back>
- Guardrail that should have caught it: <the rule>

## Find the cause

- Prompt, guardrail, or data: <which one, and how it is known>
- The case joins the eval set: <yes — the failure is now a test>

## Fix

- The change: <prompt / guardrail / data>
- The eval set runs green, including the new case, before the feature returns.

## Tell

- What the users are told: <in plain words, what happened and what changed>

## Postmortem

- Recorded: <within days, with the postmortem skill>
