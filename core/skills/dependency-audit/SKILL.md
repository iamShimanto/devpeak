---
name: dependency-audit
description: "Audit one project's dependencies: known vulnerable versions, unpinned versions, unused packages; use it when dependencies change and before every release."
invoked-by: both
cost: medium
---

## Purpose

A dependency audit reads one project's dependency list the way the project reads its own code: every package is shipped code the team did not write. It finds known vulnerable versions, unpinned versions that can drift, unused packages kept out of habit, and over-broad packages pulled in for one helper. Each item gets a fix and a date — a vulnerable version with no date is a vulnerability the team has accepted without saying so.

## Inputs

- The project's dependency list and lockfile.
- The advisory data for the project's ecosystems.
- The usage evidence: which packages the code actually imports.
- The project's pinning policy.

## Steps

1. List every dependency with its pinned version, from the lockfile — not from memory.
2. Check each version against known advisories. A vulnerable version names its fix version and its date.
3. Check pinning: every dependency pinned to a known version. An unpinned version can drift on the next install.
4. Check usage: a package nothing imports is a candidate for removal, not a keepsake.
5. Check breadth: a package pulled in for one helper may be replaceable by a few lines of the project's own code.
6. Write each item with its fix and its date. A fix with no date is a wish, not a plan.
7. Re-run the audit after the fixes and confirm the list is clean.

## Outputs

- Vulnerable versions, each with a fix version and a date.
- Unpinned versions, each with its pin.
- Unused packages, listed for removal.
- A clean re-run after the fixes.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The package is popular, so it must be safe." | Popular packages have advisories too; popularity is not a patch. |
| "We will pin it later." | Later means the next install can pull a different version than the one that was tested. |
| "Removing it might break something." | That is what the usage check and the tests are for; keeping it breaks nothing today and costs attention forever. |

## Red flags

- An unpinned dependency.
- A vulnerable version with no fix date.
- An unused package kept just in case.
- A lockfile missing or out of step with the manifests.
- A dependency added without a review.

## Golden run

- **Input:** a loans service with its dependency list and lockfile: one unpinned package, one version with a known advisory, one unused package.
- **Expected output:** all three listed — vulnerable version with fix version and date, unpinned version with its pin, unused package listed for removal — re-run clean.
- **Pass criteria:** every dependency checked from the lockfile, every item has a fix and a date, re-run clean.
- **Cost:** medium — one dependency list plus advisory check.
- **Context:** ~814 tokens to load the full skill; ~38 tokens descriptions-first.

## Done means

- [ ] Every dependency listed from the lockfile.
- [ ] Every version checked against advisories.
- [ ] Every unpinned version pinned.
- [ ] Every unused package listed for removal.
- [ ] Every item has a fix and a date.
- [ ] Re-run after fixes: clean.
