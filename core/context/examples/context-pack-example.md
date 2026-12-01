---
id: pack-20261201-loans
budget: 4000
used: 1180
created: 2026-12-01
mode: packed
---

# Context pack — loans feature

Run: build the loans module (route + service + repository + schema +
test) from the approved spec. Built by the context-pack skill from the
spec and the three source files the run needs.

## Pinned

- Decision: deploys go through git pull on the server only
  (source: .devpeak/memory/facts.md, reason: a hand copy served the
  old build twice).
- Contract: POST /api/loans returns 201 with the loan id
  (source: design/spec.md, API contract section).
- Contract: POST /api/loans/return returns 200 and marks the loan
  returned (source: design/spec.md, API contract section).
- Test result: 8/8 CRUD tests pass on the loans module
  (source: session log 2026-12-01, run at 13:02).

## Summaries

### design/spec.md — ~640 tokens

- Headings: Data model, API contract, Tasks, Risks
- First lines: "## Summary — the loans milestone adds lending to the task tracker."

### src/loans/service.ts — ~310 tokens

- Headings: createLoan, listLoans, markReturned
- First lines: "export async function createLoan(input: CreateLoanInput)"

### src/loans/schema.ts — ~230 tokens

- Headings: Loan, CreateLoanInput
- First lines: "export const LoanSchema = z.object({"

## Filed

- filed/loans-queue-search.md — search results for "BullMQ retry
  policy", filed 2026-12-01. The decision it informed (BullMQ with
  3 retries, exponential backoff) is pinned in facts.md.
- filed/loans-draft-spec.md — superseded draft of the loans spec,
  filed 2026-12-01.

## Left out

- src/loans/old-service.ts — superseded implementation, lives in git
  history.
- node_modules/ — never packed; dependencies are named in the spec,
  not pasted.

## History

- 2026-12-01 — pruned: removed filed/loans-queue-search.md from the
  pack (reason: the search is two sessions old and the decision it
  informed is already pinned). Pinned items unchanged.
