<!--
When to use: when a run is about to start a long job, or when a run is drowning in context.
When not to use: for a one-line fix that needs one file; as a copy of whole files (a pack summarises, it does not paste).
-->

# Context pack: <Run or job>

id: pack-YYYYMMDD-<slug>
budget: <tokens, default 4000>
used: <tokens, characters divided by 4>
created: <YYYY-MM-DD>
mode: packed

## Pinned

- <Decision, contract, or test result the run must not lose> (source: <file and line, or session and date>)

## Summaries

### <path> — ~<tokens> tokens

- Headings: <top-level headings>
- First lines: "<first non-empty line>"

## Filed

- <filed/<name>.md> — <what it is>, filed <YYYY-MM-DD>.

## Left out

- <What was deliberately not included> — lives at: <where it lives>

## History

- <YYYY-MM-DD> — pruned: <what was dropped, why>. Pinned items unchanged.
