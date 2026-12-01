<!--
When to use: for one agent — copy it, write the job, the tools, and the stop rules before the loop starts.
When not to use: for a job a script can do; an agent is a loop with tools and a stop rule, and a script is cheaper when the job has no decisions.
-->

# Agent spec — <name>

## Job

- What it must achieve: <the job, in one sentence>
- Done looks like: <how success is recognised>

## Must never do

- <the list, written down>

## Loop

- Read, plan, act, check — and the check that says whether the last action moved the job forward.

## Tools

| Tool | Input | Output | Failure | Cost |
| --- | --- | --- | --- | --- |
| <tool> | <shape> | <shape> | <what happens> | <read / write / spend> |

- Must never call: <the tools, named>

## Stop rules

- Done: <the condition>
- Stuck: <the condition, and the handoff>
- Ask a human: <the condition, and what is handed over>

## Memory

- Keeps: <what it keeps between steps>
- Never keeps: <secrets, credentials, personal data>

## Tests

- [ ] A job that finishes, a job that gets stuck, and a job that must ask a human — each observed.
