---
name: team-ai
description: "Run the AI crew for one AI-powered feature: the technical director owns the prompt, evals and guardrails, the developers build the endpoint; use it when a feature uses a language model."
cost: medium
model_tier: strong
group: team
---

## Purpose

Run the AI crew for one AI-powered feature: the technical director owns the prompt, evals and guardrails, the developers build the endpoint; use it when a feature uses a language model.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:technical-director | Owns the design: prompt, evals, guardrails, and what the feature must never do. |
| 2 | agent:llm-engineer | Owns the LLM feature end to end: prompt, evals, guardrails, endpoint, and the model choice. |
| 3 | skill:prompt-design | Writes the prompt: instructions, examples, and the output shape. |
| 4 | skill:eval-set | Writes the eval set the feature is judged against. |
| 5 | skill:guardrails | Designs the runtime guardrails and their trip responses. |
| 6 | agent:backend-developer | Builds the endpoint behind the feature. |
| 7 | skill:llm-endpoint | Runs the endpoint flow: contract, validation, timeout, telemetry. |

## Inputs

- The spec section for the feature, with its prompt and guardrails.
- The ai-code rule, which is always on for this work.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: AI crew finished — prompt and guardrails in the spec, evals recorded, endpoint tested.
```

## Done means

- [ ] The prompt, evals and guardrails are written before code.
- [ ] The feature never acts outside its guardrails.
- [ ] Tests cover the endpoint and the guardrail cases.
