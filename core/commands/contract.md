---
name: contract
description: "Test an API against its written contract: request and response shapes, status codes, breaking-change detection; use it when an endpoint is added or changed."
cost: low
model_tier: default
group: quality
---

## Purpose

Test an API against its written contract: request and response shapes, status codes, breaking-change detection; use it when an endpoint is added or changed.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:test-engineer | Writes the contract test: shape, status codes, breaking changes. |
| 2 | skill:contract-test | Runs the contract-test flow. |

## Inputs

- The endpoint's written contract.
- The endpoint running.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: contract test written — shapes and status codes match, breaking changes caught.
```

## Done means

- [ ] Request and response shapes match the contract.
- [ ] Status codes match the contract, error cases included.
- [ ] A breaking change is caught before it ships.
