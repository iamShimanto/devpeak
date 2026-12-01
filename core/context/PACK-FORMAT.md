# Context pack format

A context pack is one run's working context, written as a plain file
so a later reader — human or agent — can see exactly what the run
knew, what it pinned, what it filed, and what it left out. Packs live
in the user's project under `.devpeak/context/packs/`, one file per
pack, written from `core/templates/context-pack.md` and built by
`scripts/peak_context.py pack build`. The policy behind the format is
in [POLICY.md](POLICY.md).

## Frontmatter

Every pack file carries this frontmatter:

```text
---
id: pack-20261201-loans
budget: 4000
used: 1240
created: 2026-12-01
mode: packed
---
```

- `id` — `pack-YYYYMMDD-<slug>`, unique per pack.
- `budget` — the pack's token budget, set when it is built
  (default 4,000). A pack over budget is refused at build time.
- `used` — the tokens the pack file itself costs, estimated as
  characters divided by 4. The estimate is honest about being an
  estimate: it is the same rule the script uses everywhere.
- `created` — the date the pack was built, `YYYY-MM-DD`.
- `mode` — `packed` (summaries + pins) or `full` (whole files pasted;
  only for a short run that can afford it, and the pack says so).

## Pinned

Decisions, contracts, and test results the run must not lose. Each
pinned item names its source, so it can be checked:

```text
## Pinned

- Decision: deploys go through git pull on the server only
  (source: .devpeak/memory/facts.md, reason: a hand copy served the
  old build twice).
- Contract: POST /api/loans returns 201 with the loan id
  (source: design/spec.md, API contract section).
- Test result: 10/10 pass on the loans module
  (source: session log 2026-12-01, run at 13:02).
```

A pinned item is short on purpose. A pin that needs three
paragraphs is a file, not a pin — file it, and pin the one sentence
that matters.

## Summaries

One entry per source file the pack was built from. A summary is the
file's headings plus its first lines — enough to know what the file
holds without pasting it whole:

```text
## Summaries

### src/loans/service.ts — ~820 tokens

- Headings: createLoan, listLoans, markReturned
- First lines: "export async function createLoan(input: CreateLoanInput)"
```

## Filed

Exploration output the run produced but does not need in context:
search results, file lists, superseded drafts. Each filed item is a
file under `.devpeak/context/filed/`, listed here with what it is and
when it was filed:

```text
## Filed

- filed/loans-search.md — search results for "BullMQ retry", filed 2026-12-01.
- filed/loans-draft-spec.md — superseded draft of the loans spec, filed 2026-12-01.
```

Filed output is retrieved by context-retrieve, one item at a time,
only when a later step asks for that exact item. The whole filing
cabinet is never loaded at once — that would undo the pack.

## Left out

What the pack deliberately did not include, and where it lives. A
pack that does not say what it left out is a pack a reader cannot
trust — the omission might be a decision, or it might be a mistake:

```text
## Left out

- src/loans/old-service.ts — superseded implementation, lives in git history.
- node_modules/ — never packed; dependencies are named in the spec, not pasted.
```

## History

Every prune is recorded here, with its reason and date, so the pack
shows what it used to hold and when it stopped holding it:

```text
## History

- 2026-12-01 — pruned: removed filed/loans-search.md from the pack
  (reason: the search is two sessions old and the decision it informed
  is already pinned). Pinned items unchanged.
```

A pack with no History section has never been pruned. That is fine
for a fresh pack and suspicious for a month-old one.
