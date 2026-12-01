<!--
When to use: when a new developer, reviewer, or decision-maker needs the whole system in one page — its parts, how they connect, and where decisions live.
When not to use: do not use it as a buildable spec for one feature (use spec.md), or as a glossary of terms (use glossary-doc.md).
-->

# Architecture Overview — <System name>

How <system name> is put together: its parts, how they connect, and where each decision lives.

## The system in one paragraph

<One or two sentences: what the system does, who uses it, and the one idea its design rests on.>

## Parts

| Part | What it does | Technology |
| ---- | ------------ | ---------- |
| `<part 1>` | <Its one job, in a sentence.> | <e.g. Next.js / Node / PostgreSQL> |
| `<part 2>` | <Its one job, in a sentence.> | <Technology.> |
| `<part 3>` | <Its one job, in a sentence.> | <Technology.> |
| `<part 4>` | <Its one job, in a sentence.> | <Technology.> |

## How the parts connect

- <Connection 1: which part calls which, over what — e.g. HTTPS, a queue, or a database.>
- <Connection 2: the direction data flows, and where it is stored at rest.>
- <Connection 3: what happens when a part is down — what degrades, and what stops.>

```
<TODO: a small diagram — boxes for the parts above, arrows for the connections, one line per arrow.>
```

## Data flow

1. <Step 1: where a request or event enters the system.>
2. <Step 2: what happens to it, in order, across the parts.>
3. <Step 3: where the result is stored or returned, and to whom.>

## Key decisions

| Decision | Choice | Where it lives |
| -------- | ------ | -------------- |
| <e.g. Auth> | <The chosen approach.> | <The decision log entry, or the file that implements it.> |
| <e.g. Data store> | <The chosen approach.> | <The decision log entry, or the file.> |
| <e.g. Hosting> | <The chosen approach.> | <The decision log entry, or the file.> |

## What is deliberately not here

- <A part or feature left out on purpose, and why.>
- <A simpler alternative that was rejected, and the reason in one line.>

## Risks and open questions

- <Risk 1: the part most likely to fail or to become a bottleneck, and the plan for it.>
- <Open question 1: what is still undecided, who decides it, and by when.>
