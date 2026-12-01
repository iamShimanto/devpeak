<!--
When to use: for one LLM feature — copy it, write the prompt, the evals, and the guardrails before any code.
When not to use: for a feature that does not use a language model; a normal feature uses the spec template instead.
-->

# LLM feature spec — <name>

## Job

- What it does: <the job, in one sentence>
- For whom: <the user>
- Input: <shape>
- Output: <shape>

## Must never do

- <the list, written down and tested>

## Prompt

- Version: <version>
- Role, job, rules, examples, output shape: <the prompt, or its location>

## Eval set

- Cases: <count, and where the set lives>
- Pass bar: <the number that must pass>
- Must-never-fail cases: <the ones whose failure blocks the ship>

## Guardrails

- Input rules: <what the input may not contain>
- Output rules: <what the output may not do>
- Trip responses: <refusal / retry / human, per rule>

## Endpoint

- Contract: <request and response shapes>
- Timeout: <seconds>
- Retry rule: <one retry, never for a timeout>

## Model

- Model: <name, chosen by the model-compare skill>
- Fallback: <the chain, and the degraded answer>
