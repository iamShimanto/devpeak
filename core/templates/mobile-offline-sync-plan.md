<!--
When to use: for the offline story — copy it, list the writes, name the conflict rule, and prove the drain.
When not to use: for an app that never writes offline; if nothing must work without a connection, the plan is one line saying so.
-->

# Offline sync plan — <app>

## Writes

| Write | Queue | Order |
| --- | --- | --- |
| <what the user writes> | <queue name> | <when it must run> |

## Conflict rule

| Record type | Rule | What the user sees |
| --- | --- | --- |
| <record> | <last write wins / server wins / user chooses> | <what is shown> |

## Queue

- Pending: <how the user sees what is waiting>
- Syncing: <how the user sees what is running>
- Failed: <how the user sees what failed, and the retry>

## Drain

- Trigger: <on reconnect / on open / manual pull>
- Order: <in the order the writes were made, once each>
- Failure: <a failed write stays queued with its error>

## Sync status

- Last synced: <where the user reads it>
- Pending count: <where the user reads it>
