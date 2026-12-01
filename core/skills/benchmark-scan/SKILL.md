---
name: benchmark-scan
description: Scan published benchmarks for one option — what was measured, on what hardware, by whom — and report the numbers with their conditions, never a bare number; use it when a performance claim decides between options.
invoked-by: model
cost: medium
---

## Purpose

A benchmark number without its conditions is a sales pitch: the
machine, the workload, the version, and who ran it are the number.
This skill scans published benchmarks for one option and reports
each number with the conditions it was measured under, so a
comparison compares the same thing — and so a number that does not
match the project's workload is recognised as not matching, instead
of being quoted as if it did.

Benchmarks are evidence, not verdicts. The skill reports what was
measured and how; the decision belongs to compare-options, with the
benchmark as one criterion among several. A benchmark the skill
cannot trace to a method is reported as untraceable, not as a number.

## Inputs

- One option and the performance claim it has to support.
- The published benchmarks: the project's own benchmark page, a
  reputable independent run, or a benchmark the studio ran itself.
- The benchmark-scan template
  (`core/templates/benchmark-scan.md`).

## Steps

1. Write the claim down: what must be fast, and how fast it must
   be, in the project's own terms (requests per second on the
   project's workload, not on a synthetic one).
2. Find the benchmarks: the project's own numbers first, then
   independent runs that name their method. A number with no method
   is not a benchmark, it is a claim.
3. For each number, record the conditions: version, hardware,
   workload, concurrency, and who ran it. A number without its
   conditions is not reported.
4. Say whether the conditions match the project's workload. A
   benchmark on a 64-core server does not describe a single small
   container, and the report says so plainly.
5. Where no published benchmark matches, say so — and note whether
   the studio should run its own benchmark before deciding, instead
   of deciding on an unmatched number.
6. Write the report from the template: numbers with conditions,
   match verdicts, and the recommendation for compare-options.

## Outputs

- The benchmark report: each number with version, hardware,
  workload, concurrency, and author.
- A match verdict per number: does it describe the project's workload.
- The recommendation: which numbers the decision may use, and which
  it may not.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The benchmark says it is 10x faster." | 10x faster at what, on what machine, at what concurrency? Without the conditions, the number means nothing. |
| "The project's own page is enough." | A project's own page is the best case for its own product. An independent run that names its method is the check. |
| "Our workload is close enough." | Close enough is a guess about the exact thing the decision depends on. The report says how close, with numbers. |
| "We will measure it later." | Later means after the choice is made. Measure before the decision, or record that the decision was made without a measurement. |

## Red flags

- A benchmark number reported without its conditions.
- A number from an unnamed method treated as evidence.
- A benchmark on different hardware quoted as if it were the project's.
- A decision made on a benchmark that does not match the workload.
- A missing benchmark filled in with a guess.

## Golden run

- **Input:** the loans feature must pick a JSON parser: two
  candidates, each claiming to be fastest.
- **Expected output:** the report lists both candidates' published
  numbers with version, hardware, workload, and author; it marks
  one number as not matching (measured on a large server, the
  project runs a small container); it recommends the decision use
  the matching number only.
- **Pass criteria:** every number carries its conditions, the match
  verdict is stated per number, no bare number is quoted, the
  recommendation names which numbers may be used.
- **Cost:** medium — one benchmark read per candidate, one report.
- **Context:** ~1146 tokens to load the full skill; ~53 tokens descriptions-first.

## Done means

- [ ] The performance claim is written in the project's own terms.
- [ ] Every number carries version, hardware, workload, concurrency, and author.
- [ ] Each number has a match verdict against the project's workload.
- [ ] No number is reported without its conditions.
- [ ] The recommendation names which numbers the decision may use.
