---
name: license-check
description: Compare the licences of candidate libraries before adopting one — what each licence allows, forbids, and requires — against the project's licence policy; use it when choosing between options, before a dependency is added.
invoked-by: model
cost: low
---

## Purpose

A licence decision made after a library is already in the build is
a decision made twice: once by the developer who added it, and once
by whoever has to remove it. This skill compares the licences of
candidate libraries before one is adopted: what each licence allows,
what it forbids, and what it requires — measured against the
project's own licence policy — so the choice is made with the licence
in the room, not discovered after release.

This is the research-time comparison of candidates. It is not the
licence-audit skill: licence-audit scans what the project already
ships (dependencies, its own licence file, content) and is run
before every release. license-check asks, before adopting, whether
a candidate may be adopted at all. The two skills name each other so
the line between them stays visible.

## Inputs

- The candidate libraries and the decision they serve.
- Each candidate's licence, from its own repository or package
  metadata — not from memory.
- The project's licence policy: what it allows, what it forbids.
- The compare-options skill, where the licence is one criterion
  among several.

## Steps

1. List each candidate with its licence, from the candidate's own
   repository or package metadata. A licence remembered from last
   year may have changed; the metadata is the check.
2. For each licence, write what it allows, what it forbids, and
   what it requires (attribution, same-licence sharing, patent
   grant) in plain words. A licence summarised as "permissive" with
   no detail is not a comparison.
3. Measure each licence against the project's policy: allowed,
   forbidden, or needs a decision. A licence the policy forbids ends
   the candidate's run here, however good the library is.
4. Where a licence needs a decision, write the question for the
   owner — the user, or the compliance-engineer — with the exact
   clause that forces the question. Do not decide a licence question
   on the project's behalf.
5. Hand the comparison to compare-options, where the licence is one
   criterion beside fit, cost, and risk. A library that wins on fit
   and loses on licence has lost, and the table shows why.

## Outputs

- The licence comparison: each candidate with its licence, what it
  allows, forbids, and requires.
- The policy verdict per candidate: allowed, forbidden, or needs a
  decision — with the question written for the owner where it needs one.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "All open-source licences are basically the same." | A copyleft licence and a permissive one are different obligations, and the difference arrives as a letter. |
| "The library is small, its licence does not matter." | Small libraries carry the same licence as large ones, and the same obligations. |
| "We will sort the licence out if anyone asks." | Sorting it out after release means re-shipping; sorting it now means one decision. |
| "The package page says MIT, that is enough." | The package page is a claim. The licence file in the repository is the source — check it. |

## Red flags

- A candidate's licence recorded from memory instead of its metadata.
- A licence summarised as "permissive" with no allowed/forbidden/required detail.
- A policy-forbidden licence kept in the running.
- A licence question decided without the owner.
- A dependency added with no licence check behind it.

## Golden run

- **Input:** two candidate date libraries for the loans feature:
  one MIT, one under a licence the project's policy forbids for
  shipped code.
- **Expected output:** the comparison lists both licences with
  what each allows, forbids, and requires; the forbidden one is
  marked forbidden with the policy clause named; the MIT one is
  marked allowed; the decision names the MIT library, with the
  licence as one criterion in the comparison table.
- **Pass criteria:** every licence from its own metadata, plain-word
  allowed/forbidden/required per licence, policy verdict per
  candidate, no forbidden candidate kept in the running.
- **Cost:** low — two licence files read, one comparison.
- **Context:** ~1212 tokens to load the full skill; ~55 tokens descriptions-first.

## Done means

- [ ] Every candidate's licence is from its own metadata, not memory.
- [ ] Each licence is written out as allows, forbids, and requires.
- [ ] Every candidate has a policy verdict: allowed, forbidden, or needs a decision.
- [ ] Licence questions are written for the owner, never decided alone.
- [ ] The comparison feeds compare-options as one criterion among several.
