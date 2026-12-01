---
name: code-review
description: Review a change before merge — scope, correctness, security basics, readability, and test coverage, with findings by severity and an APPROVED / NEEDS CHANGES verdict; use it on every change before it merges.
invoked-by: both
cost: medium
---

## Purpose

A review is the last cheap chance to catch a mistake. Once a change is merged, every fix costs more — a bug in production, a secret in history, a broken contract someone else already built on. This skill reviews one change at a time, in order of what matters most: does it do what the spec asked, does it do it correctly, is it safe, can the next person read it, and is it tested. The reviewer never reviews their own work, and the verdict is a clear yes or no, not a vague "looks good, mostly".

A review is not a hunt for style preferences. The question is always whether the change is correct, safe, and understandable — not whether the reviewer would have written it differently. Findings that are really taste should be said as suggestions, clearly separated from findings that block a merge, or the author learns to ignore the review entirely.

The reviewer reads the code as written, not as described. Summaries lie by omission; the diff is the change. If the diff is too large to review properly, that is itself a finding: the change should have been split before it arrived.

Review in severity order, and say the blocking findings first. An author who reads three minor naming notes before learning the change is wrong will fix the names and miss the bug. The verdict belongs at the top of the findings, not buried at the bottom — the author should know in the first minute whether this merges or not.

## Inputs

- The change under review: the full diff, not a summary of it.
- The spec section the change implements, so scope can be checked against intent.
- The test results for the change: what ran, what passed, what was skipped.
- The code-reviewer agent, which performs the review; this skill is the workflow it follows.

## Steps

1. Check scope first. Does the change do what the spec asked — no more, no less? Unrelated clean-ups, drive-by refactors, and extra features are findings, not bonuses: they make the change harder to review and harder to revert.
2. Check correctness. Walk the main path and the error paths. Does each operation do what its name promises? Are edge cases — missing records, empty lists, invalid input — handled, not ignored?
   Pay attention to the boundaries between layers: validation in the schema, rules in the service, data in the repository, HTTP in the route. A layer doing another layer's job is a correctness risk even when it works today.
3. Check security basics. No secrets, tokens, or passwords in the change. No user input reaching a query, a shell, or a rendered page without validation or escaping. Auth checks on every route that needs them, not just the obvious ones.
   If a secret is found, say so without repeating the secret itself, and treat it as blocking.
4. Check readability. Can a developer who has never seen this code understand it in one read? Names say what things are, functions do one thing, and anything surprising has a short comment explaining why — not what.
5. Check test coverage. Every new behaviour has a test, and the tests cover the error cases, not only the happy path. Run the tests yourself; do not take the author's word that they pass.
   A test that cannot fail is not a test. If a test passes with the implementation deleted, it proves nothing — flag it.
6. Sort every finding by severity: blocking (must fix before merge — wrong behaviour, security issue, missing test for new behaviour), major (should fix — likely bug, unclear code that will cause a bug), minor (nice to fix — naming, formatting, small simplifications).
7. Write the required fixes as concrete actions, each tied to a file and a line where possible. "Improve validation" is not a fix; "reject an empty title in the schema, with a test for it" is.
8. Give the verdict: APPROVED when there are no blocking findings, NEEDS CHANGES when there is at least one. A review with blocking findings and an APPROVED verdict is a broken review — say so and fix the verdict.
9. Send blocking findings to the owning lead, not just back to the author, so a pattern of the same mistake gets fixed at the source rather than one file at a time.
10. Record the review: what was reviewed, the verdict, and the blocking findings. The record is what lets the next reviewer see whether the same mistake keeps coming back.

## Outputs

- Findings grouped by severity: blocking, major, minor.
- Required fixes, each concrete enough to act on without asking what it means.
- A verdict: APPROVED or NEEDS CHANGES, with the reason in one sentence.
- A short review record: what was reviewed, the verdict, and any pattern worth raising with the owning lead.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The author's summary is enough — I don't need the full diff." | Summaries lie by omission; the diff is the change, and the bug is in the part the summary skipped. |
| "I'll mark the blocking issues as minor so the change can land." | A review that approves past blocking findings is broken; the verdict must follow the findings, not the schedule. |
| "I'll take the author's word that the tests pass." | Tests the reviewer never ran are tests that may never have run; run them. |
| "Taste findings are basically blocking too." | Taste marked as blocking teaches authors to ignore reviews entirely; keep suggestions separate. |

## Red flags

- The verdict is APPROVED with blocking findings still open.
- Findings have no severity, or blocking findings have no concrete fix.
- The reviewer reviewed their own work.
- A secret found in the change is repeated back in the findings.
- Minor notes appear before blocking findings, or the verdict is buried at the bottom.

## Golden run

- **Input:** a crud-module diff for the Loan module, plus its spec section and test results.
- **Expected output:** findings grouped blocking/major/minor, each blocking finding with a concrete file-and-line fix, verdict NEEDS CHANGES (one blocking finding: no 404 test for updating a non-existent loan) — or APPROVED if clean — verdict stated up front, and a review record saved.
- **Pass criteria:** the full diff was read, the tests were run by the reviewer, and the verdict matches the findings.
- **Cost:** medium — one full read of the diff plus a test run.
- **Context:** ~1866 tokens to load the full skill; ~51 tokens descriptions-first.

## Done means

- [ ] The full diff was read, not a summary; scope was checked against the spec.
- [ ] Correctness, security basics, readability, and test coverage were each checked explicitly.
- [ ] Every finding has a severity, and every blocking finding has a concrete required fix.
- [ ] Taste and preference are marked as suggestions, never as blocking findings.
- [ ] The tests were run by the reviewer, not taken on trust.
- [ ] The verdict is APPROVED only with zero blocking findings, and NEEDS CHANGES otherwise.
- [ ] No secret found in the review was repeated back in the findings.
- [ ] The reviewer did not review their own work, and blocking findings went to the owning lead.
- [ ] Blocking findings were stated before minor ones, with the verdict up front.
- [ ] The change was judged on correctness and safety, not on whether the reviewer would have written it the same way.
