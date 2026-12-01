<!--
When to use: for the endpoint behind an LLM feature — copy it, write the request and response shapes, and the errors it can return.
When not to use: for a client that calls the model directly; the endpoint is the wall, and the wall is the point.
-->

# LLM endpoint contract — <feature>

## Request

- Shape: <fields>
- Limits: <length, and what the input may not contain>

## Response

- Shape: <fields>
- Streaming: <yes / no, and the partial states>

## Errors

| Error | When | What the user sees |
| --- | --- | --- |
| <bad input> | <the input fails validation> | <plain message> |
| <timeout> | <the call runs past the timeout> | <plain message, no duplicate> |
| <guardrail trip> | <a rule trips> | <plain message> |
| <unavailable> | <every model in the chain failed> | <the degraded answer, labelled> |

## Rules

- Timeout: <seconds>
- Retry: <one retry, only for a failure that proves nothing happened — never for a timeout>
- Telemetry: <latency / tokens / cost / model / outcome per call>
