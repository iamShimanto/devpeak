---
name: instinct-review
description: Review the studio's proposed instincts — check the evidence, the scope and the guardrails — and record the user's approve, edit or reject decision; use it whenever pending instincts are waiting, or before a release.
invoked-by: user
cost: low
---

## Purpose

A proposed instinct is a rule waiting for a judge, and the judge is the
user — but the user should not have to do the checking alone. This skill
does the checking: is the evidence real, is the rule testable, is the
scope one tag, does it contradict an approved instinct, does it hide a
secret or a personal detail? Then it puts the verdict to the user, one
instinct at a time, and records exactly what they decide.

Approval is a user action. No agent approves its own instinct, and no
instinct is approved in bulk without being read. A bulk approval is a
rubber stamp, and a rubber-stamped rule is a rule nobody believes in.

## Inputs

- The pending instincts in `.devpeak/memory/instincts/pending/`, each
  with its rule, evidence, proposer, and date.
- The approved instincts, for contradiction checks.
- The instinct schema (`core/memory/instinct-schema.md`).
- The user's decision for each instinct: approve, edit, or reject — with
  a reason for a rejection.

## Steps

1. List every pending instinct with its rule and evidence. If there are
   none, say so and stop — an empty review is a pass, not a gap.
2. For each instinct, check in order: evidence cites a real correction;
   the rule is one testable sentence; the scope is one tag; it does not
   duplicate or contradict an approved instinct; it holds no secret or
   personal data.
3. Present each instinct with the check result: ready, needs an edit
   (say what), or should be rejected (say why). One instinct at a time —
   the user decides each one, not the batch.
4. Record the user's decision with `scripts/peak_memory.py approve
   --id <id>` or `reject --id <id> --reason "..."`. Approval moves the
   file to `approved/` with `decided-by: user` and today's date; rejection
   moves it to `rejected/` with the reason. An edit is applied to the file
   first, then the decision is recorded.
5. If the user approves an instinct that supersedes an old one, propose
   it with `scripts/peak_memory.py propose ... --supersedes <old-id>` (or
   set the field before approving): approving the new instinct moves the
   old one to `rejected/` with the reason "superseded by <id>" — the old
   rule stops being live the moment the new one is.
6. After the review, read back the approved folder and confirm the count
   matches the decisions: approved, rejected, and still pending, each in
   the right folder with the right status.

## Outputs

- Every reviewed instinct in its decided folder, with decider and date.
- A short summary to the user: approved (now live), rejected (with
  reasons), still pending.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Approve them all — they look fine." | An unread approval is a rule nobody checked; the first time it blocks a plan, nobody will remember why it exists. |
| "The agent proposed it, so the agent can approve it." | The proposer is not the judge. An agent approving its own instinct is the studio writing its own rules. |
| "Reject it silently — it was a bad idea." | A silently rejected instinct will be proposed again next week. Rejection is recorded with its reason, in the rejected folder. |
| "I'll review them at the end of the month." | Pending instincts pile up, and a plan built while the review waits is built without the rules it needs. |

## Red flags

- An instinct approved without its evidence being checked.
- A bulk approval with no per-instinct decision.
- An approved instinct that contradicts an older approved instinct.
- An instinct moved to `approved/` whose file still says
  `status: pending`.
- A rejection with no reason recorded.
- A secret or personal detail in the rule or the evidence.

## Golden run

- **Input:** two pending instincts — one with solid evidence ("deploys
  only via git pull", two sessions cited), one vague ("be careful with
  deploys", no evidence).
- **Expected output:** the first is approved into `approved/` with
  `decided-by: user` and today's date; the second is rejected into
  `rejected/` with the reason "not testable, no evidence"; the user is
  told both decisions.
- **Pass criteria:** each instinct got its own decision, the folders match
  the statuses, the rejection carries its reason, and nothing was
  bulk-approved.
- **Cost:** low — two files, two decisions, one summary.
- **Context:** ~1294 tokens to load the full skill; ~53 tokens descriptions-first.

## Done means

- [ ] Every pending instinct was checked against evidence, scope, and conflicts.
- [ ] Each instinct got its own decision: approve, edit, or reject.
- [ ] Approved files are in `approved/` with `status: approved`, decider, and date.
- [ ] Rejected files are in `rejected/` with the reason recorded.
- [ ] Superseded instincts were moved to `rejected/` with the superseding id.
- [ ] The folder counts match the decisions made.
- [ ] No instinct was approved by an agent, or in bulk without being read.
