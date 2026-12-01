---
name: nextjs-upgrade
description: Move one Next.js app to a newer framework version and prove nothing changed — the changelog read, the codemods, the breaking fixes, and the green build; use it when a Next.js version is behind, a security fix needs a newer release, or a feature needs a new framework capability.
invoked-by: both
cost: medium
---

## Purpose

A framework upgrade is a change to every page at once, and it fails the way every wide change fails: silently, in one corner, after the deploy. Nextjs-upgrade moves the version in order — the changelog first, the codemods second, the breaking fixes third, the proof last — so the app that comes out is the same app, on a newer framework, with the tests and the build saying so. An upgrade that starts with the version bump and hopes the tests catch the rest is an upgrade that finds its breaking change in production.

The upgrade is the execution, not the research. The neighbours draw the boundary. upgrade-scan researches the path between two versions — breaking changes, codemods, order, rollback — and hands this skill the plan; this skill runs it. compatibility-scan vets one candidate version against the app's dependencies; nextjs-upgrade moves the app to the version that passed. nextjs-app-router builds one route the right way on the version the app already has; nextjs-upgrade changes the version underneath every route. nextjs-testing adds the tests for a page; this skill runs the whole suite and the build to prove the upgrade changed nothing. An upgrade with no staging proof is a version bump with a prayer.

## Inputs

- The app: its Next.js version now, and the version it moves to.
- The upgrade-scan output: breaking changes, codemods, order, rollback.
- The compatibility-scan verdict on the target version.
- The test suite, the typecheck, and the production build — all green before the upgrade starts.
- The staging deploy, where the upgraded app is proven before production.

## Steps

1. Read the target version's changelog and upgrade guide before touching the version: every breaking change, every renamed export, every behaviour change that touches the app's routes. An upgrade that starts with the bump reads the changelog in the incident.
2. Take the upgrade-scan plan: the order of changes, the codemods to run, and the rollback — the version to return to and how. A plan with no rollback is a plan that cannot be undone.
3. Check the compatibility-scan verdict on the target version: the app's dependencies must all allow it. A dependency that pins the old version is a blocker, not a detail — resolve it before the bump.
4. Bump the version and run the codemods the plan names, one at a time, reading each diff. A codemod run blind is a codemod that rewrites what it should not have — the diff is the review.
5. Fix the breaking changes the changelog named, in the order the plan gives, touching only what the upgrade requires. An upgrade that also refactors is an upgrade whose diff nobody can review.
6. Run the full proof: the test suite, the typecheck, and the production build — all green, on the same numbers as before the upgrade. A test that was green before and red after is the upgrade talking; a test changed to pass is a test silenced.
7. Deploy the upgraded app to staging and prove it there: the main pages load, login works, the new behaviour of the release — if any — is visible, and the health endpoint answers with the new version. A staging proof skipped is a production test.
8. Record the upgrade: from version, to version, breaking changes fixed, codemods run with their file counts, test and build results before and after, and the rollback version. A record nobody can read is an upgrade nobody can repeat.

## Outputs

- The version move: from version, to version, with the changelog read first.
- Breaking changes fixed, each with its fix, and codemods run with their file counts.
- The proof: test suite, typecheck, and production build green before and after, with the same counts.
- The staging proof: pages, login, health with the new version.
- The upgrade record, with the rollback version named.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The bump is small, the tests will catch anything." | The tests catch what they cover; the changelog names what they do not — the read comes first, not after the incident. |
| "The codemod can run on the whole repo at once, unchecked." | A codemod run blind rewrites what it should not have — the diff is the review, one codemod at a time. |
| "We can fix the breaking changes as we find them in production." | A breaking change found in production is an incident; the changelog named it before the bump, for free. |
| "A red test can be updated to match the new behaviour." | A test changed to pass is a test silenced — the test that was green before and red after is the upgrade talking. |
| "Staging is the same as production, we can skip it." | Staging is where the upgrade is proven; skipping it makes production the test. |

## Red flags

- The version was bumped before the changelog was read.
- The upgrade has no rollback version named.
- A dependency pins the old version and the bump went ahead anyway.
- A codemod ran on the whole repo with no diff read.
- The upgrade also refactored code the upgrade did not require.
- A test was changed to pass instead of the code being fixed.
- The staging proof was skipped, or the health endpoint answers with the old version.

## Golden run

- **Input:** the loans app runs Next.js 16.3.3 (target 16.4.0; latest stable 16.4.6, checked 2026-12-01). The upgrade-scan plan names zero breaking changes affecting the app's routes — the 16.4.0 release notes are internal refactors and Turbopack work, no codemod applies to the app — and the rollback version 16.3.3. Before the upgrade: 42 tests green, typecheck clean, production build clean.
- **Expected output:** the changelog read first, naming zero breaking changes for the app; no codemod applies, so none runs; the full proof after — 42 tests green, typecheck clean, production build clean, the same counts as before; staging deploy proven with the main pages, login, and the health endpoint answering version 16.4.0; the record names the versions, the zero breaking changes, and the rollback version.
- **Pass criteria:** every breaking change the changelog named is fixed, no test was changed to pass, the proof counts match before and after, staging proves the new version, and the record names the rollback version.
- **Cost:** medium — one changelog read, one codemod run, one proof, one staging deploy.
- **Context:** ~1822 tokens to load the full skill; ~69 tokens descriptions-first.

## Done means

- [ ] The changelog and upgrade guide were read before the bump.
- [ ] The plan names the order, the codemods, and the rollback version.
- [ ] Every dependency allows the target version.
- [ ] Every codemod ran with its diff read, one at a time.
- [ ] Every breaking change the changelog named is fixed, and nothing else was refactored.
- [ ] The test suite, typecheck, and build are green with the same counts as before.
- [ ] Staging proves the pages, login, and health with the new version.
- [ ] The record names the versions, the fixes, the codemod counts, and the rollback version.
