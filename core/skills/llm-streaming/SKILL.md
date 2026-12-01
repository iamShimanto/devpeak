---
name: llm-streaming
description: Stream a model's tokens to the UI as they arrive — partial rendering, a stop that works, and a final answer that is still validated; use it when the user must see the answer forming, not wait for it.
invoked-by: both
cost: medium
---

## Purpose

A model that takes ten seconds to answer feels broken if the screen is blank for ten seconds. Llm-streaming shows the answer forming — token by token, with a stop button that actually stops — so the user sees progress and can leave early.

The streamed answer is still an answer, and it is still validated. A partial render that shows an unvalidated token is a screen that can show the model inventing in real time; the final answer is validated whole, and the stream is only the display of it.

## Inputs

- The endpoint the stream runs through, and the model behind it.
- The partial render: what the UI shows while the tokens arrive.
- The stop rule: what happens when the user stops, and what is kept.
- The validation the final answer must pass.

## Steps

1. Wire the stream through the llm-endpoint skill: the same contract, the same validation, the same timeout — streaming changes the transport, not the rules.
2. Render the tokens as they arrive, with a visible state that says the answer is still forming — never a finished-looking answer that is still changing.
3. Make the stop button work: it cancels the call, keeps what arrived, and marks the answer as stopped, not complete.
4. Handle the broken stream: a connection that drops mid-answer keeps what arrived and offers a retry, instead of clearing the screen.
5. Validate the final answer whole, exactly as the non-streaming endpoint does, before it is marked complete.
6. Test it: a full stream, a stopped stream, and a dropped stream, each with the state the UI must show.

## Outputs

- A stream that renders tokens as they arrive, with a working stop.
- A final answer validated whole before it is marked complete.
- A dropped stream that keeps what arrived and offers a retry.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Streaming is just the same call with a different flag." | The transport is the same; the UI states are new — forming, stopped, dropped — and each one needs a design, or the user sees a lie. |
| "The stop button can just hide the screen." | Hiding the screen does not stop the call, and the call keeps billing; stop cancels, and the answer is marked stopped. |
| "Validation can run per token, that is faster." | Validation per token is validation of half a sentence; the final answer is validated whole, and the stream is only the display. |

## Red flags

- A stream with no visible 'still forming' state.
- A stop button that hides the screen without cancelling the call.
- A dropped stream that clears what arrived.
- A final answer marked complete without validation.
- A stream that bypasses the endpoint's contract or guardrails.

## Golden run

- **Input:** A loan-summary feature streamed to the UI: tokens arriving over ten seconds, a stop button, and a connection that can drop.
- **Expected output:** Tokens rendering as they arrive, a stop that cancels and marks the answer stopped, a dropped stream that keeps its text and offers a retry, and a validated final answer.
- **Pass criteria:** The full stream completes and validates, the stop cancels the call, and the dropped stream keeps what arrived.
- **Cost:** medium — stream wiring, partial render, stop, drop handling, and tests.
- **Context:** ~1000 tokens to load the full skill; ~49 tokens descriptions-first.

## Done means

- [ ] The stream runs through the endpoint's contract and guardrails.
- [ ] The UI shows the answer forming, never as finished while it changes.
- [ ] Stop cancels the call and marks the answer stopped.
- [ ] A dropped stream keeps what arrived and offers a retry.
- [ ] The final answer is validated whole before it is marked complete.
- [ ] Tests cover a full, a stopped, and a dropped stream, and they pass.
