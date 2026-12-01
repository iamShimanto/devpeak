---
name: search-integrate
description: Integrate one search provider or engine — indexing, querying, and ranking — so users find what exists and never find what does not; use it when a product's search is a database LIKE or returns nothing useful.
invoked-by: model
cost: medium
---

## Purpose

Search is the feature users judge most harshly and forgive least:
a search that returns nothing for something that exists, or
everything for something specific, is a search that teaches users
not to search. This skill integrates search properly — what is
indexed, how it is queried, how results are ranked — so the right
result is first, the wrong result is absent, and the empty result
says what to do next.

It integrates one search provider or engine for one product. It
never indexes what users may not see, and never ranks by
recency what should rank by relevance.

## Inputs

- The content to search: what is indexed, and who may see each
  item.
- The queries: what users type, including the misspelled and the
  partial.
- The provider or engine: its indexing, its query language, and
  its ranking.

## Steps

1. Decide what is indexed, field by field, and what is not.
   Indexing a field users may not see is a leak through search.
2. Index with the right analysis: the language, the stemming, and
   the handling of partial words — so "loa" finds "loan" and
   "lone" does not outrank it.
3. Rank by relevance first: the match in the title beats the match
   in the body, the exact match beats the partial. Recency is a
   tie-breaker, not the ranking.
4. Handle the empty result: say what was searched, suggest the
   closest match, and say what to do next. An empty page with no
   guidance is a dead end.
5. Measure the search: the share of searches that end in a click,
   and the top searches with no result. A search nobody measures
   is a search nobody improves.

## Outputs

- The search integration: index, query, ranking, empty state.
- The measurement: click-through and the top no-result searches.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "LIKE is good enough." | LIKE is good enough until the user types a partial word, a misspelling, or a synonym — and then it returns nothing. |
| "Ranking is a detail." | Ranking is the search. The right result on page three is a result never found. |
| "Empty results are rare." | Empty results are the searches that failed, and the top ones are the content that is missing. |
| "We will tune it later." | Later is when the measurement exists. The measurement is part of the integration. |

## Red flags

- Content indexed that some users may not see.
- Ranking by recency where relevance should rule.
- An empty result with no guidance.
- A search with no measurement.
- A partial query that returns nothing.

## Golden run

- **Input:** the loans service search: users search by borrower
  name and loan id; the database LIKE returns nothing for partial
  names.
- **Expected output:** the index covers name and id with partial
  matching, exact matches rank first, an empty search suggests
  the closest match, and the click-through is measured.
- **Pass criteria:** partial queries work; relevance ranks
  first; empty state guides; measurement exists.
- **Cost:** medium — one index, one ranking, one measurement.
- **Context:** ~916 tokens to load the full skill; ~52 tokens descriptions-first.

## Done means

- [ ] The index covers the right fields, and nothing users may not see.
- [ ] Partial and misspelled queries return results.
- [ ] Exact matches rank above partial ones.
- [ ] Empty results guide the user onward.
- [ ] Click-through and no-result searches are measured.
