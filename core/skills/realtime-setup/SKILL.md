---
name: realtime-setup
description: Set up realtime updates for a project — channels, presence, and the scale limits — so clients see changes as they happen; use it when the spec calls for live updates.
invoked-by: model
cost: medium
---

## Purpose

Some changes cannot wait for a refresh: a loan approval, a payment landing, a status moving from pending to approved. This skill sets up realtime updates for a project in one run — the channels clients subscribe to, the presence that says who is watching, and the scale limits that keep the system alive when many clients watch at once. Clients see changes as they happen, and the server knows exactly who is listening and what each listener may see.

The distinction matters: websocket-api builds one websocket endpoint or channel — a single connection with its own messages. This skill is the whole realtime system around it: which channels exist, who may subscribe to each, how presence is tracked, how a change fans out to the right listeners, and what happens at the connection limit. One endpoint is a door; this skill builds the building behind it.

## Inputs

- The approved spec, with the events clients must see live and how fast "live" must be.
- The data model: the records whose changes are broadcast, and who may see each one.
- The project's authentication, so a subscription is checked the same way a route is.
- The realtime transport the project will use, and where it runs.
- The expected load: how many clients, how many channels, and how often events fire.
- The project's logging and monitoring, so dropped connections and missed events are visible.

## Steps

1. Read the spec for the live events. Note each event, what triggers it, who must receive it, and how fast it must arrive. If a delivery deadline is missing, stop and raise it — do not guess whether "live" means a second or a minute.
2. Define the channels in one place: each channel names one kind of change on one kind of record, such as loan status changes for one loan. A channel that broadcasts everything to everyone is a leak waiting to happen.
3. Write the subscribe check: a client may subscribe only to channels it is allowed to see, checked with the same permission rules as the routes. A borrower subscribes to their own loan's channel, and to no other borrower's.
4. Wire the publish path: the same step that changes a record publishes the event to its channel, with the record id and the new state — never a whole record the subscriber may not be allowed to read.
5. Add presence: track who is connected and which channels they watch, so the system can say who is online and clean up a connection that drops. Presence must expire on its own when a client disappears without saying goodbye.
6. Write the scale limits down: the maximum connections per server, the maximum channels per client, and the maximum events per second per channel. A limit that is not written down is a limit discovered by an outage.
7. Decide the failure behaviour: a dropped connection reconnects and resyncs from the current state, and a client that missed events while away gets the current state, not a replay of everything it missed. Log reconnects and missed-event resyncs.
8. Add the guards: a client that sends too many messages is throttled, and a message that fails validation is rejected without closing the connection for everyone else.
9. Write the tests: an approved loan reaches the officer watching that loan, a borrower watching their own loan sees the change, a borrower watching another's loan is refused at subscribe time, a dropped connection resyncs to the current state, and the per-client channel limit is enforced.
10. Run the tests, then the project's lint and type checks, on the new files. Hand the setup to code-review with the channel list, the subscribe rules, and the scale limits attached. Do not merge until the review verdict is in.

## Outputs

- A channel list, defined in one place, naming one kind of change per channel.
- A subscribe check that enforces the same permission rules as the routes.
- A publish path tied to the step that changes the record.
- Presence tracking with expiry for clients that disappear.
- Written scale limits: connections, channels per client, and events per second.
- A written failure behaviour: reconnect, resync to current state, and logging.
- Passing tests for delivery, subscribe refusal, resync, and the channel limit.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Clients can poll, realtime can come later | Polling every client every few seconds is the load realtime was meant to remove |
| A channel can broadcast to everyone, clients can filter | A client that receives another borrower's loan change has already received the leak |
| Presence can be skipped, connections clean themselves up | A dropped connection leaves a ghost watcher, and the count of "who is online" is wrong forever |
| Scale limits can be tuned after launch | The first traffic spike discovers the limit by taking the service down |
| A reconnect can replay everything the client missed | A client away for an hour gets an hour of events it no longer needs, instead of the current state |

## Red flags

- A channel broadcasts a change to clients who may not see that record.
- Subscribing is unchecked, or checked with weaker rules than the routes.
- A publish happens in a different step from the record change, so the two can disagree.
- Presence never expires, or a dropped connection is never cleaned up.
- No scale limit is written down for connections, channels, or events per second.
- Realtime was added without a test for subscribe refusal or for resync after a drop.

## Golden run

- **Input:** the loans API spec asks for live loan status: when an officer approves a loan, the borrower watching that loan sees the status change within a second; a borrower may watch only their own loans.
- **Expected output:** a loan-status channel per loan, a subscribe check that refuses other borrowers, a publish step tied to the approval, presence tracking, written scale limits, reconnect with resync to the current state, and tests covering delivery, refusal, and resync.
- **Pass criteria:** every test passes, lint and type checks pass, approving a loan reaches the watching borrower within a second, a borrower subscribing to another's loan is refused, and a dropped connection resyncs to the current approved state.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1852 tokens to load the full skill; ~41 tokens descriptions-first.

## Done means

- [ ] The channels are defined in one place, one kind of change per channel.
- [ ] The subscribe check enforces the same permission rules as the routes.
- [ ] The publish step runs in the same step as the record change.
- [ ] Published events carry the record id and new state, never a whole unreadable record.
- [ ] Presence is tracked and expires on its own when a client disappears.
- [ ] Scale limits for connections, channels per client, and events per second are written down.
- [ ] A dropped connection reconnects and resyncs to the current state.
- [ ] Tests cover delivery, subscribe refusal, resync, and the channel limit, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] The setup has been handed to code-review and not merged before its verdict.
