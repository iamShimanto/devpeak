---
name: research
description: Research first, code second: check current official documentation for an unfamiliar library, API or pattern before the spec cites it; use it whenever the plan touches something the studio has not used before.
cost: medium
model_tier: default
group: start-plan
---

## Purpose

Research first, code second: check current official documentation for an unfamiliar library, API or pattern before the spec cites it; use it whenever the plan touches something the studio has not used before.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:technical-director | Owns the evidence standard: version-checked official documentation before implementation. |
| 2 | skill:spec-writer | Records the findings and the version checked in the spec. |

## Requires

The full Research system is Phase 8; until then this command is the manual research step — the version check and the citation are done by hand, and the note is what makes them reviewable.

## Inputs

- The library, API or pattern in question.
- Access to its current official documentation.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: research note written — what was checked, which version, what the spec may now cite.
```

## Done means

- [ ] Every claim cites the official documentation and the version checked.
- [ ] No API is cited from memory alone.
- [ ] Gaps the docs did not answer are listed, not guessed.
