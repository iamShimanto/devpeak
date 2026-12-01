<!--
When to use: when one golden run needs recording — the input, the expected output, the actual output, the cost, and the verdict.
When not to use: do not use it for a run nobody will re-run, and never record a golden run whose expected output was written after seeing the actual one.
-->

# Golden run record: <Skill or feature name>

This record captures one golden run of <skill or feature>: the input, the expected output, the actual output, the cost, and the verdict.

## Run

- Run date: <date> — run by: <name or the CI job>.
- Skill / feature: <name> — version / commit: <the exact version under test>.
- Command: `<the exact command that ran it>`.
- Environment: <e.g. model tier `<strong / default / fast>`, harness `<name>`, or "local script">.

## Input

```text
-- TODO: paste the exact input, or the path to the input file.
<input>
```

- Input source: <e.g. the eval set `<name>`, case `<n>`>.
- The input was fixed before the run: <yes — it was not edited after seeing the output>.

## Expected output

```text
-- TODO: paste the expected output, written before the run.
<expected output>
```

- Expected by: <who wrote it, and when — the expectation predates the run>.

## Actual output

```text
-- TODO: paste the actual output, unedited.
<actual output>
```

## Comparison

- Match: <exact / acceptable difference / mismatch>.
- Differences: <list each one, and whether it matters — e.g. wording differs but the facts and the files are the same>.
- Files created or changed: <list them — a golden run that should write files must be checked against the file list too>.

## Cost

- Tokens: <input <n> / output <n> / total <n>> — or "not applicable" for a non-LLM run.
- Time: <e.g. <n> seconds wall-clock>.
- Money: <e.g. $0.00X at the current price — or "not applicable">.
- Cost budget for this run: <e.g. under <n> tokens> — verdict: <within / over>.

## Verdict

- Verdict: <PASS / FAIL>.
- If FAIL: <what changed next — the skill was rewritten, or the expectation was wrong and why>.
- Rule: a skill that fails two golden runs in a row is rewritten or deleted — this run is number <1 / 2> against that rule.
