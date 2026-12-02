---
name: deps
description: "Audit the project's dependencies: known vulnerable versions, unpinned versions and unused packages; use it when dependencies change and before every release."
cost: low
model_tier: default
group: security
---

## Purpose

Audit the project's dependencies: known vulnerable versions, unpinned versions and unused packages; use it when dependencies change and before every release.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:dependency-auditor | Owns the dependency verdict: what must change and by when. |
| 2 | skill:dependency-audit | Audits vulnerable, unpinned, and unused packages, each with a fix and a date. |
| 3 | skill:supply-chain-audit | Checks the lockfile and the package sources behind the list. |
| 4 | skill:supply-chain-sign | Signs the skill and example tree after the audit: `python3 scripts/peak_security.py sign`; `verify` must pass before the release. |

## Inputs

- The project's dependency list and lockfile.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: dependency audit printed — vulnerable, unpinned and unused, each with its action.
```

## Done means

- [ ] Every dependency is pinned to a known version.
- [ ] Vulnerable versions name their fix and date.
- [ ] Unused packages are listed for removal.
- [ ] The tree is signed, and `verify` passes.
