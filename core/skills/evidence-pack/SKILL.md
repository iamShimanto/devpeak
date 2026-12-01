---
name: evidence-pack
description: Assemble the citation pack the spec cites — one entry per claim, with source URL, version, and date checked — and keep it true as the research changes; use it at the end of every research run, before the spec is written.
invoked-by: model
cost: low
---

## Purpose

Research that lives in a chat message is research the spec cannot
cite and the next session cannot re-check. This skill assembles the
evidence pack: one entry per claim, with the source URL, the version
checked, and the date checked — written from the evidence-pack
template, kept in the project, and cited by the spec. The pack is
the record that turns "we checked" into "here is what we checked,
when, and where".

A claim enters the pack only with all three parts: source, version,
date. A claim missing one part stays out of the pack, and a claim
outside the pack stays out of the spec. That is the rule that keeps
the spec honest: the spec cites the pack, and the pack cites the
world.

## Inputs

- The research findings: docs-check reports, source-verify
  reports, comparison tables, benchmark reports.
- The evidence-pack template
  (`core/templates/evidence-pack.md`).
- The spec the pack will serve.

## Steps

1. Collect the findings from the research skills: each finding
   already carries its source, version, and date. A finding missing
   one of the three goes back to the skill that produced it — the
   pack does not complete other people's citations.
2. Write one entry per claim: the claim in one sentence, the source
   URL, the version checked, the date checked, and what was
   verified. A claim that needs two sentences is two claims.
3. Check every entry for staleness: a citation older than 90 days
   is stale, and a stale citation is re-checked before the pack is
   handed over — or marked stale in the pack, with the re-check
   owned and dated. A stale citation presented as current is a
   citation that lies about its age.
4. Cross-check the pack against the spec's needs: every unfamiliar
   item in the spec has at least one entry, and every entry serves
   an item in the spec. An entry with no item is research nobody
   asked for; an item with no entry is a gap.
5. Hand the pack to the spec-writer. The spec cites the pack by
   entry, and the research-first gate (in the research-standards
   rule) refuses a spec whose items have no entries.
6. When the research changes — a new version, a corrected claim —
   update the pack in place with the new date, and note the change.
   The pack is a living record, not a snapshot that goes stale in
   silence.

## Outputs

- The evidence pack: one entry per claim, with source URL, version,
  and date checked.
- The staleness report: which entries were re-checked, which are
  marked stale with an owner and a date.
- The coverage check: every spec item has an entry, every entry
  serves an item.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The findings are in the chat, the spec can cite those." | A chat message is not a record the next session can open. The pack is. |
| "The citation is almost complete, the date can wait." | A citation without a date has no age, and a citation with no age cannot be judged stale or current. |
| "This claim is obvious, it does not need a source." | An obvious claim with no source is a claim nobody can re-check. The pack carries it or the spec does not. |
| "The pack is done, it does not need updating." | Research changes. A pack that is never updated is a pack that goes stale in silence. |

## Red flags

- An entry missing source, version, or date.
- A stale citation presented as current.
- A spec item with no entry in the pack.
- An entry with no item in the spec.
- A pack updated without a new date on the changed entry.

## Golden run

- **Input:** the loans research run: a docs-check report on
  BullMQ 5.x, a source-verify report on delayed jobs, and a
  comparison table for the queue choice.
- **Expected output:** the pack carries three entries — the retry
  options, the delayed-job claim, the queue decision — each with
  source URL, version 5.x, and the date checked; the staleness
  check finds one entry 95 days old and marks it stale with a
  re-check owner and date; the coverage check finds every spec
  item covered.
- **Pass criteria:** every entry has source + version + date, the
  stale entry is marked with owner and date, every spec item has
  an entry, no entry is orphaned.
- **Cost:** low — three findings collected, one pack written.
- **Context:** ~1238 tokens to load the full skill; ~55 tokens descriptions-first.

## Done means

- [ ] Every entry has source URL, version, and date checked.
- [ ] Stale entries are re-checked or marked stale with owner and date.
- [ ] Every spec item has an entry; every entry serves an item.
- [ ] The pack is handed to the spec-writer, and the spec cites it by entry.
- [ ] Changes to the research update the pack with a new date.
