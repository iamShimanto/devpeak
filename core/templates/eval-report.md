<!--
When to use: after one eval run — report the set, the pass bar, the failures, and what changed because of them.
When not to use: do not use it to report a run that never happened, and never hide a failure by moving the pass bar.
-->

# Eval report: <Eval name>

This report records one eval run of <eval, e.g. the `<feature>` eval set>: the set, the pass bar, the failures, and what changed.

## Run

- Run date: <date> — run by: <name or the CI job>.
- Eval set: <name> — version: <the set's version or commit>.
- Target: <what was evaluated — the skill, prompt, or model, with its version>.
- Command: `<the exact command that ran it>`.

## The set

- Cases: <n> total — <n> <category, e.g. happy path>, <n> <category, e.g. edge cases>, <n> <category, e.g. refusal cases>.
- Source: <where the cases come from — written by <who>, or drawn from <real usage, anonymised>>.
- The set was frozen before the run: <yes — no case was added or edited after seeing results>.

## Pass bar

- Pass bar: <e.g. 90% of cases pass, and 100% of the refusal cases pass>.
- The bar was set: <before the run, by <who>> — moving it after the run needs a reason written here.
- Previous run: <date> — score: <n>% — trend: <up / down / flat>.

## Results

| Metric | Value |
| ------ | ----- |
| Cases run | <n> |
| Passed | <n> |
| Failed | <n> |
| Pass rate | <n>% |
| Cost | <tokens / money, if an LLM ran> |
| Duration | <e.g. <n> minutes> |

- Verdict: <PASS / FAIL> against the bar.

## Failures

| Case | Expected | Got | Cause |
| ---- | -------- | --- | ----- |
| <case id> | <the expected answer or behaviour> | <what actually happened> | <the suspected cause> |
| <case id> | <expected> | <got> | <cause> |

- Failures that are set bugs, not target bugs: <list them — and the set fix that follows>.

## What changed

- <Change 1: e.g. the prompt was rewritten to <what changed> — because of case `<id>`.>
- <Change 2: e.g. the eval set gained <n> cases for <the gap the failures exposed>.>
- <Change 3: e.g. nothing — the failures were in the target, not the set, and the fix is tracked in <issue>>.
- Re-run: <date or trigger — the fix is proven by a new eval run, not by re-reading this report>.
