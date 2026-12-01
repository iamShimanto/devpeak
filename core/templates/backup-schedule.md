<!--
When to use: when one dataset needs a backup schedule — how often it is copied, how long copies are kept, and when the restore is tested.
When not to use: do not use it for a dataset nobody would miss, and never write a schedule nobody has agreed to run.
-->

# Backup schedule: <Dataset name>

This schedule defines the backups for <dataset>: how often they run, where they live, how long they are kept, and when the restore is proven.

## Dataset

- What it is: <e.g. the production PostgreSQL database for `<project>`>.
- Size: <e.g. ~<n> GB, growing <n> GB a month>.
- Owner: <name or role> — the person who owns the restore.
- Recovery targets: RPO <e.g. 1 hour — at most one hour of data may be lost>, RTO <e.g. 4 hours — service is back within four hours>.

## Schedule

| Backup | Frequency | Method |
| ------ | --------- | ------ |
| Full | <e.g. daily at 02:00 UTC> | <e.g. pg_dump / snapshot> |
| Incremental | <e.g. hourly WAL archiving> | <e.g. continuous WAL shipping> |
| Off-site copy | <e.g. daily at 03:00 UTC> | <e.g. copied to a second region> |

- Backups run automatically: <job or service name> — nobody runs them by hand.
- A missed backup alerts: <where, e.g. `#<channel>`> within <n> minutes.

## Storage

- Primary location: <e.g. object storage bucket `<bucket>`, path `<prefix>`>.
- Off-site location: <e.g. second region / second provider>.
- Encryption: <at rest, and in transit — keys held by <who>>.
- Access: <only the owner role may read backups; access is logged>.

## Retention

| Copy | Kept for |
| ---- | -------- |
| Hourly incrementals | <e.g. 7 days> |
| Daily full | <e.g. 30 days> |
| Weekly full | <e.g. 12 weeks> |
| Monthly full | <e.g. 12 months> |

- Expired copies are deleted automatically by <the lifecycle rule>; deletion is logged.
- Retention follows the data-retention policy for this dataset — if the two disagree, this schedule is updated.

## Restore test

- Next restore test: <date> — restore to a scratch environment, never over production.
- Test steps: <pick the latest full backup, restore it, run the health check, confirm row counts>.
- Last test: <date> — result: <pass / fail, and what was fixed>.
- A restore test that fails is treated as an incident, not a note.

## Failure handling

- If a backup fails: <alert the owner, retry once, then escalate>.
- If a backup is corrupt: <fall back to the previous good copy and say so in the incident log>.
