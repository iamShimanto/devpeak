---
name: prompt-design
description: Write a prompt that does the job every time — instructions, examples, and the output shape, with the failure cases tested; use it when an LLM feature needs its prompt.
invoked-by: both
cost: medium
---

## Purpose

A prompt is a contract written in plain words, and a loose contract is a model that invents. Prompt-design writes the prompt as a specification: what the model must do, what it must never do, examples of the right answer, and the exact shape of the output — then tests it against the cases where it fails, not only the cases where it works.

The examples are the prompt. A model shown three good summaries writes a fourth good summary; a model told 'write a good summary' writes whatever good means to it that day.

## Inputs

- The job: what the prompt must produce, and for whom.
- The output shape: the fields, the format, and the length.
- The failure cases: what the prompt must never produce.
- The eval set the prompt will be judged against.

## Steps

1. Write the prompt from the prompt-template template: the role, the job, the rules, and the output shape — in that order, and in plain words.
2. Add examples: two or three input-and-output pairs that show the right answer, including one that is close to the edge of what is allowed.
3. Name what the prompt must never do, in the prompt itself — a rule the prompt does not state is a rule the model does not know.
4. Test the prompt against the eval set, and read the failures: each failure is a sentence the prompt is missing, and the fix is a sentence, not a hope.
5. Check the length: a prompt that grows with every fix is a prompt that needs a shorter rule, not a longer one.
6. Record the prompt's version with the prompt-versioning skill, so the next change can be compared with this one.

## Outputs

- A prompt with role, job, rules, examples, and the output shape.
- An eval run showing what the prompt passes and what it fails.
- A versioned prompt, recorded for the next change.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The prompt is fine, the model is smart." | A smart model with a loose prompt invents; the prompt is the contract, and the contract is tested. |
| "Examples are extra work, the instructions say it all." | Instructions say what to do; examples show what good looks like, and the model copies what it is shown. |
| "A failing eval is the model's fault." | A failing eval is a sentence the prompt is missing; the fix is written into the prompt, and the eval is run again. |

## Red flags

- A prompt with no examples.
- A 'must never do' list that lives in a chat instead of the prompt.
- An eval failure fixed by hoping instead of by a sentence in the prompt.
- A prompt that grows longer with every fix.
- A prompt with no version, so no change can be compared.

## Golden run

- **Input:** A loan-summary prompt: three lines, no invented numbers, and an eval set of ten cases including two edge cases.
- **Expected output:** A prompt with role, job, rules, two examples, and the output shape; the evals green, with the two edge cases passing.
- **Pass criteria:** All ten eval cases pass, and the versioned prompt is recorded.
- **Cost:** medium — prompt, examples, eval run, and versioning.
- **Context:** ~930 tokens to load the full skill; ~41 tokens descriptions-first.

## Done means

- [ ] The prompt names the role, the job, the rules, and the output shape.
- [ ] Two or more examples show the right answer.
- [ ] What the prompt must never do is stated in the prompt.
- [ ] The eval set ran, and every failure was fixed with a sentence in the prompt.
- [ ] The prompt is versioned and recorded.
- [ ] The prompt came from the prompt-template template.
