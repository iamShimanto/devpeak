<!--
When to use: every time the migration skill writes a database schema change — copy this scaffold and replace <Migration> with the real name.
When not to use: for designing the data model (use the schema-design skill first); for a change that has not been reviewed as a design.
-->

# Migration scaffold: <Migration>

This is a scaffold, not working code. Replace every `<Migration>` placeholder with the migration's real name, fill in each TODO, and delete the guidance notes as you go. The migration skill walks through these layers in order: forward change, re-runnability, rollback note, copy test, verification.

> Note: a migration moves forward only. Test it on a copy of the data before it ever touches the real tables, and write the rollback note before the migration runs, not after.

## Layout

```
migrations/
  <timestamp>_<migration>.sql   # the forward change — one change only
  <timestamp>_<migration>.md    # notes — rollback, re-runnability, verification
```

## Forward change — <timestamp>_<migration>.sql

```sql
-- TODO: the forward change for <Migration>.
-- - One change only: one table, one column, one index,
--   or one coherent group that cannot be split.
-- - Small, reviewable statements, in the order they must run.
-- - Name the change after what it does, not after the ticket number.
-- - Never build SQL by concatenating user input; migrations contain
--   fixed statements only.
```

## Re-runnability

```md
<!-- TODO: state whether this migration is safe to run twice. -->
<!-- - If it is re-runnable, say what guard makes the second run safe. -->
<!-- - If any part cannot be made re-runnable, name the part and say why. -->
<!-- - Record the result of running it twice on the copy. -->
```

## Rollback note — <timestamp>_<migration>.md

```md
<!-- TODO: write the rollback before the migration runs. -->
<!-- - How to undo this change: the statements, or the manual steps. -->
<!-- - Whether the undo is automatic or manual. -->
<!-- - What data would be lost by rolling back — say so plainly if any. -->
<!-- - Record the result of running the rollback on the copy. -->
```

## Verification steps

```md
<!-- TODO: what to check after this migration runs on the real database. -->
<!-- - The schema check: what the table, column, or index must look like after. -->
<!-- - The data check: a sample query and what it must return. -->
<!-- - What a failure looks like, and which rollback step to follow. -->
<!-- - Record the outcome of the real run here after it happens. -->
```
