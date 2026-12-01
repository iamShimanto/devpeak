---
name: demo-prototype
description: Demo a prototype to stakeholders — the script, what is shown and what is explicitly not promised — and leave a record of the decisions and open questions; use it when a prototype is ready to be shown to people who did not build it.
invoked-by: model
cost: medium
---

## Purpose

A demo is the moment a prototype meets people who did not
build it, and what they take away decides what happens next.
This skill plans the demo: the script, the order, what is
shown, and — stated out loud — what is explicitly not promised.
A demo that never says what is fake is a demo that sells a
fake as finished.

The demo ends with a record: the decisions made in the room
and the open questions left behind. A demo with no record is
a conversation nobody can act on.

## Inputs

- The prototype, running, and the question it was built to
  answer.
- The audience: who is watching, and what decision they need
  to make.
- The list of what is stubbed, faked, or unfinished — the
  things the demo must not present as real.

## Steps

1. Write the script: the question first, then the flow in the
   order a user would meet it, then the verdict the demo is
   asking for. A demo with no question is a tour.
2. Name what is shown and what is explicitly not promised:
   stubbed data, unwired buttons, flows that end mid-way.
   Say each one out loud in the demo, before anyone asks.
3. Rehearse the demo end to end on the real prototype, with
   the real data. A demo rehearsed on slides is a demo that
   breaks in the room.
4. Run the demo to the script, and stop at the decision points
   to ask for the decision. A demo that runs past its decision
   points is a demo that leaves with applause and no answer.
5. Write the record the same day: decisions made, open
   questions with owners, and what was explicitly not promised.
   Send it to everyone who watched.

## Outputs

- The demo script: question, flow, decision points, and the
  not-promised list.
- The demo record: decisions, open questions with owners, and
  the not-promised list as stated.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We will just walk through it live." | A walkthrough with no script is a demo that shows whatever the presenter remembers, in whatever order. |
| "They will know what is fake." | Stakeholders do not know what is fake unless it is said out loud; silence reads as finished. |
| "The demo went well, no record needed." | A good demo with no record is a good feeling that evaporates; the record is what the team builds from. |
| "We can promise that part, it is almost done." | Almost done is not done; a promise made in a demo becomes a deadline the team never agreed to. |

## Red flags

- A demo with no question and no decision it is asking for.
- A stubbed flow shown without saying it is stubbed.
- A demo that ends with applause and no decision recorded.
- A record written days later, from memory, by one person.

## Golden run

- **Input:** the loans list prototype is demoed to
  stakeholders; the question is whether the list layout helps
  users compare loans; the stub data and the unwired apply
  button are on the not-promised list.
- **Expected output:** a script that opens with the question,
  walks the list flow, states the stub and the unwired button
  out loud, and a same-day record with two decisions and one
  open question with an owner.
- **Pass criteria:** the script names the question and the
  decision points; the not-promised list is stated in the demo;
  the record lists decisions and open questions with owners.
- **Cost:** medium — one script, one rehearsal, one record.
- **Context:** ~1028 tokens to load the full skill; ~57 tokens descriptions-first.

## Done means

- [ ] The script opens with the question and names its decision points.
- [ ] Every stubbed or unfinished part is on the not-promised list and stated out loud.
- [ ] The demo was rehearsed end to end on the real prototype.
- [ ] The demo stopped at its decision points and asked for decisions.
- [ ] The record was written the same day and sent to everyone who watched.
