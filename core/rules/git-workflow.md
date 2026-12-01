# Git workflow

Branches, commits, and pull requests are how the team talks to itself about what changed and why. Keep them clean enough that a stranger can follow the history.

## Branches

- Work on a branch named for the job, not for the person or the date: `add-invoice-export`, not `john-nov-30`.
- Why: the branch name is the first thing a reviewer sees. A name that says what the work is saves everyone a click.
- `main` always stays in a releasable state. Nothing merges into it that has not been reviewed and has passing tests.

## Commits

- Small commits, each doing one thing, with a message that says what changed and why — not just "fix" or "update".
- Why: a small commit can be reviewed, reverted, and understood on its own. A giant commit that does five things can do none of those.
- No commit without user instruction. Do not commit work the user has not asked to be committed.
- Why: committing is a decision about what becomes part of the shared history. It belongs to the person who owns the project, not to the tool doing the typing.
- Never force-push to `main`. Never rewrite history that other people have already pulled.
- Why: a force-push to the shared branch can silently destroy someone else's work, and there is no reliable undo.

## Pull requests

- Every pull request uses the description template: what the change does, why it is needed, how it was tested, and anything the reviewer should look at first.
- Why: the template is what makes a review fast. Without it, the reviewer has to reconstruct the author's intent from the diff alone.
- A pull request that changes behaviour says so plainly, including what existing users will notice.
- Link the task or issue the change closes, so the history connects the work to the reason for it.

## Releases

- Every release gets a changelog entry: what was added, what changed, what was fixed — written for the people using the software, not for the people who wrote it.
- Why: users decide whether to upgrade from the changelog. A release with no notes asks them to trust a black box.
- Tag the release, and do not tag a release that has not passed its checks.
