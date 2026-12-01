---
name: api-client-gen
description: Generate the client for one API — typed, versioned, and regenerated from the contract — so callers never hand-write what the contract already says; use it when a service gains a second caller or the contract changes.
invoked-by: model
cost: medium
---

## Purpose

A hand-written API client drifts from the API it calls: a field
renamed, a type changed, an error shape the client never heard
of. A generated client cannot drift — it is built from the
contract, and when the contract changes, the client is
regenerated. This skill generates the client from the contract,
checks it in versioned, and makes regeneration part of the change
that moves the contract.

It generates one client for one API, in the caller's language,
from the contract as it is.

## Inputs

- The API contract: the shapes, the endpoints, the errors — from
  the contract file, not from memory.
- The caller's language and its HTTP client.
- The generator: the tool that turns the contract into code, and
  its version.

## Steps

1. Read the contract as it is — the file, not the docs, not
   memory. A client generated from a stale contract is a stale
   client.
2. Generate the client with the pinned generator version, and
   check the output in: the types, the calls, and the error
   shapes.
3. Write the thin layer the generator does not: the base URL, the
   auth header, the timeout, and the retry rule — once, in one
   place.
4. Test the generated client against the real API: one call per
   endpoint, and one error case. A client never called is a
   client never proved.
5. Wire regeneration into the contract change: the contract moves,
   the client regenerates, and the tests run — in the same change.

## Outputs

- The generated client, checked in and versioned.
- The thin layer: base URL, auth, timeout, retry.
- The regeneration step, wired to the contract change.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Hand-written is more control." | Hand-written is more drift. The contract is the control; the generator enforces it. |
| "The API rarely changes." | Rarely is when the drift is found — in production, by the caller that trusted the old shape. |
| "Generation is overkill for one caller." | One caller becomes two, and the second copies the first one's drift. Generate from the start. |
| "We will regenerate manually." | Manually is never. The regeneration is wired to the change, or it does not happen. |

## Red flags

- A client generated from a stale contract.
- A generator version that floats.
- Auth, timeout, or retry logic copied into every call site.
- A contract change merged without regenerating the client.
- A generated client never called against the real API.

## Golden run

- **Input:** the loans API gains a search endpoint; the web app
  calls it through a generated client.
- **Expected output:** the contract change regenerates the
  client in the same change, the search call is typed, and a test
  calls the real endpoint through it.
- **Pass criteria:** client from the current contract;
  generator pinned; thin layer in one place; regeneration wired;
  real call proved.
- **Cost:** medium — one contract, one client, one proof.
- **Context:** ~891 tokens to load the full skill; ~54 tokens descriptions-first.

## Done means

- [ ] The client was generated from the current contract.
- [ ] The generator version is pinned.
- [ ] Auth, timeout, and retry live in one thin layer.
- [ ] Regeneration is wired to the contract change.
- [ ] The client was proved against the real API.
