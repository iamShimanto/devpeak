<!--
When to use: when an API is defined or changed — one contract per API, stating the endpoints, shapes, errors, and versioning promises clients may rely on.
When not to use: do not use it for a single endpoint in isolation; that is the api-endpoint template. This is the whole API's contract.
-->

# API contract — <API name> (v<version>)

<One or two sentences: what this API is for, who calls it, and the base URL.>

## Base URL and versioning

- Base URL: `<https://…>`
- Version in: <URL path / header — e.g. /v1/>
- Version support: <which versions are live, and until when>

## Authentication

<How callers authenticate — see the auth contract for the full rules; name the scheme and the header here.>

## Endpoints

| Method | Path | Purpose | Auth |
| ------ | ---- | ------- | ---- |
| GET | `/<resource>` | <what it returns> | <required / optional> |
| POST | `/<resource>` | <what it creates> | <required> |

## Request and response shapes

```json
// POST /<resource> — request
{ "<field>": "<type — what it means>" }
```

```json
// 201 — response
{ "<field>": "<type — what it means>" }
```

## Errors

<The error shape — see the error contract for the full code list — plus the status codes this API uses and what each means.>

## Compatibility promises

<What clients may rely on: fields are only added, never renamed or removed without a new version; breaking changes are announced <e.g. 90 days> ahead.>

## Rate limits

<Limits per caller, the headers that report them, and what happens when they are hit.>
