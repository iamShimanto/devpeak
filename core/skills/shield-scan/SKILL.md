---
name: shield-scan
description: Run PeakShield over the studio or a user project, triage every finding, and drive each to a fix or a written exception; use it before every release and whenever a change touches trust.
invoked-by: both
cost: medium
---

## Purpose

Shield-scan is the workflow around PeakShield: run the scanner, read every finding, and drive each one to a fix or a written exception. The scanner finds; the skill decides. A finding closed without a fix or an exception is a finding buried — and a buried finding is the one that ships. The run ends with a verdict the release gate can trust.

## Inputs

- The scope: the studio repo, a change, or a user project path.
- The scanner in scripts/peak_shield.py and its fixture suite.
- The PeakShield policy: which findings block, who grants exceptions.
- The security-director, who owns the verdict.

## Steps

1. Run the scanner over the full scope: `python3 scripts/peak_shield.py`, or with `--project <path>` for a user project. Never a sample.
2. Read every finding with its file, line, and reason. A finding without a location is not a finding — re-run until each one names where it is.
3. Sort BLOCK first. A BLOCK finding stops the release until it is fixed or excepted.
4. Fix what can be fixed. For what cannot, write the exception: what, why, for how long, who approved it — in writing, with an expiry.
5. Re-run the scanner after the fixes and confirm the result: zero BLOCK, or BLOCK only where a live exception covers it.
6. Run the fixture suite (`--test-fixtures`) to prove the scanner itself still catches what it must.
7. Hand the verdict to the security-director: PASS, or BLOCKED with the findings.

## Outputs

- A scan result: file, line, and reason per finding.
- A fix per fixable finding; a written, dated, owned exception per the rest.
- A verdict: PASS or BLOCKED, with the evidence.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The finding is in a test fixture, so it does not count." | Fixtures are excluded from the repo scan by design; a finding in real code is never a fixture. |
| "The exception can wait until after the release." | An exception written after the release is an exception granted by the release, not by a human. |
| "The scan is too noisy to read fully." | Noise is a finding about the scanner — tune the check, do not skip the reading. |

## Red flags

- A finding closed without a fix or a written exception.
- An exception with no owner or no expiry.
- A scan run on a sample, not the full scope.
- A secret value repeated in a triage note.
- A fixture suite that no longer catches its planted holes.

## Golden run

- **Input:** a temp project with three planted holes of different classes, plus the scanner and its fixtures.
- **Expected output:** all three flagged with file, line, and reason; each fixed; re-scan clean; fixture suite all passing; verdict PASS.
- **Pass criteria:** full scope scanned, every finding fixed or excepted in writing, re-scan clean, fixtures all passing.
- **Cost:** medium — one scan plus triage.
- **Context:** ~861 tokens to load the full skill; ~46 tokens descriptions-first.

## Done means

- [ ] Scanner run over the full scope.
- [ ] Every finding read with file, line, and reason.
- [ ] Every BLOCK fixed or covered by a written, dated, owned exception.
- [ ] Re-scan after fixes: green.
- [ ] Fixture suite run and passing.
- [ ] Verdict handed to the security-director.
