---
name: feasibility
description: Test whether a goal can be built at all — technical, data, access, cost, and time — and return a go or no-go with the blocking question named; use it before a goal is estimated or planned, whenever it might not be buildable.
invoked-by: both
cost: medium
---

## Purpose

Planning a goal that cannot be built is the most expensive planning there is: the spec gets written, the tasks get listed, the sprint gets filled, and then the build hits the wall that was visible on day one — the data does not exist, the access is not granted, the third party forbids it, the cost is ten times the budget. Feasibility is the cheap check before any of that: five questions, each answered with evidence, ending in a go, a no-go, or a go-if — and the one question that blocks the answer, named by name.

The neighbours draw the boundary of this skill. discovery learns the problem from people and ends with a problem statement; feasibility tests a proposed solution against reality and ends with a verdict. estimate sizes a goal that is assumed buildable; feasibility decides whether that assumption holds, and it runs first. And research-first checks versions and official docs before the spec cites them; feasibility uses that evidence, but its question is wider — can this be built here, by this team, in this time, for this money. When the goal is already known to be buildable and only its size is open, use estimate instead.

## Inputs

- The proposed solution, stated plainly enough to test.
- The data it needs, and where that data lives today.
- The access it needs: accounts, keys, permissions, third-party approvals.
- The budget and the deadline it must fit inside.

## Steps

1. Write the solution in one paragraph, so the test has something definite to test.
2. Technical: can it be built with the team's stack and skills, or does it need something the team does not have.
3. Data: does the data it needs exist, in the shape it needs, with the quality it needs — or must it be created, cleaned, or bought.
4. Access: list every account, key, permission, and third-party approval, and mark which are already held and which are not.
5. Cost and time: the rough cost to build and to run, against the budget; the rough time, against the deadline.
6. Give the verdict: GO, NO-GO, or GO-IF — and for GO-IF, the exact condition. Name the single blocking question: the one answer that would flip the verdict.
7. If the verdict is NO-GO, write what would change it, so the goal can come back instead of dying quietly.

## Outputs

- A verdict: GO, NO-GO, or GO-IF with its condition.
- The five checks — technical, data, access, cost, time — each with its evidence.
- The single blocking question, named.
- For a NO-GO: what would change the verdict.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The goal is obviously buildable, the check wastes a day | The check takes hours; planning an unbuildable goal takes weeks, and the wall is found anyway |
| Access and approvals can be sorted out during the build | They are the most common wall, and sorting them out mid-build stops the build while the team waits |
| A rough guess at cost is enough for now | A rough guess that is wrong by ten times is not a guess, it is a different project |
| A NO-GO kills momentum, so soften it to GO-IF | A false GO-IF is worse than a NO-GO — it spends the build budget on a condition that was never going to clear |

## Red flags

- The verdict is GO but one of the five checks was never answered.
- Access is listed as "to be sorted" with no owner and no date.
- Data quality is assumed, not checked.
- The blocking question is not named — the verdict cannot be flipped by any answer.
- A NO-GO has no note on what would change it.
- The solution tested is not the solution written down — the test drifted.

## Golden run

- **Input:** monthly statements for the loans app, proposed as emailed PDFs generated on the server — needs borrower email addresses, a PDF generator, and the loan data in statement shape.
- **Expected output:** a verdict with all five checks evidenced, the blocking question named, and what would change a NO-GO.
- **Pass criteria:** all five checks answered with evidence, the verdict is one of GO, NO-GO, or GO-IF with its condition, and the blocking question is named.
- **Cost:** medium — five checks with evidence and a verdict, no code.
- **Context:** ~1249 tokens to load the full skill; ~56 tokens descriptions-first.

## Done means

- [ ] The solution tested is written down in one paragraph.
- [ ] All five checks — technical, data, access, cost, time — are answered with evidence.
- [ ] The verdict is GO, NO-GO, or GO-IF with its exact condition.
- [ ] The single blocking question is named.
- [ ] Every access item is marked held or not held, with an owner for the rest.
- [ ] Data quality was checked, not assumed.
- [ ] A NO-GO states what would change the verdict.
- [ ] No check was skipped because the answer was inconvenient.
