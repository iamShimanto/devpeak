<!--
When to use: when a migration changes data, schema, or behaviour across services — one contract per migration, fixing the order, the rollback, and the proof it worked.
When not to use: do not use it for a single-table schema change inside one service; that is the migration template. This is for migrations with a blast radius.
-->

# Migration contract — <Migration name>

<One or two sentences: what is changing, why, and the date or window it runs in.>

## What changes

- <Change 1 — what moves, renames, or converts, and where it lives>
- <Change 2>

## Order of steps

1. <Step 1 — e.g. deploy the new code that reads both the old and new shape>
2. <Step 2 — e.g. backfill the data in batches of <N>>
3. <Step 3 — e.g. switch reads to the new shape>
4. <Step 4 — e.g. remove the old shape>

## Compatibility during the migration

<How the system keeps working mid-migration — e.g. both shapes are accepted, old clients still work, and the cutover point is named.>

## Rollback

<How to undo it at each step — what the rollback is, how long it takes, and the point of no return after which rollback is no longer possible.>

## Proof it worked

- [ ] <Check 1 — e.g. row counts match between old and new>
- [ ] <Check 2 — e.g. spot-check <N> records end to end>
- [ ] <Check 3 — e.g. error rate unchanged for <time> after cutover>

## Owners and window

- Owner: <name>
- Window: <date and time, with timezone>
- Communication: <who is told before, during, and after>
