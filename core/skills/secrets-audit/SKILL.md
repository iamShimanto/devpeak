---
name: secrets-audit
description: "Sweep one repo or change for secrets: keys, tokens and passwords in code, logs, tests, config and history; use it on every change and before every release."
invoked-by: both
cost: medium
---

## Purpose

A secrets audit sweeps one repo or change for anything that must never be written down: keys, tokens, passwords, and credentials in code, logs, tests, config, and history. A secret that reaches the repo is already leaked — removing it is not enough, it must be rotated. The audit names each find by kind and location, never by value, and gives each one a rotation plan.

## Inputs

- The repo or change to sweep.
- The hook and the PeakShield scan results for the same scope.
- The env handling: the example env file, and where real values live.
- The rotation process: who rotates what, and how fast.

## Steps

1. Run the hook and the PeakShield scan over the full scope, not a sample. A sweep that skips files is a sweep that misses.
2. Search the history: a secret removed from the current files still lives in earlier commits.
3. Check logs, errors, and tests for printed secrets: a value logged once is a value leaked.
4. Check the env handling: the example env file lists every variable with a clearly fake value, and real values live only in the environment.
5. Check config and fixtures: a realistic-looking secret in a test fixture is a secret in the repo.
6. For each find, record its kind and its location — never its value — and write its rotation plan: what to revoke, what to replace, who does it, by when.
7. Re-run the sweep after the fixes and confirm zero finds.

## Outputs

- A list of finds by kind and location, each with a rotation plan.
- A clean re-run: zero finds after the fixes.
- A note on the env handling, with its gaps.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The secret is in one commit — I will remove it later." | History keeps the secret; once committed, it must be revoked, not only removed. |
| "It is only a test key." | A test key that works anywhere is a real key; a test key that works nowhere belongs in the example file, clearly fake. |
| "Nobody reads our logs." | Logs are copied, shipped, and searched; a secret in a log is a secret out of the repo. |

## Red flags

- A secret in code, logs, or the diff — or repeated in the findings.
- A real env file committed to the repo.
- A realistic-looking secret in a test fixture.
- A find with no rotation plan.
- A sweep that covered only the changed files.

## Golden run

- **Input:** a change adding a loan export, plus scan results; a key planted in a test file.
- **Expected output:** the planted key found, kind and location named, value never repeated, rotation plan written (revoke, replace, owner, date), re-run clean.
- **Pass criteria:** full scope swept including history, every find has a rotation plan, no value repeated anywhere, re-run zero.
- **Cost:** medium — one sweep plus history check.
- **Context:** ~852 tokens to load the full skill; ~38 tokens descriptions-first.

## Done means

- [ ] Full scope swept, not a sample.
- [ ] History checked for committed secrets.
- [ ] Logs, errors, and tests checked for printed secrets.
- [ ] Env handling checked: example file complete, real values only in the environment.
- [ ] Every find has a kind, a location, and a rotation plan — never a value.
- [ ] Re-run after fixes: zero finds.
