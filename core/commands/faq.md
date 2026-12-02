---
name: faq
description: "Write the frequently-asked-questions page for a project: real questions, short answers, links to the detail; use it when the same question has been asked more than once."
cost: low
model_tier: fast
group: memory-docs
---

## Purpose

Write the frequently-asked-questions page for a project: real questions, short answers, links to the detail; use it when the same question has been asked more than once.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:technical-writer | Owns the answers: short, true, linked to the detail. |
| 2 | skill:support-docs | Writes the FAQ from the real questions users asked, ordered by frequency. |

## Inputs

- The questions, as users actually asked them.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: FAQ written — real questions, short answers, links to the detail.
```

## Done means

- [ ] Every question is one users actually asked.
- [ ] Answers are short and link to the detail.
- [ ] No answer contradicts the docs.
