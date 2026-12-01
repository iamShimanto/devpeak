<!--
When to use: every time the performance-review skill measures a change — copy this report and fill it in with real numbers.
When not to use: for a change that touches no page, API, query, or render path (say so in one line instead).
-->

# Performance report: <change>

## Budget

| Surface | Budget | Measured | Result |
| --- | --- | --- | --- |
| Page: <page> | <e.g. load under 2s on a mid-range phone> | <measured value> | pass / fail |
| API: <endpoint> | <e.g. p95 under 200ms> | <measured value> | pass / fail |
| Query: <query> | <e.g. under 50ms, indexed> | <measured value> | pass / fail |

- A budget that is not written down is not a budget: fill in the budget column before measuring, never after.
- How it was measured: <tool or command, and the conditions — device, network, data size>.

## Findings

- Slowest part: <where the time actually goes, from profiling — not a guess>.
- Cause: <the query, the render, the payload, or the dependency that costs the time>.

## Fixes

- Fix: <the concrete change, with the expected effect on the measured number>.
- Re-measured: <new value, or "not yet re-measured">.

## Verdict

- Within budget: yes / no.
- Blocking: <a change that breaks the budget is a blocking finding — name it, or write "none">.
