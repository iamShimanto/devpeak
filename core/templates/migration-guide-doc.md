<!--
When to use: when users or operators must move from an old version, system, or provider to a new one, with a way back if it fails.
When not to use: do not use it for a single database schema change (use migration.md), or for a deploy of the same version (use deploy-checklist.md).
-->

# Migration Guide: <Old version or system> → <New version or system>

How to move from <old> to <new>, what breaks, and how to roll back if the move fails.

## Who this is for

- <Who must follow this guide, and who can skip it.>
- <Versions affected: from <version> to <version>.>

## Before you start

- <Backup: exactly what to back up, and how to prove the backup is good.>
- <Downtime: whether the move needs downtime, and how long to expect.>
- <Checklist: the preconditions to verify before step 1, e.g. version, disk space, permissions.>

## Breaking changes

| Change | Who it affects | What to do instead |
| ------ | -------------- | ------------------ |
| <What changed.> | <Who breaks if they ignore it.> | <The replacement behaviour or call.> |
| <What was removed.> | <Who breaks if they ignore it.> | <The replacement, or "no replacement".> |

## Migration steps

1. <Step 1: the first action, in order, with the exact command.>
2. <Step 2: the data or config move, and how to verify it landed.>
3. <Step 3: the cutover — when the new version starts serving traffic.>
4. <Step 4: the verification — the checks that prove the new version works.>

## Verify the move

- <Check 1: the smoke test or query that proves the new version is live.>
- <Check 2: the data check that proves nothing was lost — counts, spot checks, or a checksum.>

## Rollback

- <When to roll back: the signal that means "stop and go back", not "keep fixing forward".>
- <Rollback steps: the exact commands, in order, to return to <old>.>
- <What rollback does not undo: data written after cutover, and how to handle it.>

## After the migration

- <Cleanup: old data, old config, or old credentials to remove, and when it is safe to remove them.>
- <Where to report problems found during the move.>
