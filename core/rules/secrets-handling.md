# Secrets handling

A secret is any value that proves who you are or opens a door: passwords, API keys, tokens, private keys, session secrets. Handle them as if a leak is always one mistake away, because it is.

## Storage

- Secrets live in environment variables, set outside the repository. They never appear in code, comments, config files that get committed, tests, screenshots, or chat logs pasted into the repo.
- Why: anything committed is copied to every clone, every backup, and every future contributor's laptop. You cannot un-commit a secret reliably.
- Tests use clearly fake values — `test-key-not-real` — never a real key, and never a production key "just for this one test".
- Why: test fixtures get copied, shared, and committed without a second thought. A real key in a fixture is a real key in the wild.
- Never print a secret to a log, an error message, or a debug output. If you are not sure a value is safe to log, do not log it.

## Rotation

- Every secret has an owner and a rotation plan: who rotates it, and how often. Long-lived secrets with no owner are the ones that leak unnoticed.
- Why: a key that has never been rotated is a key whose exposure has never been tested. Rotation is how you find out whether you can survive a leak.
- Prefer short-lived credentials and per-environment keys. A key that only works in staging cannot hurt production.

## When one leaks

- If a secret is exposed — committed, pasted, emailed, screenshotted — treat it as compromised at once: rotate it, revoke the old one, and say so plainly to the team.
- Why: quietly deleting the line leaves the old key valid, and anyone who saw it can still use it. The fix is rotation, not deletion.
- After a leak, find how it happened and close that path: a missing gitignore rule, a careless paste, a test fixture. The leak is the symptom; the path is the bug.
