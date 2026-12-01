# Research

Research first, code second. For any unfamiliar library, API, or
pattern, the Plan stage must cite current official documentation —
version-checked at build time — before implementation starts. This
guide is the user side of the system. The rule behind it is
`core/rules/research-standards.md`.

## Why

A spec that cites an API from memory is a spec that will be wrong in
exactly the place nobody checks. The Research system exists to stop
the studio writing last year's API from memory: every unfamiliar
item gets checked against the current official docs, and the spec
cites the check — source URL, version, and date — instead of the
memory of the person who did the research.

## The research-first gate

The gate runs in the Plan stage, in `/spec` and `/plan`, and it is a
refusal, not a warning:

- Every unfamiliar library, API, or pattern in a spec needs a
  citation in the spec's Sources section: the source URL, the
  version checked, and the date checked. All three, or it is not a
  citation.
- A spec whose unfamiliar items have no citations is refused. The
  research-lead refuses it, names the missing citations one by one,
  and the plan does not proceed until they exist.
- The plan stage checks the gate again: a plan sequences work only
  from a spec that passed it.
- A citation older than 90 days is stale. A stale citation is
  re-checked before the build starts, or marked stale in the
  evidence pack with an owner and a re-check date.

Run the gate on a spec directly:

```bash
python3 scripts/peak_research.py gate --spec design/spec.md
```

A dependency the studio has already used at this version is marked
`(known)` in the spec's Dependencies section and needs no citation.
Everything else needs one.

## What counts as a citation

- **Source:** the current official documentation — the project's own
  docs site or repository docs, or its own release notes. A
  tutorial, a forum answer, or a blog post is not a citation for how
  something works.
- **Version:** the version the docs describe, recorded from the docs
  or the release page — never from memory.
- **Date:** the date the docs were checked, `YYYY-MM-DD`.

## The flow

1. `/research` — the research-lead owns the evidence standard;
   research-first writes the brief (one question per unfamiliar
   item); docs-check checks the current official docs; evidence-pack
   assembles the citation pack.
2. The researcher runs the checking skills: source-verify for a
   claim, compare-options where two options compete, api-explore for
   an unfamiliar API, benchmark-scan for a performance claim,
   changelog-scan where a version moved, license-check for a licence
   question, dependency-scan before a new package is adopted,
   pattern-scan for the idiomatic shape, upgrade-scan for the move
   between versions, docs-gap where the docs are silent,
   example-scan to vet an official example, cost-scan for the price,
   compatibility-scan against the project's stack.
3. The evidence pack is handed to the spec-writer. The spec cites
   the pack by entry — never from memory.
4. `/spec` and `/plan` run the gate. A plan with a missing citation
   is refused, with the missing citations named.

## The evidence pack

One entry per claim: the claim in one sentence, the source URL, the
version checked, the date checked, and which skill verified it. The
pack lives in the project (from `core/templates/evidence-pack.md`)
and is signed by the research-lead. A claim enters the pack only
with all three parts; a claim missing one part stays out of the pack,
and a claim outside the pack stays out of the spec.

## Gaps

What the official docs do not answer is recorded as an open
question with an owner and a needed-by date — never guessed into the
spec. A build does not start with an open gap its spec depends on.
The docs-gap skill owns the record; the research handover lists the
open gaps for the spec writer.

## Commands and skills

- `/research` — research first, code second (research-lead,
  research-first, docs-check, evidence-pack).
- `/compare` — compare options on the same criteria
  (compare-options).
- `/spec`, `/plan` — carry the research-first gate.
- Skills (16): `research-first`, `docs-check`, `compare-options`,
  `source-verify`, `api-explore`, `benchmark-scan`,
  `changelog-scan`, `license-check`, `dependency-scan`,
  `pattern-scan`, `upgrade-scan`, `docs-gap`, `example-scan`,
  `cost-scan`, `compatibility-scan`, `evidence-pack`.
- Agents: `research-lead` (owns the evidence standard and the gate),
  `researcher` (does the checking).

## Licence: check vs audit

Two skills, one line between them. `license-check` compares the
licences of **candidates before one is adopted**. `licence-audit`
scans what the project **already ships** (dependencies, its own
licence file, content) and runs before every release. Audit what is
shipped; check before adopting.
