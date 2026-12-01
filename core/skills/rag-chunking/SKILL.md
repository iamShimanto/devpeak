---
name: rag-chunking
description: Split documents into chunks a retriever can use — small enough to be relevant, large enough to make sense, with headings kept as context; use it when the RAG index is built or rebuilt.
invoked-by: both
cost: medium
---

## Purpose

A chunk is the unit the retriever thinks in: too large and it retrieves a page when the answer is a paragraph; too small and it retrieves a sentence with no context. Rag-chunking splits the documents at their natural joints — headings, paragraphs, lists — so each chunk is one idea, with its heading carried along so the idea still makes sense alone.

The heading is the context the chunk keeps. A paragraph without its heading is a fact without a subject; the chunk carries the heading it came from, and the answer can cite both.

## Inputs

- The documents to chunk, and their structure — headings, lists, tables.
- The chunk size: how large a chunk may be, and how much it may overlap.
- The metadata each chunk keeps: file, line, and heading.
- The eval set, to judge whether the chunks retrieve well.

## Steps

1. Read the documents and name their joints: headings, paragraph breaks, and list boundaries — the chunker splits at joints, never in the middle of a sentence.
2. Set the size from the rag-pipeline template: large enough for one idea, small enough that a retrieved chunk is mostly relevant.
3. Split with overlap at the edges, so an idea that spans a boundary is not lost between two chunks.
4. Keep the metadata on every chunk: the file, the starting line, and the heading it sits under — a chunk without its source is a fact without a witness.
5. Rebuild the chunks when a document changes, and retire the chunks of a document that was removed.
6. Judge the chunks by the eval set: if the right chunk does not retrieve, the chunking is wrong — not the question.

## Outputs

- Chunks split at the documents' natural joints, with overlap.
- Every chunk carrying its file, line, and heading.
- An eval result showing whether the chunks retrieve.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Fixed-size chunks are simpler." | Fixed-size chunks split sentences and lose headings; the split follows the document's joints, and the joints are the point. |
| "Metadata is overhead, the text is enough." | Text without a source cannot be cited, and an uncited answer is a failure; the metadata is the citation. |
| "Rebuilding on every change is wasteful." | An index that does not rebuild serves answers from documents that no longer exist; the rebuild is the correctness. |

## Red flags

- Chunks split in the middle of a sentence.
- A chunk with no file, line, or heading.
- No overlap, so ideas spanning a boundary are lost.
- Chunks from a removed document still in the index.
- A retrieval failure blamed on the question instead of the chunking.

## Golden run

- **Input:** The DevPeak docs: headings, lists, and paragraphs, with a ten-question eval set.
- **Expected output:** Chunks split at headings and paragraph breaks with overlap, every chunk carrying file, line, and heading, and the eval set retrieving the right chunk for every question.
- **Pass criteria:** Every eval question retrieves a chunk from its expected file, and no chunk is split mid-sentence.
- **Cost:** medium — chunking rules, split, metadata, and the eval check.
- **Context:** ~928 tokens to load the full skill; ~46 tokens descriptions-first.

## Done means

- [ ] Chunks split at natural joints, never mid-sentence.
- [ ] Every chunk carries its file, line, and heading.
- [ ] Overlap keeps ideas that span a boundary.
- [ ] Changed documents rebuild; removed documents retire.
- [ ] The eval set judges the chunks, and it passes.
