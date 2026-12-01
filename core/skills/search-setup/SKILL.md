---
name: search-setup
description: Build the project's own search — the index, the query, and the ranking — so users find records by text instead of exact ids; use it when the spec calls for search over the project's own data.
invoked-by: model
cost: medium
---

## Purpose

Users do not search by id. They type a borrower's name, a loan purpose, or a few words from a note, and expect the right records back in a useful order. This skill builds the project's own search in one run — the index over the project's data, the query that runs against it, and the ranking that decides what comes first. Search that returns everything, or returns the right record tenth, is a feature users stop using.

The distinction matters: search-integrate connects one search provider — its account, its client, its API. This skill builds search over the project's own data, whichever engine sits underneath: which fields are indexed, how a query is parsed and matched, how results are ranked, and how the index stays true as records change. Integrating a provider gives the project an engine; this skill gives it a search that answers the project's own questions.

## Inputs

- The approved spec, with what users search for, which fields matter, and how results must be ordered.
- The data model: the records to index, the fields on each, and which fields are searchable.
- The search engine or index the project will use, and where it runs.
- The write paths that create, change, and delete searchable records.
- The project's tests and code-review step, so ranking is proven before it merges.
- The expected data size and growth, so the index design fits the load it will carry.

## Steps

1. Read the spec for the search. Note what users type, which records must be found, and what "best match first" means. If the ranking rule is vague — "most relevant first" — stop and raise it; do not invent the ranking while writing the query.
2. Choose the fields to index, and write them down: the fields users search, the fields they filter by, and the fields that must never be searchable, such as internal notes or personal identifiers the spec does not allow to surface.
3. Build the index: the records, the indexed fields, and the shape of an indexed document, in one place. Indexing must be a repeatable build from the database, not a one-off script nobody can re-run.
4. Write the query: how user text is parsed, which fields it matches, how partial words are handled, and what an empty or nonsense query returns. A query that crashes on an empty string is a query that will crash in production.
5. Write the ranking in one place: the rule that orders results, with the weights or the sort it uses, so the order is a decision the team can read and change. The ranking must be explainable in one sentence.
6. Keep the index true: every create, update, and delete of a searchable record updates the index in the same step. A search that returns deleted loans, or misses a loan created an hour ago, is a search nobody trusts.
7. Add the guards: a limit on how many results one query returns, a limit on query length, and a timeout, so one search cannot exhaust the service. Log slow queries with the query text and the time they took.
8. Write the tests: an exact name finds the record, a partial word finds it, a word in the wrong field does not, results arrive in the ranked order the spec states, a deleted record stops appearing, and an empty query returns the stated result instead of an error.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
10. Hand the search to code-review with the indexed fields, the query rules, and the ranking attached. Do not merge, and do not add the next searchable record type, until the review verdict is in.

## Outputs

- An index over the project's own data, built repeatably from the database.
- A written list of indexed fields, including the fields that must never be searchable.
- A query that parses user text, matches the indexed fields, and handles empty input.
- A ranking rule, written in one place and explainable in one sentence.
- Index updates tied to every create, update, and delete of a searchable record.
- Query guards: result limits, query length limits, and a timeout, with slow-query logging.
- Passing tests for exact, partial, and wrong-field matches, ranking order, and deletion.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| A database text match is search, an index can come later | A text match scans every row, slows as data grows, and cannot rank; the index is the search |
| Ranking can be the database order, users will scroll | The right record tenth is the right record unfound; order is the feature, not a nicety |
| The index can be updated nightly, it is close enough | A loan created this morning is unfindable all day, and a deleted loan keeps appearing |
| Any field can be indexed, more fields means better search | An indexed internal note surfaces facts the spec never allowed users to find |
| An empty query is an edge case, it will not happen | Users submit empty searches constantly; the edge case is the first thing production sees |

## Red flags

- Search runs as a full scan with no index behind it.
- The ranking lives in the query code with no written rule, or cannot be explained in one sentence.
- A created or deleted record does not change the index in the same step.
- A query has no result limit, length limit, or timeout.
- A field the spec forbids from search is indexed and searchable.
- Search was added without a test proving the ranked order.

## Golden run

- **Input:** the loans API spec asks for loan search: an officer types a borrower's name or a loan purpose, results rank exact name matches first, then purpose matches, then partial matches; a deleted loan must never appear.
- **Expected output:** an index over loans with borrower name and purpose indexed, a query that parses the officer's text, a ranking rule with exact name first, index updates on create, update, and delete, query guards, and tests covering exact, partial, and wrong-field matches and ranking order.
- **Pass criteria:** every test passes, lint and type checks pass, searching a borrower's exact name returns their loan first, searching a purpose word finds the matching loans, and a deleted loan returns no result.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1860 tokens to load the full skill; ~47 tokens descriptions-first.

## Done means

- [ ] The index is built over the project's own data and can be rebuilt repeatably.
- [ ] The indexed fields are written down, including the fields that must never be searchable.
- [ ] The query parses user text, matches the indexed fields, and handles empty input without error.
- [ ] The ranking rule is written in one place and explainable in one sentence.
- [ ] Every create, update, and delete of a searchable record updates the index in the same step.
- [ ] Query guards — result limit, query length limit, timeout — are in place, with slow-query logging.
- [ ] Tests cover exact, partial, and wrong-field matches, ranking order, and deletion, and all tests pass.
- [ ] A deleted record returns no result in search.
- [ ] Lint and type checks pass on the new files.
- [ ] The search has been handed to code-review and not merged before its verdict.
