---
name: ai-feature
description: Build one AI-powered feature the standard way: prompt, evals and guardrails first, then the endpoint; use it when the spec calls for a feature that uses a language model.
cost: medium
model_tier: strong
group: build
---

## Purpose

Build one AI-powered feature the standard way: prompt, evals and guardrails first, then the endpoint; use it when the spec calls for a feature that uses a language model.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:technical-director | Owns the design: prompt, evals, guardrails, and what the feature must never do. |
| 2 | skill:spec-writer | Records the prompt, evals and guardrails in the spec. |
| 3 | agent:backend-developer | Builds the endpoint behind the feature. |
| 4 | skill:build-api | Runs the endpoint flow for the feature. |

## Inputs

- The spec section for the feature, with its prompt and guardrails.
- The ai-code rule, which is always on for this work.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: AI feature built — prompt and guardrails in the spec, evals recorded, endpoint tested.
```

## Done means

- [ ] The prompt, evals and guardrails are written in the spec before code.
- [ ] The feature never acts outside its guardrails.
- [ ] Tests cover the endpoint and the guardrail cases, and they pass.
