<!--
When to use: for one project's data — copy it, fill in the plan and the restore steps together, and rehearse the restore on a schedule.
When not to use: as a plan with no restore proof; a backup that has never been restored is a backup assumed to work.
-->

# Backup and restore — <project>

## Backup plan

| Data | Copy | Schedule | Lives | Kept for |
| --- | --- | --- | --- | --- |
| <database> | <full copy> | <e.g. daily at 02:00> | <separate store> | <e.g. 30 days> |
| <uploaded files> | <copy> | <e.g. daily at 02:00> | <separate store> | <e.g. 30 days> |

- **Owner:** <name>
- **Schedule runs:** <automatically, without anyone remembering>

## Restore steps (in order)

1. **Pick the copy:** the newest copy that predates the loss; confirm it is complete — size, time, and checksum where one exists.
2. **Restore to a safe place first:** a scratch database, a scratch directory — never over the live data.
3. **Prove the copy:** the data is there, the counts match, the application can read it.
4. **Cut over:** stop writes, move the proven copy into place, restart the service.
5. **Verify:** health-check and deploy-verification green.

## Last restore proof

- **Date:** <date>
- **Copy used:** <which copy>
- **Time taken:** <minutes>
- **What was lost:** <window between the copy and the failure, or none>

