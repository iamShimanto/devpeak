---
name: compatibility-scan
description: Check one candidate against the project's stack, versions, and platforms — the version matrix, the conflicts, and what must change — before the candidate is adopted; use it whenever a new library, tool, or service is proposed.
invoked-by: model
cost: low
---

## Purpose

A library that works in the abstract and breaks in this project is
the most expensive kind of wrong: the decision looked right, the
build found the conflict, and the reversal cost is paid in the
middle of the work. This skill checks one candidate against the
project as it actually stands — the stack, the versions, the
platforms — and writes the version matrix, the conflicts, and what
must change for the candidate to fit.

Compatibility is checked against the recorded stack, not the
remembered one. The project-memory skill owns the durable record of
what the project runs; this skill reads it, and if the record is
wrong, the record is corrected first.

## Inputs

- One candidate and the job it would do.
- The project's stack as recorded in `facts.md` (versions included).
- The candidate's compatibility claims, from its official docs.

## Steps

1. Read the project's stack from `facts.md`: runtimes, frameworks,
   databases, platforms, and their versions. If the record is
   missing a version the check needs, correct the record first —
   a compatibility check against an unknown version is a guess.
2. Read the candidate's compatibility claims from its official
   docs: supported versions, supported platforms, peer
   dependencies. A claim from a third party is not the source.
3. Build the version matrix: each of the project's versions
   against the candidate's supported range — supported, unsupported,
   or untested. Untested is a verdict, not a blank.
4. List the conflicts: every version or platform where the
   candidate does not fit, and what must change for it to fit (an
   upgrade, a different version of the candidate, a platform
   dropped). A conflict with no named change is a conflict nobody
   can fix.
5. Where the docs are silent on a version the project runs, record
   the gap with the docs-gap skill. Silence about a version is not
   support for it.
6. Give a verdict: fits, fits with changes (named), or does not
   fit — and hand it to compare-options where the candidate
   competes.

## Outputs

- The version matrix: project versions against supported ranges,
  with supported, unsupported, or untested per cell.
- The conflicts, each with what must change.
- The verdict: fits, fits with changes, or does not fit.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "It works with the latest version, and we run the latest." | The latest of what, exactly? The project's versions are recorded; the matrix is the check. |
| "The docs say it supports our stack." | The docs say it supports a range. The matrix says whether this project's versions fall inside it. |
| "Compatibility is the same for every candidate." | It is not — one candidate supports the project's Node version and the other does not, and that is the decision. |
| "We will find out when we install it." | Finding out at install time is finding out after the decision. The check is cheap before it. |

## Red flags

- A check run against the remembered stack instead of `facts.md`.
- A matrix with an untested cell left blank.
- A conflict with no named change.
- Silence in the docs treated as support.
- A candidate adopted with no verdict written down.

## Golden run

- **Input:** a candidate queue library for the loans feature, to
  be checked against the project's recorded stack (Node 20,
  Next.js 15, PostgreSQL 16).
- **Expected output:** the matrix shows the candidate supports
  Node 20 and PostgreSQL 16 and is untested on Next.js 15 (the
  docs do not mention it); one conflict named (the candidate needs
  a Redis version the project does not run, and the change is
  named); the verdict is fits with changes; the untested cell is
  recorded as a gap.
- **Pass criteria:** stack read from `facts.md`, matrix complete
  with supported/unsupported/untested, every conflict with its
  change, silence recorded as a gap, verdict written.
- **Cost:** low — one stack read, one docs read, one matrix.
- **Context:** ~1164 tokens to load the full skill; ~56 tokens descriptions-first.

## Done means

- [ ] The stack was read from `facts.md`, with versions.
- [ ] The matrix covers every project version against the supported range.
- [ ] Every cell is supported, unsupported, or untested — none blank.
- [ ] Every conflict names what must change.
- [ ] The verdict is fits, fits with changes, or does not fit.
