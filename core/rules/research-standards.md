# Research standards

Research first, code second. For any unfamiliar library, API, or
pattern, the pipeline's Plan stage must cite current official
documentation — version-checked at build time — before
implementation starts. This is the rule that stops the studio
writing last year's API from memory.

## The research-first gate

- Every unfamiliar library, API, or pattern in a spec needs a
  citation in the spec's Sources section: the source URL, the
  version checked, and the date checked. All three, or it is not a
  citation. The citation is one row of the Sources table (see
  `core/templates/spec.md`): claim, source URL, version, date
  checked, evidence pack entry.
- A spec whose unfamiliar items have no citations is refused. The
  research-lead refuses it, names the missing citations one by one,
  and the plan does not proceed until they exist. The gate refuses;
  it does not warn, and it does not accept a promise to add the
  citations later.
- The plan stage checks the gate again: a plan sequences work only
  from a spec that passed it. A plan that sequences uncited work
  is refused the same way.
- The spec cites the evidence pack, by entry. A claim in the spec
  with no pack entry behind it is a claim cited from memory, and
  memory is not a source.

## What counts as a citation

- The source is the current official documentation: the project's
  own docs site or repository docs, or its own release notes. A
  tutorial, a forum answer, or a blog post is not a citation for
  how something works.
- The version is the version the docs describe, recorded from the
  docs or the release page — never from memory.
- The date is the date the docs were checked, `YYYY-MM-DD`.

## Staleness

- A citation older than 90 days is stale. A stale citation is
  re-checked before the build starts, or marked stale in the
  evidence pack with an owner and a re-check date. A stale citation
  presented as current is a citation that lies about its age.
- A re-check that finds the docs changed updates the pack entry
  with the new version and date, and notes the change.

## Gaps

- What the official docs do not answer is recorded as an open
  question with an owner and a needed-by date — never guessed into
  the spec. A build does not start with an open gap its spec
  depends on.

## Ownership

- The research-lead owns the evidence standard and the gate. The
  researcher does the checking. The spec-writer cites the pack.
  Nobody signs their own research: the researcher hands findings
  to the lead, and the lead signs the pack or sends it back.
