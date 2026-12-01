---
name: input-validation-audit
description: "Audit input validation at every boundary: injection, traversal, oversized input, wrong types; use it on every change that adds an input."
invoked-by: both
cost: high
---

## Purpose

An input-validation audit reads every boundary where untrusted data enters one feature and checks that it is validated before it reaches anything trusted: queries, shells, rendered pages, file paths, and downstream services. Validation at the boundary is the difference between an input and an instruction. The audit ends with each input's verdict, not a general claim that inputs are checked.

## Inputs

- The feature: every input — body, query, header, file, user value.
- The spec: what each input may be, and what it must never be.
- The code paths each input reaches.
- The security rules for the project.

## Steps

1. List every input, including the quiet ones: headers, file names, ids in URLs, values from other services.
2. Check validation at the boundary for each input: type, shape, size, and allowed values — before it reaches anything trusted.
3. Prefer allowlists over denylists: a denylist is a list of attacks already known, and the next one is not on it.
4. Check size and type limits: uploads, long strings, and deep structures all need a ceiling.
5. Check the failure path: bad input gets a safe rejection, not a crash and not a leak.
6. Write each finding with its input, its path, and its concrete fix.

## Outputs

- A per-input verdict: validated, or not, with the evidence.
- Findings with concrete fixes, per input.
- A note on the failure path: safe rejections only.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The input comes from our own page." | Attackers bypass the page; every input is untrusted until validated. |
| "The framework handles it." | The framework handles what it is told to handle; the audit checks what was actually told. |
| "A denylist covers the bad values." | A denylist covers the bad values already known; the next one is not on it. |

## Red flags

- An input reaching a query, shell, or page unvalidated.
- A denylist where an allowlist belongs.
- No size limit on an upload or a long string.
- Bad input causing a crash or a leak.
- An input from another service treated as trusted.

## Golden run

- **Input:** a search endpoint taking a raw query string into the data layer, plus a file upload with no size limit.
- **Expected output:** both flagged with input, path, and fix (parameterised query, size ceiling); every other input verified validated at the boundary.
- **Pass criteria:** every input listed including the quiet ones, every input validated at the boundary or flagged, failure path safe.
- **Cost:** high — one full boundary walk.
- **Context:** ~784 tokens to load the full skill; ~34 tokens descriptions-first.

## Done means

- [ ] Every input listed, quiet ones included.
- [ ] Every input validated at the boundary or flagged.
- [ ] Allowlists where they belong.
- [ ] Size and type limits on every input.
- [ ] Failure path safe: rejection, not crash or leak.
- [ ] Findings written with input, path, and fix.
