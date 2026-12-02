---
name: help
description: "Show what DevPeak can do: list every command, skill, agent and rule grouped by job, and say what to do next; use it when someone asks what the studio offers."
cost: low
model_tier: fast
group: start-plan
---

## Purpose

Show what DevPeak can do: list every command, skill, agent and rule grouped by job, and say what to do next; use it when someone asks what the studio offers.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | skill:studio-help | Presents the roster grouped by job, exactly as listed, with one next step. |
| 2 | agent:producer | Points the answer at the user's current stage in the flow. |

## Inputs

- Nothing the user needs to provide.
- The user's current stage, if they already have a project.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: roster shown (110 commands, 153 skills, 90 agents, 35 rules) + one recommended next step.
```

## Done means

- [ ] Every command group is listed with its commands.
- [ ] No skill, agent, rule or command is listed that does not exist.
- [ ] One next step is named explicitly.
