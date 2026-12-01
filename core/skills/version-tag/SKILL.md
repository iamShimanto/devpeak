---
name: version-tag
description: Tag a release version the semantic way — the number, the reason, and the record that ties the tag to the change; use it with every release and whenever a version is cut.
invoked-by: both
cost: low
---

## Purpose

A version number is a promise, and a tag is the promise pinned to the code. Version-tag cuts the tag from what actually changed: a breaking change earns a major, a new feature a minor, a fix a patch — with one line of reasoning written down, so the next person can check the number instead of trusting it. A tag cut from feeling teaches users that the numbers mean nothing, and then they stop reading them.

The tag also ties the release together. It points at the exact commit, names the version the changelog carries, and is created only after the gates are green — review, tests, and the Shield gate — so the tag never points at code that was not ready. A tag created before the gates is a tag that has to be moved, and a moved tag is a tag nobody trusts.

## Inputs

- What changed since the last version, and whether it breaks, adds, or fixes.
- The commit the tag must point at.
- The changelog entry the tag must match — see the release skill.

## Steps

1. Decide the bump from what changed, not from what feels big: breaking means major, a new feature means minor, a fix means patch. Write the reasoning in one line.
2. Confirm the gates before cutting: the review is APPROVED, the tests pass, and the Shield gate is green. A tag cut on red gates points at code that was not ready.
3. Cut the tag from the exact commit, with the version number and the date. The tag message carries the one-line reasoning, so the tag explains itself.
4. Check the tag points where it should: the commit, the version in the changelog, and the version the build will carry must all agree. A mismatch is fixed before the release ships, not after.
5. Push the tag through the normal flow — the release skill's rollout note says how — and record the tag with the release: version, commit, date, and reasoning.
6. Never move a tag once it is pushed. A mistake in a pushed tag is fixed with a new version, not by moving the old one — a moved tag is a tag nobody can trust.

## Outputs

- A tag with a version, a commit, a date, and one line of reasoning.
- A gate check proving the tag was cut on green.
- A record tying the tag to the changelog entry and the release.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The bump is obvious, it does not need reasoning." | Obvious now is not obvious in a month; the one line is what lets the next person check the number. |
| "A patch that breaks a contract is still a patch if it is small." | Breaking is breaking, whatever its size; a breaking change earns a major, or the numbers stop meaning anything. |
| "The tag can be cut before the tests finish, to save time." | A tag cut on red gates points at code that was not ready; the gates come first, the tag second. |
| "Moving a pushed tag is fine, nobody noticed yet." | A moved tag is a tag nobody can trust; a mistake is fixed with a new version. |

## Red flags

- The bump has no written reasoning, or does not match what changed.
- The tag is cut before the gates are green.
- The tag, the changelog, and the build disagree on the version.
- A pushed tag is moved instead of superseded by a new version.
- The tag is not recorded with the release.

## Golden run

- **Input:** a change adding one user-visible feature and fixing one bug, on a green build, last version 0.2.1.
- **Expected output:** a tag for 0.3.0 on the exact commit, with the reasoning "a new feature with no breaking change", matching the changelog entry.
- **Pass criteria:** the bump matches the change, the gates were green before the cut, and the tag, changelog, and build agree on the version.
- **Cost:** low — bump decision, gate check, tag, record.
- **Context:** ~1108 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] The bump follows what changed: breaking, feature, or fix.
- [ ] The reasoning is written in one line on the tag.
- [ ] The review, the tests, and the Shield gate were green before the cut.
- [ ] The tag points at the exact commit.
- [ ] The tag, the changelog entry, and the build agree on the version.
- [ ] The tag is recorded with the release: version, commit, date, reasoning.
- [ ] No pushed tag was moved; a mistake would earn a new version.
