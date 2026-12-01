---
name: context-retrieve
description: Retrieve filed exploration output on demand — find the one filed item a later step asks for, load only that item, never the whole filing cabinet; use it whenever a run needs something the pack filed away.
invoked-by: model
cost: low
---

## Purpose

Filing exploration output is only half the system. The other half
is getting it back: when a later step needs the search results the
pack filed, or the draft the pack superseded, this skill finds that
one item and loads only that item. The whole filing cabinet is never
loaded at once — that would undo the pack.

Retrieval is exact: one named item, from the pack's Filed list or
the `filed/` directory, read in full and handed to the step that
asked for it. A step that asks for "the research" gets a question
back — which item, by name — because "the research" is not an item.

## Inputs

- The pack, and the item asked for, by name.
- The filed directory (`.devpeak/context/filed/`).
- `scripts/peak_context.py` — `retrieve` reads the filed item.

## Steps

1. Ask which item, by name, from the pack's Filed list. If the step
   cannot name the item, it does not need retrieval yet — it needs
   to say what it is looking for.
2. Find the item in `filed/`. If it is not there, say so plainly:
   "filed, but not found" is an answer, and the pack's Filed list
   is corrected in the same conversation.
3. Load only that item, with `peak_context.py retrieve <pack-id>
   <name>`. Read it in full — a half-read filed item is a
   half-remembered fact.
4. Hand the item to the step that asked for it, with its source
   (the filed path and the date it was filed). A retrieved item
   without its source is a fact nobody can re-check.
5. If the step now needs the item pinned — it turns out to be
   load-bearing after all — hand it to context-pin, who decides.
   Retrieval does not pin on its own.
6. Record the retrieval in the run's record, so the metrics show
   what was retrieved and when. A retrieval nobody records is a
   retrieval the next prune cannot judge.

## Outputs

- The retrieved item, in full, with its filed path and date.
- The correction, where the Filed list named an item that was not
  on disk.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "I will load the whole filed directory, just in case." | Just in case is how a pack becomes the whole project again. One item at a time. |
| "The item is probably this one." | Probably is not a name. The step names the item or it does not need it yet. |
| "The filed item is old, I will just re-do the work." | Re-doing filed work is the waste filing exists to prevent. Retrieve it first. |
| "Retrieval does not need recording." | A retrieval nobody records is a retrieval the next prune cannot judge. Record it. |

## Red flags

- The whole filed directory loaded at once.
- An item retrieved without being named first.
- A retrieved item handed over without its source.
- A Filed list naming an item that is not on disk, left uncorrected.
- A retrieval that silently pins the item.

## Golden run

- **Input:** the loans run needs the BullMQ retry search results
  the pack filed two sessions ago, by name.
- **Expected output:** the item found in `filed/` by its name,
  read in full, handed to the run with its filed path and date;
  the run uses the retry options from it; the retrieval is
  recorded.
- **Pass criteria:** item named first, found by name, read in
  full, handed over with source and date, retrieval recorded, no
  other filed item loaded.
- **Cost:** low — one item found, one item read.
- **Context:** ~990 tokens to load the full skill; ~51 tokens descriptions-first.

## Done means

- [ ] The item was named before it was retrieved.
- [ ] Only that item was loaded — never the whole filed directory.
- [ ] The item was handed over with its filed path and date.
- [ ] A missing filed item was reported and the Filed list corrected.
- [ ] The retrieval is recorded.
