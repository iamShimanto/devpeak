---
name: dependency-review
description: Review dependency changes in one change — new packages, version bumps, and lockfile drift — before they merge; use it when a pull request touches package.json, a lockfile, or a dependency list.
invoked-by: both
cost: medium
---

## Purpose

A dependency change looks like one line in a diff and behaves like a decision that lasts years: a new package brings its own dependencies, its own licence, its own maintenance, and its own vulnerabilities. Dependency-review reads every dependency change in a change — added, removed, bumped — and asks whether each one earns its place: is it needed, is it maintained, is it safe, and does something already in the project do the job.

The review starts from the lockfile, not the summary. Read the actual diff: which packages moved, by how much, and what came with them. A major bump with no changelog note, a new package for one function call, a lockfile that drifted from package.json — each is a finding, because each is a decision the author may not have made on purpose.

The neighbours draw the boundary of this skill. dependency-audit audits the whole project's dependencies on a schedule — dependency-review judges one change's dependency diff before it merges. dependency-scan evaluates one candidate dependency before it is adopted — dependency-review checks the change that adopts it, including the bump and the lockfile. licence-audit checks licences across the project — dependency-review flags a licence change in the diff and hands it there.

## Inputs

- The dependency diff: package.json and the lockfile, before and after.
- The changelog or release notes for each bumped package, from its official source.
- The project's dependency policy: what is pinned, what is allowed, what is banned.
- The vulnerability feed for the versions involved (dependency-audit output, if one exists).

## Steps

1. List every dependency change in the diff: added, removed, bumped, and by how much — patch, minor, or major. A change with no lockfile update, or a lockfile that drifted from package.json, is a finding before any judgement is made.
2. For each bump, read the changelog between the versions. A major bump with breaking changes and no migration note in the change is blocking; a minor bump with a noted behaviour change is major unless the change handles it.
3. For each new package, ask three questions: is it needed, is it maintained, and does something already in the project do the job. A new package for one function call, a package with no release in over a year, or a package duplicating one already installed are all findings.
4. Check the weight: what the new package adds to the install and to the bundle, and how many transitive dependencies come with it. A small addition with dozens of transitive packages is a finding — the dependency tree is the real cost.
5. Check safety: known vulnerabilities in the new versions, and whether the bump fixes one. A bump that introduces a known vulnerability is blocking; a bump that fixes one is a reason to merge, recorded in the review.
6. Check licences: a new package's licence against the project's policy. A licence the policy bans is blocking, and the finding goes to licence-audit with the evidence attached.
7. Sort findings by severity — blocking (known vulnerability introduced, banned licence, major bump unhandled, lockfile drift), major (unmaintained package, duplicated package, unnoted behaviour change), minor (changelog note missing, weight worth noting) — and give the verdict: APPROVED when there are no blocking findings, NEEDS CHANGES otherwise.
8. Hand the findings to the author with concrete fixes, each tied to a package and a version — "replace moment with date-fns, already a transitive dependency, for the one format call" is a fix; "review the dependencies" is not.

## Outputs

- Findings grouped by severity: blocking, major, minor, each tied to a package and a version.
- The bump table: every change with its size, its changelog note, and its safety check.
- A verdict: APPROVED or NEEDS CHANGES, with the reason in one sentence.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| It is only a patch bump, it cannot break anything | A patch bump with a behaviour change breaks callers that trusted the version — the changelog decides, not the number |
| The package is popular, so it is fine | Popularity is not maintenance, safety, or need — the three questions decide |
| The lockfile will be fixed later | A lockfile that drifts from package.json installs different versions on different machines — later is a different bug |
| We need it for one call, it is harmless | One call is the most expensive reason to add a package — the tree it brings costs more than the call saves |

## Red flags

- A lockfile that does not match package.json.
- A major bump with breaking changes and no migration note.
- A new package for one function call, or duplicating one already installed.
- A package with no release in over a year.
- A known vulnerability introduced by a bump, or a banned licence.
- A verdict of APPROVED with a blocking finding still open.

## Golden run

- **Input:** a pull request bumps 3 dependencies: pg 8.11 to 8.23 (changelog: no breaking changes, 1 CVE fixed), lodash 4.17.20 to 4.17.21 (security patch, no behaviour change), and adds moment for one date-format call — moment has had no release in over a year, and date-fns is already a transitive dependency of the project.
- **Expected output:** a review with 1 blocking finding (moment must not be added — unmaintained, and date-fns already covers the call), 0 findings on the pg and lodash bumps (both approved, the pg bump fixing a CVE recorded as a reason to merge), a NEEDS CHANGES verdict, and a concrete fix: use date-fns for the format call and drop moment.
- **Pass criteria:** every dependency change was listed with its size, every bump had its changelog read, the new package faced all three questions, safety and licence were checked, and the verdict matches the findings.
- **Cost:** medium — one diff read plus three changelog checks.
- **Context:** ~1680 tokens to load the full skill; ~48 tokens descriptions-first.

## Done means

- [ ] Every dependency change is listed with its size: patch, minor, or major.
- [ ] Every bump had its changelog read between the versions.
- [ ] Every new package faced the three questions: needed, maintained, not duplicated.
- [ ] The weight and the transitive tree were checked.
- [ ] Safety and licence were checked for every change.
- [ ] The lockfile matches package.json.
- [ ] Findings are grouped by severity, each with a concrete fix.
- [ ] The verdict is APPROVED only with zero blocking findings.
