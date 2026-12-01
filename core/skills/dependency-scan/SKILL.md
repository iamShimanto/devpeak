---
name: dependency-scan
description: Evaluate one candidate dependency before adopting it — size, transitive dependencies, maintenance signals, and licence pointer — and say whether it earns its place; use it before a new package is added.
invoked-by: model
cost: low
---

## Purpose

Every dependency is a promise the project will keep: its size ships
in the bundle, its transitive dependencies ship with it, and its
maintenance — or its abandonment — becomes the project's problem.
This skill evaluates one candidate dependency before it is adopted:
how big it is, what it pulls in, whether it is maintained, and what
licence it carries — so the decision is made on evidence, not on
star count.

This is the research-time evaluation of a candidate. It is not the
dependency-audit skill: dependency-audit watches the dependencies
the project already has (vulnerable, unpinned, unused) and runs
before every release. dependency-scan asks, before adopting, whether
a new package earns its place at all.

## Inputs

- One candidate package and the job it would do.
- Its package metadata: size, dependencies, last release, open
  issues, licence.
- The license-check skill, where the licence needs a comparison.

## Steps

1. Record what the package does in one sentence, and what the
   project would do without it. A package with no clear job is a
   package that should not be adopted.
2. Measure its size: the installed size and the bundle cost where
   that matters. A small package that pulls in a large tree is a
   large package.
3. List its transitive dependencies. A package with ten
   dependencies is ten promises, not one — each of them needs the
   same maintenance check.
4. Check the maintenance signals: last release date, open issue
   count and age, whether the project answers its issues. A package
   with no release in two years is a package the project may have to
   fork.
5. Record its licence, and hand any licence question to
   license-check. A dependency-scan does not decide licences; it
   points at them.
6. Give a verdict: adopt, adopt with a note (what to watch), or do
   not adopt — with the reason. Hand the verdict to compare-options
   where two candidates compete.

## Outputs

- The evaluation: size, transitive dependencies, maintenance
  signals, licence — each with its source.
- The verdict: adopt, adopt with a note, or do not adopt, with the
  reason.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "It has a lot of stars, it must be fine." | Stars measure popularity, not maintenance, size, or licence. |
| "It is only a small package." | A small package with a large dependency tree is a large package. |
| "We can remove it later if it goes stale." | Removal later means untangling every import. The check is cheap now. |
| "The job is small, any package will do." | A small job done by an unmaintained package is a small job with a large tail. |

## Red flags

- A candidate evaluated on star count alone.
- Transitive dependencies never listed.
- A last release two years old with no note about it.
- A licence never recorded.
- A package adopted with no verdict written down.

## Golden run

- **Input:** three candidate date libraries for the loans feature,
  each claiming the same job.
- **Expected output:** all three evaluated on size, transitive
  dependencies, last release, and licence; one is marked do-not-adopt
  (no release in two years, twelve open issues older than a year);
  one is marked adopt-with-a-note (large tree, watch the bundle);
  one is marked adopt.
- **Pass criteria:** every candidate measured on all four signals,
  transitive dependencies listed, verdict per candidate with a
  reason, licence handed to license-check where it needed one.
- **Cost:** low — three package pages read, one verdict each.
- **Context:** ~1064 tokens to load the full skill; ~50 tokens descriptions-first.

## Done means

- [ ] The job the package would do is written in one sentence.
- [ ] Size and transitive dependencies are listed with sources.
- [ ] Maintenance signals are recorded: last release, open issues, responsiveness.
- [ ] Licence is recorded, with questions handed to license-check.
- [ ] The verdict is adopt, adopt with a note, or do not adopt, with the reason.
