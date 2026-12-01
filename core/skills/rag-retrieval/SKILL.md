---
name: rag-retrieval
description: Tune how the RAG system finds its answers — how many chunks, how they are ranked, and what happens when nothing is relevant; use it when the evals say the right chunk is not coming back.
invoked-by: both
cost: medium
---

## Purpose

Retrieval is where a RAG system is won or lost: the right chunk ranked second is a wrong answer, and the right chunk ranked tenth is an answer the model never sees. Rag-retrieval tunes the finding — how many chunks, how they are ranked, and what counts as relevant — until the eval set says the expected source comes back, for every question.

The 'nothing relevant' case is the test that matters. A retriever that always returns something will return the least-wrong chunk for a question the documents cannot answer, and the model will answer from it with confidence.

## Inputs

- The eval set, and the questions that fail it today.
- The retrieval settings: how many chunks, and how they are ranked.
- The relevance bar: the score below which nothing is returned.
- The documents, and how they changed since the index was built.

## Steps

1. Run the eval set and list the failures: which questions missed their expected source, and what came back instead.
2. Tune the count first: too few chunks starves the answer, too many drowns it — the number is found by the evals, not guessed.
3. Tune the ranking second: the score that puts the expected source first, and the re-ranking that breaks ties by the document's authority.
4. Set the relevance bar: below it, the system returns nothing and the answer is 'I do not know' — a silence is better than an invented answer.
5. Fix the documents where the failure is theirs: a missing section, a misleading heading, a chunk split in the wrong place.
6. Run the eval set again and record the before and after: the tuning is a number, not a feeling.

## Outputs

- A retrieval tuned by the eval set: count, ranking, and relevance bar.
- The failures fixed — by tuning, or by fixing the documents.
- A before-and-after eval result, recorded.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "More chunks is always better." | More chunks is more noise; the count is found by the evals, and the evals say when more hurts. |
| "The retriever should always return something." | Always returning something is inventing with extra steps; below the bar, the answer is 'I do not know'. |
| "A failed retrieval is the question's fault." | A failed retrieval is the tuning's fault or the document's fault; the question is the test, and the test is right. |

## Red flags

- The expected source ranked below the chunks the model sees.
- No relevance bar — every question returns something.
- A count chosen by guessing instead of by the evals.
- A failure fixed by changing the question instead of the tuning.
- No before-and-after record of the tuning.

## Golden run

- **Input:** A RAG index over the DevPeak docs with a ten-question eval set, three questions failing to retrieve their expected source.
- **Expected output:** The count and ranking tuned, the relevance bar set, and all ten questions retrieving their expected source; the before-and-after recorded.
- **Pass criteria:** All ten eval questions retrieve their expected source, and a question the docs cannot answer returns nothing.
- **Cost:** medium — eval run, tuning, document fixes, and the re-run.
- **Context:** ~945 tokens to load the full skill; ~46 tokens descriptions-first.

## Done means

- [ ] The eval failures are listed with what came back instead.
- [ ] The count and ranking are tuned by the evals.
- [ ] The relevance bar is set, and below it the answer is 'I do not know'.
- [ ] Document failures were fixed in the documents.
- [ ] The before-and-after eval result is recorded.
