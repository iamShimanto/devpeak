---
name: api-explore
description: Explore one unfamiliar API before the spec uses it — endpoints, auth, errors, limits, and pagination, from the official docs — and write the contract the build may rely on; use it whenever a feature calls a third-party API or a new internal service.
invoked-by: model
cost: medium
---

## Purpose

An API used from memory is an API that returns a surprise: a
different error shape, a rate limit the spec never mentioned, a
pagination rule the list page never handled. This skill explores one
API before the spec uses it, from the official docs, and writes the
contract the build may rely on: the endpoints, the auth, the error
shape, the limits, and the pagination — each with its docs URL.

Exploration is reading, not calling. A live probe against a real
service happens only with the user's approval and against a sandbox
or test key, never against production, and never with a real secret
in the notes. Where the docs are silent, the gap is recorded, not
filled in from a guess.

## Inputs

- One API and the feature that will call it.
- Its official documentation (reference, auth guide, error guide,
  rate-limit page).
- The api-endpoint template (`core/templates/api-endpoint.md`).

## Steps

1. List the endpoints the feature needs, with method and path, from
   the API reference. An endpoint the docs do not list is an
   endpoint the feature may not use.
2. Record the auth: what kind (key, token, OAuth), where it goes
   (header, query), and how it is obtained. Never write a real
   credential in the notes — the shape of the auth, not a value.
3. Record the error shape: the status codes, the error body, and
   what each code means for the caller. A caller that does not know
   the error shape cannot handle the error.
4. Record the limits: rate limits, payload limits, pagination rules
   (page size, cursor, total). A list without a pagination rule will
   silently drop rows.
5. Record what the docs do not answer as gaps, with the page
   checked. If a sandbox exists, note how a probe would run — the
   probe itself needs the user's approval first.
6. Write the contract from the template, each fact with its docs
   URL, and hand it to the spec-writer. The spec cites the contract,
   not the exploration notes.

## Outputs

- The API contract: endpoints, auth shape, error shape, limits,
  pagination — each with its docs URL.
- The gaps the docs did not answer, listed with owners.
- A probe plan, where a sandbox exists, waiting on the user's word.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The API is a standard REST API." | Standard REST still has its own error shape, its own limits, and its own pagination. |
| "I will learn the errors when they happen." | Errors learned in production are incidents. Errors learned from the docs are handling code. |
| "The docs page is long, I will read it as I build." | Reading as you build means the spec was written without the contract, and the build inherits the gaps. |
| "I will just try a call and see." | A live call without approval is a call against a service nobody agreed to touch. |

## Red flags

- An endpoint used that the docs do not list.
- An error shape missing from the contract.
- A rate limit or pagination rule the notes never mention.
- A real credential written in the exploration notes.
- A live probe run without the user's approval.

## Golden run

- **Input:** the loans feature must check a payment provider's API
  for a refund endpoint, its auth, and its error shape.
- **Expected output:** the contract lists the refund endpoint
  (method, path), bearer-token auth in the header, the error body
  shape with its status codes, the rate limit (requests per minute)
  and the pagination rule — each with its docs URL; one gap listed
  (the docs do not state the refund webhook retry behaviour).
- **Pass criteria:** every endpoint from the reference, auth shape
  without a value, error shape complete, limits and pagination
  recorded, gap listed.
- **Cost:** medium — one API reference read, one contract.
- **Context:** ~1115 tokens to load the full skill; ~62 tokens descriptions-first.

## Done means

- [ ] Every endpoint the feature needs is listed from the reference.
- [ ] Auth shape recorded, with no real credential written down.
- [ ] Error shape, limits, and pagination recorded with docs URLs.
- [ ] Gaps listed, never guessed.
- [ ] The contract is in the template, ready for the spec to cite.
