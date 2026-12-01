---
name: llm-feature
description: Design one LLM-powered feature the right way — prompt, evals, and guardrails written before any code; use it when the spec calls for a feature that uses a language model.
invoked-by: both
cost: high
---

## Purpose

An LLM feature is not a normal feature with a model bolted on: its output is never the same twice, it can be wrong in ways code never is, and it can be talked into doing what it must never do. Llm-feature designs the feature before any code — the prompt, the eval set that proves it, and the guardrails that bound it — so the feature is judged by evidence, not by one good demo.

The order is the discipline: prompt, evals, guardrails first, then the endpoint. A feature built endpoint-first is a feature whose prompt was never tested and whose failures were never named.

## Inputs

- The spec section for the feature: what it does, and what it must never do.
- The model and its limits: what it is good at, and what it invents.
- The eval set: the cases that prove the feature, written by the eval-set skill.
- The guardrails: the runtime bounds from the guardrails skill.

## Steps

1. Write the feature spec from the llm-feature-spec template: the job, the input, the output shape, and the list of things it must never do.
2. Design the prompt with the prompt-design skill: instructions, examples, and the output shape — and the version it starts at.
3. Write the eval set with the eval-set skill before any code: the cases, the expected answers, and the pass bar.
4. Design the guardrails with the guardrails skill: what the input may not contain, what the output may not do, and what happens when a guardrail trips.
5. Build the endpoint with the llm-endpoint skill, behind the guardrails — the model is never called without them.
6. Run the eval set, record the result with the golden command, and ship only when the evals are green.

## Outputs

- A feature spec with the prompt, the eval set, and the guardrails named.
- An endpoint behind the guardrails, proven by the eval set.
- An eval result recorded: pass or fail, with the failing cases named.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The demo looked good, that is enough." | One good demo is one input; the eval set is the feature's proof, and a feature without it is a guess that happened to work once. |
| "Guardrails can be added after launch." | Guardrails added after launch are a feature that was unguarded in front of users; the guardrails are designed before the endpoint, not after the incident. |
| "The model is smart, it does not need a strict prompt." | A smart model with a loose prompt is a smart model that invents freely; the prompt is the contract, and the contract is written down. |

## Red flags

- No eval set, or an eval set written after the code.
- No guardrails, or guardrails that only exist in a comment.
- The model called directly, with no endpoint in front of it.
- A feature shipped on the strength of one demo.
- A 'must never do' list that was never written down.

## Golden run

- **Input:** A loan-summary feature: given a loan file, write a three-line summary a customer can read, and never invent a number.
- **Expected output:** A spec with the prompt, an eval set of ten cases, and guardrails that refuse invented numbers; the endpoint behind the guardrails; the evals green.
- **Pass criteria:** All ten eval cases pass, the guardrail cases refuse correctly, and the result is recorded.
- **Cost:** high — spec, prompt, eval set, guardrails, endpoint, and the eval run.
- **Context:** ~1011 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] The prompt, the eval set, and the guardrails were written before the code.
- [ ] The eval set has a pass bar, and the evals are green.
- [ ] The endpoint sits behind the guardrails; the model is never called without them.
- [ ] The 'must never do' list is written down and tested.
- [ ] The result is recorded with the golden command.
- [ ] The spec came from the llm-feature-spec template.
