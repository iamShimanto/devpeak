---
name: tutorial-writer
description: Write one tutorial — the goal, the prerequisites, the steps in order, and the finished result — so a reader ends with something working; use it when a feature or a workflow needs teaching.
invoked-by: model
cost: medium
---

## Purpose

A tutorial is a promise: follow these steps, and you will end with
something working. It differs from a guide — a guide explains, a
tutorial builds — and it is judged by one test: does the reader
finish with the promised result? A tutorial that ends in an error
the reader cannot fix is a broken promise, and it teaches the
reader not to trust the next one.

This skill writes one tutorial using the tutorial template
(`core/templates/tutorial.md`), and proves it by following it
from a clean state.

## Inputs

- The goal: what the reader will have built when they finish.
- The prerequisites: what they must have first, and how to check
  they have it.
- The tutorial template (`core/templates/tutorial.md`).
- A clean state to follow the tutorial from.

## Steps

1. State the goal in one sentence, and name the finished result
   the reader will have — a running app, a working integration,
   a deployed page.
2. List the prerequisites, each with a check the reader can run
   to confirm they have it.
3. Write the steps in order, each one an action with the result
   the reader should see. A step without an expected result is a
   step the reader cannot verify.
4. Follow the tutorial from a clean state, exactly as written.
   Fix every place where the result differs from what the step
   promises.
5. End with the finished result and what to do next — the one
   change the reader can make on their own to prove they
   understood it.

## Outputs

- The tutorial, proved from a clean state.
- The list of steps fixed during the proof run.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "It worked on my machine." | The reader's machine is clean. The tutorial is proved from clean, or it is not proved. |
| "The reader can fill the gaps." | Filling gaps is the author's job. The reader's job is to follow. |
| "Prerequisites are obvious." | Obvious prerequisites are the ones the reader is missing, silently, at step three. |
| "The result speaks for itself." | The result speaks only if the reader reaches it. The steps are what get them there. |

## Red flags

- A step with no expected result.
- A prerequisite with no check.
- A tutorial never followed from a clean state.
- An ending with no finished result to show for it.

## Golden run

- **Input:** a tutorial for adding search to the loans API:
  goal, prerequisites (a running loans service), steps, and the
  finished search endpoint.
- **Expected output:** the tutorial's steps were followed from a
  clean checkout, the search endpoint works, and the ending names
  the next change the reader can make.
- **Pass criteria:** followed from clean without stopping; every
  step has its expected result; the finished result exists.
- **Cost:** medium — one tutorial, one clean-state proof run.
- **Context:** ~840 tokens to load the full skill; ~47 tokens descriptions-first.

## Done means

- [ ] The goal and the finished result are stated up front.
- [ ] Every prerequisite has a check.
- [ ] Every step has its expected result.
- [ ] The tutorial was followed from a clean state without stopping.
