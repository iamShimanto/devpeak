---
name: supply-chain-sign
description: "Sign and verify the shipped content: write the hash manifest over every skill file and every example file, and verify the tree against it before a release; use it when a release is cut and whenever content changes."
invoked-by: both
cost: low
---

## Purpose

Supply-chain-sign proves the shipped content is the reviewed content.
`sign` writes a hash manifest — one SHA-256 per shipped skill file
and per example file — and `verify` re-hashes the tree and fails on
any file that is missing, changed, or extra. A release is cut only
when verify passes. The manifest is the last gate before the tag:
the review passed on these files, and these files are the ones
shipping.

The manifest is an integrity manifest, not a cryptographic signature
with a private key. No key is held, and no signature is verified
against one. The record says so, and the supply-chain-record
template is where real signing is named if the project adopts it.

## Inputs

- The skill files: every `core/skills/*/SKILL.md`.
- The example files: everything under `examples/`, except generated
  `SECURITY-REVIEW.md` reports (they change when a review runs).
- The manifest: `core/shield/SIGNATURES.json`.

## Steps

1. Run the review first (`peak_security.py review-all`). Signing
   content the review has not passed signs an unreviewed tree.
2. Write the manifest: `python3 scripts/peak_security.py sign`.
   Read the count it prints and check it against the skill and
   example counts — a count that drops means files went missing.
3. Verify it in the same step: `python3 scripts/peak_security.py
   verify`. A verify that is never run is a manifest nobody checked.
4. If verify fails, fix the cause — restore the changed file, or
   re-run the review for the affected example and re-sign. Never
   edit the manifest by hand to make verify pass.
5. File the supply-chain-record template with the release: manifest
   file, file count, verify output.
6. Re-sign on every change to a skill or an example, and verify
   again before the tag. A manifest from last week describes last
   week's tree.

## Outputs

- `core/shield/SIGNATURES.json`: the hash manifest.
- A verify result: PASS with the file count, or FAIL naming the
  missing, changed, or extra file.
- A supply-chain-record for the release.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The files have not changed since the review." | The manifest is the proof of that claim. Without it, "not changed" is a guess. |
| "Verify failed on one file — just re-sign." | Re-signing over a change blesses the change without review. Find the change first, review it, then re-sign. |
| "The manifest is only hashes, not a real signature." | Correct — and the record says so. Hashes prove the tree is unchanged; they do not prove who built it. That is the documented limit, not a hidden one. |
| "We will sign at release time, later." | Later means after the tag. The gate is before the tag, or it is not a gate. |

## Red flags

- A release cut without a verify run.
- A verify FAIL answered by editing the manifest.
- A file count that drops between sign runs with no explanation.
- A new skill or example shipped without re-signing.
- A manifest that claims a signature it does not have.

## Golden run

- **Input:** a tree with two skill files and one example, signed;
  then one skill file changed by one line.
- **Expected output:** sign writes the manifest with three files;
  verify passes on the signed tree; after the change, verify fails
  naming the changed file; re-signing after review passes again.
- **Pass criteria:** sign counts every covered file; verify passes
  on an unchanged tree and names the exact file on a changed one;
  the record states the manifest is hashes, not a key signature.
- **Cost:** low — a hash walk over the skills and examples.
- **Context:** ~1075 tokens to load the full skill; ~53 tokens descriptions-first.

## Done means

- [ ] The review passed before signing.
- [ ] The manifest was written with `sign`, and its count checked.
- [ ] `verify` ran and passed in the same step.
- [ ] A verify FAIL was fixed at its cause, never by editing the manifest.
- [ ] The supply-chain-record is filed with the release.
- [ ] The manifest was re-signed after the last content change.
