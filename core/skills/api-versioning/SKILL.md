---
name: api-versioning
description: Version one API — the versioning scheme, the deprecation rule, and the migration path — so old clients keep working while the API moves; use it when the API gains a breaking change.
invoked-by: model
cost: medium
---

## Purpose

An API that changes without a version breaks every client that was built against the old shape. This skill versions exactly one API in one run — one versioning scheme, one deprecation rule, and one migration path — so old clients keep working while the API moves. A breaking change ships as a new version, the old version keeps serving exactly what it served, and every client knows how long it has and how to move.

This is not version-tag. Version-tag tags a release: a point in time, a number on a build. Api-versioning versions the API contract itself: which version a client asks for, what shape each version returns, how long an old version lives, and how a client moves from one to the other. Tagging a release does not tell an old client which contract it gets.

One run covers one API and one breaking change. If the change is not breaking — a new field, a new endpoint — it does not need a new version, and this skill says so instead of versioning anyway.

## Inputs

- The approved spec, naming the breaking change and the endpoints and fields it touches.
- The current API contract: every endpoint, its request and response shape, and its current version.
- The clients that call the API, and which version each one uses today.
- The project's deprecation policy, or the absence of one, stated plainly.
- The routing setup: how a request reaches a version today, if it reaches one at all.
- The project's docs and contract tests, so both can be updated per version.

## Steps

1. Read the spec for the breaking change. Name the change, list every endpoint and field it touches, and confirm it really breaks an old client — a new field or a new endpoint does not.
2. Choose one versioning scheme for the API — a path segment, a header, or a query value — and write down why it was chosen. One scheme per API, never a mix, and the choice is recorded where the next change can find it.
3. Keep the old version serving unchanged. The new version is built as its own contract, not by editing the old endpoints in place; an old client must get byte-for-byte the shape it got before.
4. Define how a client asks for a version, what happens when no version is given, and what happens when an unknown or unsupported version is asked for. The default version is written down, never assumed.
5. Write the deprecation rule: how long the old version lives, the sunset date, and how clients are warned — a response header, a field, or both — before the version goes away.
6. Write the migration path: a mapping from the old shape to the new shape for every breaking change, with a before-and-after example for each one, so a client can move without guessing.
7. Wire the routing so the requested version selects the contract before validation and before any business logic runs. Version selection is one place, not repeated in every handler.
8. Update the docs and the contract tests per version. The old version's tests must still pass unchanged; the new version gets its own tests for its own shape.
9. Write the tests: an old client gets the old shape, a new client gets the new shape, an unknown version is rejected, and the sunset warning is present on the old version. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript and use the `.ts` extension in relative imports.
10. Hand the version to code-review with the scheme, the deprecation rule, the migration path, and the test results attached. Do not merge, and do not retire the old version, until the review verdict is in.

## Outputs

- One versioning scheme, chosen and written down, applied consistently across the API.
- The old version still serving its old shape, unchanged, beside the new version.
- A deprecation rule with a sunset date and a warning clients can see.
- A migration path with an old-to-new mapping and a before-and-after example per breaking change.
- Contract tests per version, with the old version's tests passing unchanged.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Clients can just upgrade on release day | They cannot and will not all upgrade at once; the ones that do not break |
| One version in the URL is enough, no deprecation rule needed | A version with no sunset date lives forever, and two versions become five |
| The new version can edit the old endpoints in place | Editing in place is the break itself; the old client gets the new shape unasked |
| Migration can be a changelog line | A changelog line tells a client something changed, not how to move |

## Red flags

- A breaking change shipped without a version bump.
- The old version silently returns the new shape.
- Two versioning schemes in use on the same API.
- No sunset date, or a sunset date nobody can find.
- An unknown version returns a success response with the wrong shape.
- A migration path with no before-and-after example.
- The old version's tests were edited to match the new shape.

## Golden run

- **Input:** the spec renames the loan `status` field to `state` and changes the payment schedule shape on the loans API; version 1 must keep serving the old shape.
- **Expected output:** `/v1/loans` returns the old shape with `status`, `/v2/loans` returns the new shape with `state`, a written deprecation rule with a sunset date for v1, and a migration mapping with a before-and-after example.
- **Pass criteria:** every test passes, lint and type checks pass, an old client calling v1 sees no change, an unknown version is rejected, and the sunset warning is present on v1 responses.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1700 tokens to load the full skill; ~45 tokens descriptions-first.

## Done means

- [ ] The versioning scheme is chosen, written down, and used consistently across the API.
- [ ] The breaking change is confirmed as breaking, not merely additive.
- [ ] The old version serves its old shape unchanged beside the new version.
- [ ] The default version and the unknown-version behaviour are written down.
- [ ] The deprecation rule carries a sunset date and a warning clients can see.
- [ ] The migration path maps every breaking change with a before-and-after example.
- [ ] Contract tests exist per version, and the old version's tests pass unchanged.
- [ ] Tests cover old shape, new shape, unknown version, and sunset warning, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] The version has been handed to code-review and not merged before its verdict.
