---
name: restore-runbook
description: Restore a project's data from a backup — pick the copy, restore it to a safe place first, prove it, then cut over; use it when data is lost or corrupted and whenever a backup must be proven.
invoked-by: both
cost: medium
---

## Purpose

A restore is the moment the backup plan is proven true or false, and it is also the moment when a mistake can make the loss worse. Restore-runbook runs the restore in the safe order: pick the copy, restore it somewhere safe first, prove the data is the right data and it works, and only then cut over. A restore that writes over the live data before proving the copy is a restore that can destroy the only good copy left.

The runbook also records the clock. How long the restore took, what was lost between the copy and the failure, and what the cutover changed — so the next restore is faster and the team knows what a restore costs. A restore with no record is a restore nobody learns from.

## Inputs

- The backup copy to restore from, and where it lives.
- A safe place to restore to first — never the live data, not at first.
- The template in core/templates/backup-restore.md.

## Steps

1. Pick the copy from the backup plan: the newest copy that predates the loss, and confirm it is complete — its size, its time, and its checksum where one exists. A copy picked in a hurry is a copy that may be the wrong one.
2. Restore the copy to a safe place first — a scratch database, a scratch directory — never over the live data. The live data stays untouched until the copy is proven.
3. Prove the copy: the data is there, the counts match what the plan expects, the application can read it, and the newest record predates the loss. A copy that restores but holds the wrong data is a copy that has not been proven.
4. Cut over only after the proof: stop writes, move the proven copy into place, and restart the service. The cutover is one step, done once, with the service stopped — never a live merge of old and new data.
5. Verify after the cutover with the health-check and deploy-verification skills: the service answers, the data reads, and the newest records are the ones the copy held.
6. Record the restore: which copy, how long it took, what was lost between the copy and the failure, and what the cutover changed. The record is what makes the next restore faster.

## Outputs

- A restored copy, proven in a safe place before the cutover.
- A cutover done once, with writes stopped, and verified after.
- A record naming the copy, the time taken, and what was lost.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Restoring over the live data is faster." | Faster until the copy is wrong — then the live data is gone too; the safe place first is the rule that protects the only good copy. |
| "The copy's size looks right, that is proof enough." | Size is not proof; the data is read and counted, and the application reads it, before the cutover. |
| "Writes can stay on during the cutover." | Writes during a cutover mix old and new data in ways nobody can untangle; writes stop, the copy moves, then writes resume. |
| "The record can wait until after the incident." | After the incident the details are gone; the record is written while the times are still fresh. |

## Red flags

- The restore writes over live data before the copy is proven.
- The copy is picked without checking it is complete or the right one.
- The cutover happens with writes still running.
- No verification runs after the cutover.
- The restore is not recorded, so the next one starts from scratch.

## Golden run

- **Input:** a database lost to a bad migration, with daily backups, the newest copy from last night.
- **Expected output:** the copy restored to a scratch database, counts checked, the application reading it, a cutover with writes stopped, and a verified service after.
- **Pass criteria:** the copy was proven before the cutover, the cutover ran once with writes stopped, and the record names the copy, the time, and the loss window.
- **Cost:** medium — safe restore, proof, cutover, verification, record.
- **Context:** ~1180 tokens to load the full skill; ~47 tokens descriptions-first.

## Done means

- [ ] The copy was picked by time and completeness, not by hurry.
- [ ] The copy was restored to a safe place first, never over live data.
- [ ] The copy was proven: data present, counts matching, application reading it.
- [ ] The cutover ran once, with writes stopped.
- [ ] Health and deploy-verification ran after the cutover and passed.
- [ ] The restore is recorded with the copy, the time, and the loss window.
- [ ] The runbook came from the backup-restore template, and any change to the template is named.
