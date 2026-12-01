---
name: example-scan
description: Find and vet official examples and starter code for one library — check each runs against the cited version and proves what it claims — before a pattern is copied from it; use it whenever a build starts from an example.
invoked-by: model
cost: low
---

## Purpose

Examples are the fastest way to learn a library and the fastest way
to copy its mistakes: an example written for last year's version, an
example that skips error handling, an example that works in the
demo and fails on real data. This skill finds the official examples
for one library and vets each one: does it run against the cited
version, does it prove what it claims, and what does it leave out?

An example that passes the vetting is a pattern the build may copy,
with its source named. An example that fails is not used — and the
failure is recorded, so the next person does not copy it either.

## Inputs

- One library and the pattern the build wants from its examples.
- The official examples: the project's own examples directory,
  starter, or docs samples.
- The version they must run against.

## Steps

1. Find the official examples: the project's own examples or
   starter, not a third-party tutorial's copy. A third-party
   example is a candidate that needs vetting against the official
   one, not a source on its own.
2. For each example, record what it claims to prove: the feature it
   shows, in one sentence.
3. Vet it: does it run against the cited version? Read it for the
   version it assumes (imports, APIs, config) and compare with the
   cited version. Where it can be run, run it — the run is the
   vetting, and its result is recorded.
4. Note what the example leaves out: error handling, auth, limits,
   tests. An example that leaves out error handling is an example
   the build must not copy whole.
5. Mark each example vetted or not-vetted, with the reason. A
   not-vetted example is not used, and the reason says why.
6. Hand the vetted example to the spec-writer or the builder with
   its source and version. The build cites the example, not the
   memory of having seen it.

## Outputs

- The vetted examples: what each proves, the version it runs
  against, what it leaves out.
- The not-vetted list, with reasons.
- The example the build may copy, with its source and version.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The example is from the official repo, it must be right." | Official examples go stale too. The version check is the vetting. |
| "It looks like it works." | Looking like it works is not running. The run is the proof. |
| "The example is short, the missing parts do not matter." | The missing parts are usually error handling and auth — the parts the build needs most. |
| "I will adapt it as I go." | Adapting as you go means the unvetted parts enter the build silently. Vet first, adapt second. |

## Red flags

- An example copied without checking its version.
- An example used that was never run.
- Error handling missing from the example and missing from the build too.
- A third-party example presented as official.
- A not-vetted example used with no reason recorded.

## Golden run

- **Input:** the loans feature wants the official BullMQ example
  for delayed jobs, cited for version 5.x.
- **Expected output:** the example found in the project's own
  examples; vetted — it runs against 5.x, it proves delayed jobs
  with the `delay` option in milliseconds; noted as leaving out
  error handling for a failed job; marked vetted with the run
  recorded.
- **Pass criteria:** example from the official source, version
  checked, run recorded where it could run, omissions named,
  verdict recorded.
- **Cost:** low — one example found, one vetting.
- **Context:** ~1030 tokens to load the full skill; ~54 tokens descriptions-first.

## Done means

- [ ] The example is from the official source, not a third-party copy.
- [ ] The version it runs against is checked.
- [ ] It was run where it could be run, and the result is recorded.
- [ ] What it leaves out is named.
- [ ] The verdict is vetted or not-vetted, with the reason.
