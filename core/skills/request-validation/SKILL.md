---
name: request-validation
description: Validate one request's input — the shape, the types, and the rejection — so bad input never reaches the service; use it when an endpoint accepts input.
invoked-by: model
cost: medium
---

## Purpose

Bad input that reaches the service becomes a bad record, a confusing failure, or a crash three layers down from where the mistake was made. This skill validates one request's input in one run — the shape, the types, and the rejection — so bad input never reaches the service. The boundary is one place, the rules are written down, and a request that fails them is turned away with a clear answer.

This is not error-handling. Request-validation rejects bad input: what is checked, where it is checked, and which requests are turned away. Error-handling shapes the response when it does: the code, the status, and the body the client receives. Validation decides the rejection; error-handling decides how the rejection is answered. One without the other is either silent acceptance or a rejection nobody can read.

One run covers one endpoint and its input. Different endpoints with different inputs are separate runs, so each schema stays exact.

## Inputs

- The approved spec, with the endpoint, its fields, and the rules for each one.
- The request the endpoint accepts: body, query, and path parameters, and which are required.
- The project's error shape, so a rejection is answered the way the API answers failures.
- The types the service expects downstream, so validation agrees with what the service can use.
- The existing validation conventions, if any, so this endpoint does not invent a second style.
- The clients that call the endpoint, and the mistakes they actually make.

## Steps

1. Read the spec for the endpoint. List every field it accepts, whether each is required or optional, and the rule for each one. If a field has no rule, stop and raise it — do not invent the rule while writing the schema.
2. Define the schema in one place: the shape, the type of each field, and the constraints — ranges, lengths, formats, and allowed values. The schema is the contract, not a comment beside the handler.
3. Validate at the route boundary, before the service is called and before anything is written. Validation that runs inside the service is too late: the bad input is already past the door.
4. Check types strictly: a number that arrives as text, a date that does not parse, and a value outside its range are all rejected. Never coerce silently, because silent coercion turns a client's mistake into a record nobody can explain.
5. Validate nested objects and arrays with the same strictness as the top level. A bad item inside a list is a bad request, not a detail the service can sort out later.
6. Decide the policy for unknown fields — reject them or ignore them — and write it down. The policy is the same for every endpoint on the API, never decided per handler.
7. Reject with the project's error shape: the failure names the fields that failed and why, so the client can fix the request instead of guessing. The rejection never reaches the service layer.
8. Write the tests: a valid request passes, each bad field is rejected on its own, a missing required field is rejected, a wrong type is rejected, and the unknown-field policy behaves as decided. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript and use the `.ts` extension in relative imports.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
10. Hand the validation to code-review with the schema, the unknown-field policy, and the test results attached. Do not merge, and do not add the next endpoint, until the review verdict is in.

## Outputs

- One schema per endpoint: shape, types, and constraints for every field.
- Validation at the route boundary, before the service is called.
- Strict type checks with no silent coercion.
- Nested objects and arrays validated as strictly as the top level.
- A written unknown-field policy, the same across the API.
- Passing tests for valid input, each bad field, missing required fields, wrong types, and unknown fields.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The service can check the input itself when it uses it | The service checks it three layers down, after side effects, and the failure points at the wrong place |
| Coercing a string to a number is harmless | A coerced value hides the client's mistake, and the record it creates cannot be explained later |
| Only the top level needs checking, nested data is the client's problem | A bad item inside a list is still a bad request, and the service that trusts it writes a bad record |
| Unknown fields can be ignored quietly | Quietly ignored fields make a client believe a value was accepted when it was thrown away |

## Red flags

- The service is called before validation runs.
- A wrong type is coerced silently instead of rejected.
- A nested object or array item is not validated.
- The rejection does not name the fields that failed.
- The unknown-field policy differs between endpoints.
- A field with no rule in the spec was given one in code.
- The schema was added without a test per bad field.

## Golden run

- **Input:** the spec for `POST /loans` requires a borrower id, an amount that is a positive number, and a term in months from 6 to 60; anything else must be rejected before the service runs.
- **Expected output:** one schema for the endpoint with all three fields and their rules, validation at the route boundary, and a rejection that names the failing fields in the project's error shape.
- **Pass criteria:** every test passes, lint and type checks pass, a valid loan request reaches the service, an amount of -500 is rejected, a term of 120 is rejected, a missing borrower id is rejected, and a wrong type for the amount is rejected.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1719 tokens to load the full skill; ~37 tokens descriptions-first.

## Done means

- [ ] The schema covers every field the endpoint accepts, with its rule written down.
- [ ] No field was given a rule the spec does not state.
- [ ] Validation runs at the route boundary, before the service is called.
- [ ] Types are checked strictly, with no silent coercion.
- [ ] Nested objects and arrays are validated as strictly as the top level.
- [ ] The unknown-field policy is written down and the same across the API.
- [ ] The rejection names the fields that failed, in the project's error shape.
- [ ] Tests cover valid input, each bad field, missing required fields, wrong types, and unknown fields, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] The validation has been handed to code-review and not merged before its verdict.
