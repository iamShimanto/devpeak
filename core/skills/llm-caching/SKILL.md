---
name: llm-caching
description: Cache what the model already said — exact matches and near matches — so a repeated question costs nothing and answers instantly; use it when the same prompts keep coming back.
invoked-by: both
cost: medium
---

## Purpose

A model call is the most expensive line in the product, and the same question is asked more often than anyone admits: the same loan summary, the same FAQ, the same draft. Llm-caching answers the repeat from the cache — exact match first, then a near match by meaning — so the second asking costs nothing and answers instantly.

The cache is only as safe as its invalidation. A cached answer about a loan that changed is a wrong answer served fast; every cached entry carries what it was computed from, and a change to that source retires it.

## Inputs

- The prompts that repeat, and how often each one is asked.
- The source each answer was computed from, and how a change to it is known.
- The near-match rule: how similar a question must be to reuse an answer.
- The cache store, and its size and expiry rules.

## Steps

1. Find the repeats with the ai-telemetry skill: the prompts asked more than once, and what they cost.
2. Cache the exact match first: the same prompt returns the same answer, with the source and the time it was computed.
3. Add the near match second: a question close enough in meaning reuses the answer, and the threshold is written down and tested — a threshold guessed is a threshold that serves the wrong answer.
4. Tie every entry to its source: when the source changes, the entry retires — a cached answer about a changed loan is a wrong answer.
5. Set the expiry: a time limit and a size limit, so the cache never grows without bound and never serves an answer older than the project accepts.
6. Measure it: the hit rate, the money saved, and the wrong answers served from the cache — the last number is the one that matters.

## Outputs

- A cache for exact and near matches, with the threshold written down.
- Entries tied to their sources, retired when the source changes.
- A hit rate and a saved-cost number, measured.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Caching is premature, the volume is small." | A small volume with a repeated prompt is already paying twice for the same answer; the cache is the fix, and the telemetry names the repeats. |
| "A near match is close enough, no threshold needed." | Close enough without a threshold is the wrong answer served with confidence; the threshold is written down and tested. |
| "The cache can live forever, the answers do not change." | Answers change when their sources change; an entry without a source and an expiry is a wrong answer waiting for its moment. |

## Red flags

- A cache with no invalidation — entries that never retire.
- A near-match threshold that was never written down or tested.
- A cached answer served after its source changed.
- A cache with no size or time limit.
- No measurement of the hit rate or the wrong answers served.

## Golden run

- **Input:** A loan-summary feature: the same ten loan files summarised repeatedly, and a loan file that changes after its summary was cached.
- **Expected output:** The repeats answered from the cache instantly; the changed loan's entry retired and recomputed; the hit rate and the saved cost measured.
- **Pass criteria:** The repeats cost nothing, the changed loan is recomputed, and no stale answer is served.
- **Cost:** medium — repeat analysis, exact and near-match cache, invalidation, and measurement.
- **Context:** ~1003 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] The repeats are named from telemetry, not guessed.
- [ ] Exact matches return from the cache; near matches use a written threshold.
- [ ] Every entry is tied to its source and retires when the source changes.
- [ ] The cache has a time limit and a size limit.
- [ ] The hit rate and the saved cost are measured.
- [ ] No stale answer was served in the proof.
