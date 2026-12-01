<!--
When to use: for a RAG pipeline — copy it, name the documents, the chunking, the index, and the answer rule.
When not to use: for a feature that answers from the model's memory; if the answer must come from your documents, this is the template.
-->

# RAG pipeline — <name>

## Documents

- In: <which documents, and where they live>
- Out: <what is never indexed>
- Change: <how a change to a document is noticed>

## Chunking

- Split at: <headings / paragraphs / list boundaries>
- Size: <large enough for one idea, small enough to stay relevant>
- Overlap: <how much>

## Index

- Tool: <peak_rag — plain files, TF-IDF, no external service>
- Location: <where the index lives>
- Rebuild: <when the documents change>

## Retrieval

- Chunks returned: <count>
- Ranked by: <the score>
- Relevance bar: <below it, nothing is returned>

## Answer rule

- Only from the retrieved chunks, cited — or "I do not know".

## Eval set

- Questions: <count, and where the set lives>
- Expected source per question: <file>
- Pass bar: <the number that must pass>
