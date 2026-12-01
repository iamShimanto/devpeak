# Pull request standards

A pull request is a conversation with a reviewer, not a delivery truck. It should be small enough to review properly and clear enough that the reviewer knows why it exists.

## One job per pull request

- One pull request does one job. A bug fix, a feature, a refactor — pick one. Do not bundle a feature with a cleanup of the files next to it.
- Why: a reviewer can hold one job in their head. Two jobs in one request means one of them gets a skim, and the skimmed one is where the bug hides.
- If a change grows past about 400 lines, split it. A request too big to review in one sitting will be approved without being read.
- Why: reviewers are human. A wall of changed lines gets a glance, not a review, and a glance approves anything.

## Description explains why

- The description explains why the change exists, not only what it changes. Link the issue, the brief, or the failing test that prompted it.
- Why: "what changed" is visible in the diff. "Why" is not, and it is the part the reviewer needs to judge whether the change is right.
- Say what you checked: tests run, manual check done, edge cases considered. A claim without evidence is a guess.

## Tests green before review

- Tests must run and pass before the change goes to review. A change handed over with failing or unrun tests goes back, not forward.
- Why: review time is for judgement, not for discovering that the code does not run.
- Address review comments or answer them. A comment left unanswered is a disagreement nobody resolved, and it will come back as a bug.
