<!--
When to use: when one test flakes — record when it flakes, what is suspected, and whether it is fixed or quarantined.
When not to use: do not use it to excuse a genuinely broken test, and never quarantine a test without a date to revisit it.
-->

# Flaky test report: <Test name>

This report records one flaky test: when it flakes, what is suspected, and whether it was fixed or quarantined.

## The test

- Test: `<test name>` — file: `<path>`, line: `<n>`.
- What it tests: <the behaviour, in one sentence>.
- Suite: <e.g. unit / integration / end-to-end> — runs: <e.g. on every PR>.

## When it flakes

| Date | Run | Failure |
| ---- | --- | ------- |
| <date> | <CI run link> | <the error, e.g. timeout waiting for `<selector>`> |
| <date> | <CI run link> | <the error> |

- Flake rate: <e.g. 3 failures in the last 50 runs — about 6%>.
- Pattern: <e.g. only on CI, never locally / only when the suite runs in parallel / only on the first run of the day>.
- Never flakes when: <e.g. run alone — which points at shared state>.

## Suspected cause

- <Hypothesis 1: e.g. the test waits for a fixed time instead of a state — evidence: <the log line>>.
- <Hypothesis 2: e.g. two tests share the same seeded record — evidence: <the failure only appears in parallel runs>>.
- <Hypothesis 3: e.g. the test depends on the clock or a random value — evidence: <the failing values>>.
- Ruled out: <e.g. the code under test — it passes when the test is run alone 20 times>.

## Fix

- Fix applied: <what changed, and the commit or PR>.
- The fix was: <e.g. wait for the state, isolate the data, freeze the clock>.
- Verified by: <e.g. 20 consecutive green runs on CI, including parallel runs>.
- If the fix is not yet known, the test is quarantined — see below.

## Quarantine

- Quarantined: <yes / no> — date: <date>.
- Quarantine means: <the test still runs, but its failure does not block the merge; failures are still recorded>.
- Quarantine review date: <date — no more than 2 weeks out>.
- A quarantined test is never left quarantined: <it is fixed, or deleted with a reason recorded here>.
- Owner: <name>.
