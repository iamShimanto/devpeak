---
name: source-verify
description: Verify one claim against its source — find the source, check the claim matches it word for word where it matters, and mark the claim verified or unverified; use it whenever a spec, a doc, or a plan states something the studio did not check.
invoked-by: model
cost: low
---

## Purpose

A claim in a spec is a promise the build will rely on. This skill
checks one promise against its source: it finds the source, reads
the exact passage, and says whether the claim matches — verified, or
unverified with the mismatch named. A claim that cannot be traced to
a source is not a claim the spec may carry; it is a note that more
research is needed.

Verification is literal where it matters: a default, a limit, a
status code, a version number. Paraphrase is fine for prose; it is
not fine for numbers. Where the source is silent, the skill records
the silence as a gap instead of upgrading the claim to verified.

## Inputs

- One claim, written down exactly as the spec or plan states it.
- The source it should trace to: a docs URL, a release note, a
  spec section, a test result.
- The source-verify-report template
  (`core/templates/source-verify-report.md`).

## Steps

1. Write the claim down exactly as stated, with where it was stated.
   A claim that shifts wording between the check and the report was
   never really checked.
2. Find the source. The official docs first; the project's release
   notes second; a test result the studio ran itself third. A blog
   post is not a source for a claim about how an API behaves.
3. Read the exact passage. For numbers — defaults, limits, status
   codes, versions — compare character for character.
4. Mark the claim verified or unverified. Unverified names the
   mismatch: what the claim says, what the source says, and which
   one the spec must change to match.
5. If the source is silent on the claim, mark it unverified and hand
   the gap to the docs-gap skill. Silence is not agreement.
6. Write the report: claim, source, verdict, and the passage quoted
   short enough to re-check in one read.

## Outputs

- The source-verify report: claim, source, verified or unverified,
  the quoted passage.
- The mismatch, named, for every unverified claim.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The claim sounds right." | Sounding right is how wrong defaults ship. The source is the check. |
| "I read that page last week." | Last week's read is not this week's verification. The passage is quoted or it was not checked. |
| "The source is close enough." | Close enough on a status code is a wrong error shape in the build. |
| "Nobody will re-check this." | The next session will, and it will trust the verdict. A wrong verified is worse than an honest unverified. |

## Red flags

- A claim marked verified with no source quoted.
- A number verified by paraphrase instead of by exact match.
- A source that is a blog post used for an API behaviour claim.
- Silence in the source treated as agreement.
- A mismatch found and left in the spec.

## Golden run

- **Input:** the claim "BullMQ supports delayed jobs" in the loans
  spec, to be traced to the BullMQ docs.
- **Expected output:** the report quotes the docs passage on
  delayed jobs with its URL and the version checked; the claim is
  marked verified; the report notes the exact option name
  (`delay`) and its unit (milliseconds).
- **Pass criteria:** claim quoted exactly, source is the official
  docs, the number (milliseconds) matches character for character,
  verdict recorded.
- **Cost:** low — one claim, one source, one verdict.
- **Context:** ~1008 tokens to load the full skill; ~60 tokens descriptions-first.

## Done means

- [ ] The claim is written down exactly as stated.
- [ ] The source is the official docs, release notes, or a test the studio ran.
- [ ] Numbers are compared character for character.
- [ ] The verdict is verified or unverified, with the mismatch named.
- [ ] Silence in the source is recorded as a gap, never as agreement.
