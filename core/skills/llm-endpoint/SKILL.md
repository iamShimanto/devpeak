---
name: llm-endpoint
description: Build the HTTP endpoint behind an LLM feature — validation, timeouts, retries that never duplicate, and a response the UI can trust; use it when an LLM feature needs its server side.
invoked-by: both
cost: medium
---

## Purpose

The endpoint is the wall between the user and the model: it validates the input, enforces the limits, calls the model once, and returns an output the UI can render without guessing. Llm-endpoint builds that wall — so the model is never exposed to the internet, the input is never trusted, and a slow model never hangs the user.

The timeout is the part people skip, and it is the part users meet most. A model call with no timeout is a request that hangs until the user gives up, and a retry of that request is a second call that may or may not be the same as the first.

## Inputs

- The feature spec: the prompt, the input shape, and the output shape.
- The model, and the timeout the project accepts.
- The guardrails the endpoint must enforce before and after the call.
- The telemetry: what is logged for every call.

## Steps

1. Write the endpoint contract from the llm-endpoint-contract template: the request shape, the response shape, and the errors it can return.
2. Validate the input before the model sees it: the shape, the length, and the guardrails on what the input may contain.
3. Call the model with a timeout and a retry rule: one retry, only for a failure that proves nothing happened — never for a timeout, because a timed-out call may still have run.
4. Validate the output before the UI sees it: the shape, the guardrails on what it may contain, and the refusal path when it fails.
5. Log the call with the ai-telemetry skill: latency, tokens, cost, and the outcome — never the user's data in full.
6. Test the endpoint: a good call, a bad input, a timeout, and a guardrail trip, each with its error.

## Outputs

- An endpoint with a contract, validation on both sides, and a timeout.
- A retry rule that never duplicates a call.
- Telemetry for every call, and tests covering the failures.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The client can call the model directly, it is simpler." | A client that calls the model directly holds the key, the prompt, and the bill; the endpoint is the wall, and the wall is the point. |
| "A timeout can wait, the model is usually fast." | Usually fast is not always fast; a call with no timeout hangs the user, and the hang is the bug. |
| "Retrying a timeout is fine, it probably did not run." | Probably did not run is not did not run; a timed-out call may have run, and the retry may be the second charge for the same work. |

## Red flags

- The model called from the client, with the key in the app.
- No timeout on the model call.
- A timeout retried as if nothing happened.
- An output handed to the UI without validation.
- A call with no telemetry — nobody knows what it cost.

## Golden run

- **Input:** A loan-summary endpoint: a loan file in, a three-line summary out, a 30-second timeout, and guardrails on the output.
- **Expected output:** An endpoint with a contract, input and output validation, a timeout, a retry rule that never duplicates, and telemetry for every call.
- **Pass criteria:** The good call works, the bad input is refused, the timeout fails cleanly without a duplicate, and the guardrail trip returns its named error.
- **Cost:** medium — contract, validation, timeout, retry rule, telemetry, and tests.
- **Context:** ~1017 tokens to load the full skill; ~45 tokens descriptions-first.

## Done means

- [ ] The endpoint has a contract, and the contract is the only shape it accepts or returns.
- [ ] The input is validated before the model sees it.
- [ ] The call has a timeout, and a timeout is never retried blindly.
- [ ] The output is validated before the UI sees it.
- [ ] Every call is logged with latency, tokens, and cost.
- [ ] Tests cover the good call, the bad input, the timeout, and the guardrail trip.
- [ ] The contract came from the llm-endpoint-contract template.
