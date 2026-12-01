# Peak Memory — how the studio learns

Peak Memory is the studio's memory, kept as plain files in the user's own
project — never a hosted backend, never a hidden store. The format lives
in `core/memory/FORMAT.md` and the instinct schema in
`core/memory/instinct-schema.md`; this page is the human guide to using it.

## The four layers

| Layer | What it holds | Where it lives |
| --- | --- | --- |
| Session memory | End-of-session summary: goal, decisions, files changed, tests, open risks | `.devpeak/memory/sessions/YYYY-MM-DD-<slug>.md` |
| Project memory | Durable facts: stack choices, conventions, past incidents | `.devpeak/memory/facts.md` |
| Instincts | Small, reviewable behaviour rules learned from corrections | `.devpeak/memory/instincts/<pending\|approved\|rejected>/` |
| Memory search | Ranked answers to "what do we already know about this?" | `scripts/peak_memory.py search` |

## A day with Peak Memory

**Starting work — `/recall` first.** Before planning, the studio searches
memory: live instincts that constrain the plan, facts that govern it, past
incidents that rhyme with it. Each hit cites its file and line. A plan
that would break an approved instinct says so out loud and waits for your
word.

**Deciding something — `/remember`.** A decision, a convention, a lesson:
one fact, with its reason and date, into `facts.md`. A fact without a
reason is a rumour — the next reader cannot tell why it stands.

**Ending the session — `/summary`.** The goal and whether it was reached,
the decisions with reasons, the files changed, the tests run, the open
risks with owners. Written from the session log, never from recall. If
work is unfinished, `/handover` adds the pick-up note: where it stopped,
and the first next step, precise enough to start on.

**The same correction twice — `/instincts`.** The correction becomes a
proposed instinct in `pending/`: one testable sentence, with its evidence.
Nothing changes until you approve it. Approve, edit, or reject — each
decision is recorded with your name and today's date. An approved instinct
is a live rule; a rejected one is kept with its reason, so it is never
proposed again.

**Once a month — prune.** Projects change, and instincts go stale. The
instinct-prune skill reviews the approved folder and proposes removals —
stale evidence, a changed project, a duplicate — one decision at a time,
yours.

## The approval rule

Nothing becomes an instinct without a recorded user approval. Proposing is
the studio's job; deciding is yours. No agent approves its own instinct,
and no instinct is approved in bulk without being read. The script
enforces it: `propose` only ever writes to `pending/`, and `approve` is
the only path to `approved/`.

## Guardrails

- **No secrets, ever.** No credentials, passwords, API keys, or tokens in
  any memory file. Two gates enforce it: the hook
  (`core/hooks/studio-check.py`, check 24) blocks a write that puts a
  secret in a memory file, and `scripts/peak_memory.py` refuses it too —
  without ever printing the value back.
- **No personal data.** No names of other people beyond what the work
  needs, no addresses, phone numbers, health or financial details. If a
  secret or personal detail appears in a conversation, it stays in that
  conversation.
- **Readable files, on your machine.** Every instinct is a file you can
  open, edit, or delete. Memory never leaves your machine: it is not sent
  to any service, shared with any third party, or used to train any model.
- **Wrong memory is fixed or deleted in the same conversation it is
  found.** A wrong memory that stays is a wrong decision made again later.

## The script

```bash
python3 scripts/peak_memory.py init                                   # create .devpeak/memory/
python3 scripts/peak_memory.py fact --fact "..." --reason "..."        # one durable fact
python3 scripts/peak_memory.py session --goal "..." --decisions "..." --files "..." --tests "..." --risks "..."
python3 scripts/peak_memory.py propose --rule "..." --evidence "..." --applies-to deploy
python3 scripts/peak_memory.py approve --id inst-20261201-001         # user only
python3 scripts/peak_memory.py reject --id inst-20261201-002 --reason "..."
python3 scripts/peak_memory.py prune --id inst-20261201-001 --reason "stack no longer in use"  # remove a live rule, with record
python3 scripts/peak_memory.py search deploy git                       # ranked hits, pending never shown as rules
python3 scripts/peak_memory.py self-test                               # end-to-end check in a temp dir
```

## What Peak Memory does not do

- It does not pack context for a run — that is the Context Engine
  (Phase 8), with the context-pack and context-prune skills.
- It does not research — that is the Research system (Phase 8).
- It does not sync memory anywhere. There is no team sync in v1: your
  memory is yours, on your machine.
