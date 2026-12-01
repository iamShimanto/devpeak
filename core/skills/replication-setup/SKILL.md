---
name: replication-setup
description: Set up read replicas and replication for one database — what replicates, read routing, lag, and failover on PostgreSQL; use it when read load outgrows the primary or reads need to survive a primary failure.
invoked-by: both
cost: medium
---

## Purpose

One database doing every read and every write is a database that slows down under read load and stops entirely when the primary fails. Replication gives it a live copy: a replica that takes the reads, and a standby that can take over. This skill sets up replication for exactly one database — what replicates, how reads are routed, how much lag is allowed, and what happens when the primary fails.

Replication is not a backup, and the setup says so plainly. A replica copies the primary's mistakes instantly — a bad delete replicates as fast as a good one — so it protects against a dead primary, not against lost data. The setup names that limit, the lag budget, and the failover steps, and proves the failover by rehearsing it, because a failover that has never been rehearsed is a hope, not a plan.

The neighbours draw the boundary of this skill. backup-plan is a point-in-time copy for restore; replication is a live copy for reads and availability, and a replica never replaces a backup. connection-pool reuses connections; replication adds read endpoints, and the pool must know which endpoint is a read and which is a write. disaster-recovery brings the service back; replication keeps the service up, and the two plans are rehearsed separately.

## Inputs

- The database, its size, and its read-versus-write load.
- The read queries that should move to replicas, and the ones that must stay on the primary.
- The lag budget: how stale a read may be, in seconds.
- The failover rule: who decides, and what "primary is down" means.

## Steps

1. Decide what replicates: the whole database is the usual answer; a filtered subset needs a named reason, because a replica missing a table will fail the read that needs it. Write the list down.
2. Set up the replica from a base backup of the primary, then start streaming replication and confirm the replica is catching up — `pg_stat_replication` on the primary shows the connection, and the replica's replay lag is a number, not a feeling.
3. Measure the lag under real load and set the budget: reads that may be up to 5 seconds stale go to the replica; reads that must be fresh stay on the primary. A lag budget nobody measured is a budget nobody can keep.
4. Route the reads: the application or the pool sends replica-safe reads to the replica and all writes — plus reads that must see the just-written row — to the primary. A read that follows its own write must never go to the replica, or the user will see their own change vanish.
5. Decide the failover: who promotes the replica, how the application is pointed at it, and what counts as "primary is down" — one failed health check is not enough, and the rule says how many. Write the steps down before they are needed, in the order they run.
6. Rehearse the failover on a copy: stop the primary, promote the replica, point the application at it, and confirm reads and writes work. Record how long it took. A failover rehearsed once a quarter is a plan; a failover never rehearsed is a guess.
7. Set the monitoring: replication lag, replica connection state, and replication errors, each with an alert. A replica that silently stopped replicating is a read endpoint serving yesterday's data.
8. Write the setup down: what replicates, the routing rule, the lag budget, the failover steps with their rehearsed time, and the monitoring. Hand it to the data lead with the rehearsal result attached.

## Outputs

- The replication setup: what replicates, the replica endpoints, the routing rule, the lag budget.
- The failover steps, with the rehearsed time recorded.
- Monitoring and alerts for lag, connection state, and replication errors.
- A handoff to the data lead, with the rehearsal result attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The replica is the backup, one copy is enough | A replica copies a bad delete instantly; it protects against a dead primary, not against lost data — the backup is a separate copy |
| Reads can all go to the replica, lag does not matter | A read that follows its own write must see the write — on the replica it sees yesterday, and the user sees their change vanish |
| Failover can be worked out when the primary dies | A failover worked out during the outage is a failover done under pressure with no rehearsal — the steps are written and rehearsed before |
| Lag will stay low, it does not need monitoring | Lag grows silently under load, and a replica serving stale data looks exactly like a working one until a user notices |

## Red flags

- The replica is named as the backup, or the backup plan was dropped because replication exists.
- Reads that must see a just-written row are routed to the replica.
- The lag budget is unstated, or was never measured under real load.
- The failover steps are unwritten, or were never rehearsed.
- One failed health check is enough to trigger a promotion.
- Replication lag has no alert, so a stalled replica serves stale data silently.

## Golden run

- **Input:** the lending database holds 1.4 million loans; the loan-list page runs 9,000 reads a day against the primary, and the primary failed once last quarter for 40 minutes.
- **Expected output:** a streaming replica set up from a base backup, list reads routed to the replica with a 5-second lag budget, writes and read-after-write staying on the primary, failover steps rehearsed in 6 minutes, and lag alerts set at 10 seconds.
- **Pass criteria:** the replica replays within the 5-second budget under load, a read after a write returns the new row, the rehearsed failover restores reads and writes in 6 minutes, and lag alerts fire in the test.
- **Cost:** medium — a replica to build, a failover to rehearse, and monitoring to set.
- **Context:** ~1675 tokens to load the full skill; ~51 tokens descriptions-first.

## Done means

- [ ] What replicates is written down, with a reason for any filtered subset.
- [ ] The replica is streaming from the primary and its replay lag is a measured number.
- [ ] The lag budget is set, and reads are routed by whether they may be stale.
- [ ] Reads that follow their own write stay on the primary.
- [ ] The failover steps are written, with who decides and what counts as down.
- [ ] The failover was rehearsed and its time recorded.
- [ ] Lag, connection state, and replication errors all have alerts.
- [ ] The setup was handed to the data lead with the rehearsal result attached.
