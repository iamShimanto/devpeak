<!--
When to use: when one module's coverage needs reporting — what is covered, what is not, and why the gaps are acceptable.
When not to use: do not use it to chase a number for its own sake, and never treat 100% coverage as proof the module is correct.
-->

# Coverage report: <Module name>

This report covers the test coverage of `<module>`: what is covered, what is not, and why the gaps are acceptable.

## Module

- Module: `<path>` — <one line on what it does>.
- Measured: <date> — tool: <e.g. the coverage tool for the stack> — command: `<command>`.
- Coverage is measured on: <the unit tests for this module, plus <any other suite that touches it>>.

## Numbers

| Metric | Value | Target |
| ------ | ----- | ------ |
| Lines | <n>% | <e.g. 90%> |
| Branches | <n>% | <e.g. 85%> |
| Functions | <n>% | <e.g. 90%> |
| Statements | <n>% | <e.g. 90%> |

- Trend: <e.g. up from <n>% last month, after <the change that added tests>>.

## What is covered

- <Behaviour: e.g. all validation paths, all happy paths, the error cases named in the unit test plan.>
- <Edge: e.g. the boundary values and the empty-input cases.>

## What is not covered

| Gap | Location | Why it is acceptable |
| --- | -------- | -------------------- |
| <e.g. the fallback branch> | `<file>:<line>` | <e.g. it only runs when the provider is down — covered by the integration test instead> |
| <e.g. the debug log> | `<file>:<line>` | <e.g. logging, no behaviour to prove> |
| <e.g. the defensive throw> | `<file>:<line>` | <e.g. unreachable by construction — the caller guarantees the input> |

- A gap is acceptable only with a reason written here; an empty reason is not an acceptance.
- Gaps that are NOT acceptable: <e.g. any uncovered branch in the money calculation — those block the merge>.

## Uncovered code that should be tested

- <Location + what it does> — owner: <name>, due: <date>.
- <Location + what it does> — owner: <name>, due: <date>.

## Verdict

- Verdict: <pass / needs work> — <one sentence: the coverage proves the behaviours in the test plan, and the gaps are named and owned>.
- Next review: <date, or the trigger — e.g. the next change to this module>.
