<!--
When to use: when two services depend on each other — write down what one promises the other, so a failure in one has a defined behaviour in the other.
When not to use: do not use it for a call inside one service; that boundary is the interface contract. This is strictly service-to-service.
-->

# Service contract — <Service A> ↔ <Service B>

<One or two sentences: what these two services do together, and which one calls which.>

## What <Service A> promises <Service B>

- <Promise 1 — e.g. responds within <N> ms at p95>
- <Promise 2 — e.g. never returns a partial result; a failure is a clear error>

## What <Service B> promises <Service A>

- <Promise 1 — e.g. retries at most <N> times, with backoff>
- <Promise 2 — e.g. sends no more than <N> requests per second>

## Timeouts and retries

- Timeout: <e.g. 5 seconds per call>
- Retries: <e.g. 2 retries, exponential backoff, only on <error types>>
- Never retried: <e.g. 4xx errors, validation failures>

## Failure behaviour

<What happens when the call fails: the caller degrades how, the user sees what, and what is logged or alerted.>

## Change rules

<How this contract changes: both owners agree, consumers get <notice period>, and the old behaviour is kept until <date or version>.>

## Owners

- <Service A> owner: <name>
- <Service B> owner: <name>
