---
name: research
description: "Research first, code second: check current official documentation for an unfamiliar library, API or pattern before the spec cites it; use it whenever the plan touches something the studio has not used before."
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
| 1 | agent:research-lead | Owns the evidence standard and the research-first gate: what counts as a citation, what is stale. |
| 2 | skill:research-first | Writes the research brief for the unfamiliar items: one question each, with a pass line. |
| 3 | skill:docs-check | Checks the current official docs: version and date recorded, claims with URLs, gaps listed. |
| 4 | skill:evidence-pack | Assembles the citation pack the spec cites: source URL, version, and date per claim. |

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
- [ ] The evidence pack carries source URL, version, and date for every claim.
- [ ] The research-lead signed the pack, or named what is missing before it can be signed.
