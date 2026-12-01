# Documentation

Docs are part of the product. A feature without docs is a feature only its author can use, and docs that lie are worse than no docs at all.

## The README stays true

- The README describes what the project actually does today: how to run it, how to test it, and where the main pieces live. If the project changes, the README changes.
- Why: the README is the first thing a new person reads. A README that describes last year's project sends them down a path that no longer exists.
- Setup instructions are tested on a clean machine. Instructions that only work on the author's laptop are not instructions.

## Docs change with code

- When code changes, its docs change in the same change: the README, the comments, the examples, and any guide that describes the behaviour.
- Why: a doc updated "later" is a doc updated never. By the time someone remembers, the details are gone.
- If a change makes a doc wrong and nobody updates it, the change is not done. The reviewer checks the docs, not only the code.

## Examples that run, no dead links

- Every code example in the docs actually runs. Examples are tested, or they are copied from tested code — never written from memory and left unchecked.
- Why: a broken example wastes the reader's time and teaches them the wrong thing. It also tells them the docs cannot be trusted, so they stop reading them.
- No dead links. A link that leads nowhere is a promise the docs did not keep. Check links when docs change, and fix or remove the ones that break.
- Write docs in plain words, for the reader who is new. Jargon without explanation is a wall, not a shortcut.
