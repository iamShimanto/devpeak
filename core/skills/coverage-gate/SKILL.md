---
name: coverage-gate
description: Enforce numeric coverage thresholds in CI — lines, branches, and functions, per module and overall, with a red build below the bar; use it when coverage must be a rule the build enforces, not a number the team hopes for.
invoked-by: model
cost: low
---

## Purpose

Coverage without a gate is a dashboard nobody reads. The number drifts down a point a release, nobody notices, and by the time anyone looks the suite covers half the code it used to. A coverage gate turns the number into a rule: the build measures coverage on every change, compares it against thresholds written down in advance, and fails the build when the code falls below the bar. The gate is what makes coverage a commitment instead of a wish.

The thresholds are set per module and overall, and they are set before the code is written, not after it is measured. A new loans module might carry an 85% line bar and a 75% branch bar, while the overall project bar sits at 80% lines. The gate also watches the diff: a change that adds 200 untested lines must not pass on the strength of old covered code elsewhere. And the gate is honest about what it measures — it counts lines executed, nothing more.

The neighbours draw the boundary of this skill. mutation-test counts faults the suite caught; this skill counts lines the suite executed — a line run by a test that asserts nothing counts here and fails there, so a green gate is never claimed as proof the tests can fail. The test-standards rule in core/rules/test-standards.md sets the standards — what a good test looks like, which levels exist, how tests are named — while this skill enforces the numbers: the thresholds, the measurement, and the red build when the bar is missed.

## Inputs

- The coverage thresholds: lines, branches, and functions, per module and overall.
- The coverage tool and its config file, for example `vitest.config.ts` with `coverage.thresholds`.
- The CI job that runs the suite with coverage and fails below the bar.
- The coverage report from core/templates/coverage-report.md.
- The current baseline coverage, measured before the gate is tightened.

## Steps

1. Measure the current coverage first, per module and overall, and record it in the coverage report. A gate set without a baseline is a guess.
2. Write the thresholds down: overall lines, branches, and functions, plus a per-module bar for each module the gate covers. Set the bar at or just below the current baseline — the gate locks in what exists, then rises.
3. Configure the tool so the thresholds are enforced by the command, not by a human reading a report: `coverage: { thresholds: { lines: 80, branches: 75, functions: 80 } }` in the test config, with the runner exiting non-zero below the bar.
4. Add the gate to CI as a blocking step: the suite runs with coverage, the thresholds are checked, and a miss fails the build. The gate runs on every pull request, on the changed code and on the whole project.
5. Add a diff check: the lines added or changed in the pull request must themselves meet the line bar, so new untested code cannot hide behind old covered code.
6. When a build goes red on coverage, the fix is a test for the uncovered lines — or a deliberate, recorded exclusion for code that cannot be tested, such as a defensive branch that only a hardware failure reaches. An exclusion is named in the config with a reason; it is never a quiet lowering of the bar.
7. Raise the bar in small steps: when a module holds its bar for a month, raise it 5 points and record the new bar. A bar that never moves is a bar the team has stopped caring about.
8. Publish the report with every run: per-module lines, branches, and functions, the uncovered lines named by file and line number, and the gate verdict — pass or fail, with the numbers.

## Outputs

- The thresholds, written down per module and overall, with the baseline they were set from.
- The tool config enforcing the thresholds with a non-zero exit below the bar.
- A blocking CI step that fails the build on a miss.
- A coverage report per run: per-module numbers, uncovered lines, gate verdict.
- The exclusion list, each entry named with its reason.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The gate blocks a small fix, lower it just this once | Once the bar moves to fit the code, it moves every time — the gate becomes a report the team reads after the merge |
| Overall coverage is fine, the new code can be uncovered | Overall coverage hides new untested code behind old covered code; the diff check exists precisely for this |
| Coverage is a vanity metric, the tests matter more | The gate does not replace good tests, it guarantees the code is at least executed — without it, untested code ships silently |
| Excluding untestable code is cheating | A named exclusion with a reason is honest; a lowered bar, or untested code counted as covered, is the cheat |

## Red flags

- The thresholds live in a document, not in the tool config that enforces them.
- CI reports coverage but never fails on it.
- The bar was lowered to match a falling number instead of tests being added.
- New code merges uncovered while overall coverage still looks green.
- An exclusion has no reason, or covers a whole file instead of a branch.
- The report shows a number but never names the uncovered lines.

## Golden run

- **Input:** the loans module for borrower Amina Rahman (b-1042) — loan L-2041, BDT 250,000 at 12% over 12 months — currently at 78% lines, 70% branches, 82% functions; the agreed bars are 80% lines, 75% branches, 80% functions overall, with a diff bar of 80% lines on changed code.
- **Expected output:** a coverage report showing the module at 86% lines, 79% branches, 88% functions after 4 new tests, the CI gate green, and the diff check passing on the 120 lines changed.
- **Pass criteria:** the gate fails the build below any bar, the diff check catches uncovered new lines, and every exclusion is named with a reason — none was needed here.
- **Cost:** low — one module measured, thresholds in config, one CI step.
- **Context:** ~1694 tokens to load the full skill; ~55 tokens descriptions-first.

## Done means

- [ ] Current coverage was measured per module and overall before the gate was set.
- [ ] Thresholds are written down: lines, branches, functions, per module and overall.
- [ ] The tool config enforces the thresholds with a non-zero exit below the bar.
- [ ] CI fails the build on a miss, on every pull request.
- [ ] The diff check holds changed lines to the line bar.
- [ ] A red build was fixed with tests, or a named exclusion with a reason.
- [ ] The bar has a plan to rise 5 points after a month held.
- [ ] Each run publishes the report with uncovered lines named and the verdict stated.
