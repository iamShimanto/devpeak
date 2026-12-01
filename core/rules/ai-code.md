# AI code

AI-generated code is code, and it is reviewed like any human code: same standards, same tests, same review. The author is the person who submits it, not the tool that drafted it.

## Reviewed like human code

- AI output is reviewed line by line before it merges, against the same rules as hand-written code: naming, module boundaries, tests, security, and readability.
- Why: AI writes code that looks confident and can be subtly wrong. A review that trusts the output because it looks polished is not a review.
- The person submitting AI-written code owns it. If it breaks, they fix it; they do not blame the tool.
- Why: responsibility has to land somewhere. If nobody owns the code, nobody fixes it when it fails.
- Never paste AI output in without reading it. If you cannot explain what a block does, do not submit it.

## Prompts, evals, and guardrails

- Features that call a language model have written prompts, a golden-run eval, and guardrails: what the model may and may not do, and what happens when its output is bad.
- Why: an LLM feature without a prompt on file cannot be debugged, and without an eval nobody knows when it gets worse.
- Model output shown to a user is validated before it is shown. Unchecked model text can contain invented facts, broken links, or unsafe instructions.

## User data

- No training on user data without consent. User content is never sent to a training pipeline, and never used to improve a model, unless the user clearly agreed.
- Why: a person's words and work are theirs. Using them to train a model without consent breaks trust that cannot be repaired with an apology.
- Send a model only the data it needs for the task, and no personal data unless the task requires it and the user agreed.
