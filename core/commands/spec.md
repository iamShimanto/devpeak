---
name: spec
description: "Turn an approved brief into a buildable spec: data model, API contract, tasks, risks and a done-checklist; use it after the brief is approved and before any building starts."
cost: medium
model_tier: strong
group: start-plan
---

## Purpose

Turn an approved brief into a buildable spec: data model, API contract, tasks, risks and a done-checklist; use it after the brief is approved and before any building starts.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:research-lead | Runs the research-first gate: every unfamiliar item has a citation before the spec cites it. |
| 2 | skill:research-first | Writes the research brief for the unfamiliar items and assembles the evidence pack. |
| 3 | agent:technical-director | Owns the architecture: data model, API contract, tasks and risks. |
| 4 | skill:spec-writer | Writes the spec from the brief, in the spec template, citing the evidence pack. |

## Inputs

- The approved brief.
- The spec template from core/templates/spec.md, with its Sources section for the research-first gate.
- The evidence pack, signed by the research-lead.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: spec written — data model, API contract, tasks, risks, done-checklist.
```

## Done means

- [ ] Every task in the spec names its module and its done-checklist.
- [ ] The API contract states status codes and error shapes.
- [ ] Risks are written down with what would trigger each one.
- [ ] The Sources section cites the evidence pack for every unfamiliar item — no claim from memory.
