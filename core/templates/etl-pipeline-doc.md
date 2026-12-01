<!--
When to use: when one ETL pipeline needs documenting — its source, transforms, destination, schedule, and failure handling.
When not to use: do not use it for a one-off import (use the data import spec), and do not document a pipeline that has no owner.
-->

# ETL pipeline: <Pipeline name>

This document describes one ETL pipeline: where the data comes from, how it is transformed, where it lands, when it runs, and what happens when it fails.

## Purpose

- <One sentence: what this pipeline moves, and what decision or feature depends on it.>
- Owner: <name or role> — the person paged when it fails.
- Consumers: <who reads the destination — dashboards, reports, another service>.

## Source

- System: <e.g. production PostgreSQL, `<vendor>` API, object storage bucket>.
- Data: <tables / endpoints / files, and the fields taken from each>.
- Access: <how the pipeline connects — read-only credentials, API key scope>.
- Volume: <e.g. ~<n> rows a day, <n> MB>.

## Transforms

1. <Step: e.g. filter to rows where `<condition>` — why.>
2. <Step: e.g. join `<table>` to resolve `<field>` to `<field>`.>
3. <Step: e.g. normalise `<field>` — format, timezone, units.>
4. <Step: e.g. aggregate by `<dimension>` — what is summed or counted.>

- Rules that must never change silently: <e.g. the definition of "active user"> — changes go through review.
- Rows that fail a transform are: <quarantined to `<location>` with the reason, never dropped silently>.

## Destination

- System and table: `<system>.<table>` — schema owned by <who>.
- Load mode: <full refresh / incremental on `<watermark column>`>.
- Deduplication key: `<key>` — re-running a load creates no duplicates.
- Retention at destination: <how long rows live there>.

## Schedule

- Runs: <e.g. every hour at :05, daily at 02:00 UTC>.
- Expected duration: <e.g. under 10 minutes> — alert if it exceeds <n> minutes.
- Backfill: <how a missed window is re-run, and who may trigger it>.

## Failure handling

- On failure: <e.g. the run is marked failed, the owner is alerted, the previous good data stays in place>.
- Retries: <e.g. 3 attempts, 5 minutes apart> — then it stops and waits for a human.
- Partial loads: <never committed — the load is transactional, or staged then swapped>.
- Data quality checks: <e.g. row count within ±<n>% of yesterday; no nulls in `<key column>`> — a failed check fails the run.

## Monitoring

- Dashboard: <link> — shows last run, duration, rows loaded, rows quarantined.
- Alert: <where it goes, e.g. `#<channel>`> — on failure and on quality-check failure.
