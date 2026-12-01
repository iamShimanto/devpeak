---
name: assumption-log
description: Record what the plan takes as true — each assumption with its owner, how it gets tested, and what breaks if it is wrong; use it whenever a plan relies on something nobody has verified.
invoked-by: model
cost: low
---

## Purpose

Every plan rests on things nobody verified: the data is clean, the users have email, the library handles the volume, the approval will come. Left unwritten, those assumptions become facts by repetition — the team builds on them, and when one breaks, the build breaks with it and nobody knows which belief failed. The assumption log writes them down while they are still beliefs: what is taken as true, who owns testing it, how it gets tested, and what breaks if it is wrong. An assumption with a test is a question with a date; one without is a gamble.

The neighbours draw the boundary of this skill. risk-register tracks what may go wrong, with likelihood, impact, and mitigation; an assumption is something taken as true, and it becomes a risk only when it is tested and fails — until then it lives here. discovery writes unknowns as open questions with owners; the log takes the questions the plan relies on and gives each one a test. And feasibility uses assumptions as its evidence; the log is where those assumptions are recorded, so the verdict can be re-checked. When an assumption is tested and fails, it leaves the log and enters the risk-register.

## Inputs

- The plan, the spec, and the estimate, so assumptions are drawn from what the work relies on.
- The discovery notes, with their open questions.
- The owners who can test each assumption.
- The risk-register, so a failed assumption has somewhere to go.

## Steps

1. Walk the plan and ask, for each step, what it takes as true that nobody has verified.
2. For each assumption, write it as one sentence: the belief, not the worry.
3. Give each assumption an owner — a person who will test it.
4. Write how it gets tested, and by when: the test is concrete, with a date, not "soon".
5. Write what breaks if it is wrong: the tasks, the milestone, or the estimate that move.
6. Order the log by blast radius: the assumptions whose failure breaks the most, first.
7. Review the log on every sprint-status: tested assumptions leave with their result, failed ones move to the risk-register, untested ones past their date are escalated.

## Outputs

- The log: each assumption with owner, test, date, and blast radius.
- The tested assumptions, with their results.
- The failed assumptions, moved to the risk-register with their new risk entry.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The assumptions are obvious, everyone knows them | What everyone knows is never written down, so nobody tests it — and the first person to discover it is wrong discovers it during the build |
| Testing assumptions takes time away from building | Testing one assumption takes an hour; building on a wrong one takes a sprint |
| An assumption without an owner will be tested by whoever needs it | Whoever needs it is the person building on it, who has every reason not to test it |
| Failed assumptions are embarrassing and should be buried | A buried failure is repeated; a logged one is a lesson the next plan can use |

## Red flags

- An assumption has no owner, no test, or no date.
- An assumption is written as a fact in the spec, not as a belief in the log.
- A plan step relies on an assumption the log does not contain.
- A tested assumption's result was never recorded.
- A failed assumption was never moved to the risk-register.
- An untested assumption is past its test date and nobody escalated it.

## Golden run

- **Input:** the plan for monthly statements assumes borrower emails are complete, the PDF library handles 10,000 statements, and the accountant accepts the statement format.
- **Expected output:** a log with each assumption owned, tested, dated, and blast-radius ordered, with what breaks if each is wrong.
- **Pass criteria:** every assumption is one belief sentence with owner, concrete test, date, and blast radius; the biggest blast radius is first; no plan step relies on an unlogged assumption.
- **Cost:** low — a living list, reviewed each sprint.
- **Context:** ~1194 tokens to load the full skill; ~46 tokens descriptions-first.

## Done means

- [ ] Every assumption is one sentence stating the belief.
- [ ] Every assumption has an owner, a concrete test, and a date.
- [ ] What breaks if each assumption is wrong is written down.
- [ ] The log is ordered by blast radius.
- [ ] Tested assumptions carry their results.
- [ ] Failed assumptions moved to the risk-register.
- [ ] Untested assumptions past their date are escalated.
- [ ] No plan step relies on an assumption the log does not contain.
