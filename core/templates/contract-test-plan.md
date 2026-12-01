<!--
When to use: when one API needs contract tests — the written contract, the cases, and the check that catches breaking changes.
When not to use: do not use it without a written contract to test against, and never let a contract test pass by loosening the contract.
-->

# Contract test plan: <API name>

This plan covers the contract tests for `<API, e.g. POST /api/<resource>>` — the contract, the cases, and the breaking-change check.

## Contract

- Contract source: <e.g. the OpenAPI file at `<path>`, or the llm-endpoint-contract for this endpoint>.
- Version: <e.g. v1> — the contract version is bumped when: <the rule, e.g. any response field changes>.
- The contract is the source of truth: <code is changed to match it, never the other way round without a review>.

## Cases

| Case | Request | Expected response |
| ---- | ------- | ----------------- |
| <e.g. valid create> | <body with all required fields> | <201, body matches the response schema exactly> |
| <e.g. missing required field> | <body without `<field>`> | <400, error names the field> |
| <e.g. wrong type> | <`<field>` as a string instead of a number> | <400, error names the field> |
| <e.g. unknown field> | <body with an extra field> | <400, or the field is ignored — say which> |
| <e.g. not found> | <id that does not exist> | <404 with the standard error shape> |
| <e.g. unauthorised> | <no token / wrong tenant> | <401 / 403 with the standard error shape> |

## Schema checks

- Every response is validated against the contract schema: <field names, types, required vs optional>.
- No extra fields leak: <the response contains exactly the fields the contract names>.
- Error responses follow: <the shared error shape — code, message, and field errors where relevant>.

## Breaking-change check

- The check runs: <e.g. in CI on every change to the contract or the endpoint>.
- Breaking changes: <removing a field, renaming a field, changing a type, tightening a validation>.
- A breaking change requires: <a new API version, or an approved exception recorded here with the date and approver>.
- Non-breaking changes: <adding an optional field, adding an endpoint — safe under the same version>.

## Consumer and provider

- Provider: <the service that implements the endpoint>.
- Consumers: <the clients that rely on it — frontend, mobile, partner integrations>.
- Consumer tests: <each consumer runs its own contract checks against a mock that matches this contract>.

## Pass bar

- All cases green against the real service, not a mock, on every PR that touches the endpoint or the contract.
- Owner: <name>, review date: <date>.
