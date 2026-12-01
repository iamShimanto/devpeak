---
name: context-pack
description: Build a context pack for one run — summarise the files it needs into the pack format with a token budget, pin what matters, file the rest for retrieval; use it when a run is drowning in context or about to start a long job.
invoked-by: model
cost: low
---

## Purpose

A run that pastes whole files to answer one question will run out
of room halfway through the answer. This skill builds the pack the
run needs instead: it takes the files, summarises each one into
headings and first lines, pins the decisions, contracts, and test
results the run must not lose, and files the exploration output for
retrieval on demand. The pack is a plain file under
`.devpeak/context/packs/`, written from the context-pack template,
in the format `core/context/PACK-FORMAT.md` defines.

The pack has a budget, set when it is built (default 4,000 tokens).
A pack over budget is refused at build time, with the biggest items
named — the builder prunes before the run starts, not halfway
through it. The token estimate is characters divided by 4, and the
skill says so: an estimate, honestly labelled, beats a precise
number nobody can reproduce.

## Inputs

- The run and what it needs to know.
- The files the run needs, and the pin list from the context-pin
  skill.
- The context-pack template (`core/templates/context-pack.md`).
- The pack format (`core/context/PACK-FORMAT.md`) and the policy
  (`core/context/POLICY.md`).
- `scripts/peak_context.py` — the tool that builds the pack.

## Steps

1. Ask context-pin for the pin list: the decisions, contracts, and
   test results this run must not lose. A pack built without a pin
   list pins whatever the builder happened to remember.
2. Build the pack with `peak_context.py pack build --files <files>
   --budget <tokens> --pin <pinned files>`: the script summarises
   each file (headings + first lines), writes the pack, and reports
   the tokens used. If the build is refused for being over budget,
   drop a file or a summary — do not raise the budget to fit the
   pack.
3. Check the pack against the format: frontmatter complete (id,
   budget, used, created, mode), Pinned section with sources,
   Summaries with token counts, Filed with paths, Left out with
   where each item lives, History present.
4. Read the Left out section back: does it name everything the run
   might need that the pack does not hold? A pack that does not say
   what it left out is a pack a reader cannot trust.
5. Hand the pack to the run. The run reads the pack, not the whole
   files — and when it needs a filed item, it asks context-retrieve
   for that one item, never for the whole filing cabinet.
6. Record the pack's context with the context-measure skill, so
   the run's cost is on the record.

## Outputs

- The pack file: `.devpeak/context/packs/<slug>.md`, within budget,
  in the pack format.
- The tokens used, against the budget.
- The Left out list, with where each item lives.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Pasting the files is faster than packing them." | Pasting is faster until the run runs out of room halfway through the answer. Packing is the faster run. |
| "The run is short, it does not need a pack." | A short run that pastes whole files still pays for the whole files. The pack is the cheap version. |
| "I will raise the budget, the pack is important." | A budget raised to fit the pack is not a budget. Drop a file or a summary instead. |
| "The Left out section is paperwork." | A pack that does not say what it left out is a pack a reader cannot trust. |

## Red flags

- A pack built with no pin list behind it.
- A pack over budget that was built anyway.
- A Pinned item with no source.
- A Left out section missing or empty on a pack that omits files.
- A run reading whole files when a pack exists.

## Golden run

- **Input:** the loans build run needs the spec and three source
  files; the pin list names the deploy decision, the two API
  contracts, and the test result.
- **Expected output:** the pack is built within its 4,000-token
  budget (used: about 1,200); the Pinned section carries the
  decision, both contracts, and the test result, each with its
  source; the Summaries carry headings and first lines for all
  four files; the Left out section names the superseded service
  file and `node_modules/`.
- **Pass criteria:** pack in format, within budget, pins with
  sources, summaries with token counts, Left out complete.
- **Cost:** low — four files summarised, one pack written.
- **Context:** ~1224 tokens to load the full skill; ~55 tokens descriptions-first.

## Done means

- [ ] The pin list came from context-pin before the pack was built.
- [ ] The pack is within its budget, in the pack format.
- [ ] Every pinned item names its source.
- [ ] Every summary carries its token count.
- [ ] Left out names what was omitted and where it lives.
