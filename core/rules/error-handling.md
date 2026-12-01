# Error handling

Errors are a normal part of a system, not an embarrassment to hide. Handle them deliberately, and a failure becomes a recoverable event instead of a mystery.

## Errors carry context

- Every error carries the context needed to understand it: what was being done, which record or request it involved, and what failed underneath.
- Why: "something went wrong" cannot be fixed. An error that names the operation and the input can be fixed by the first person who reads it.
- Use typed errors inside the code: known failure cases are named values, not string matching on a message.
- Why: a typed error can be handled deliberately; a string can change with a reword and silently break the handling.

## User-facing messages

- Messages shown to a user say what went wrong in plain terms, never how the system works inside — no stack traces, no database errors, no file paths.
- Why: detailed errors are a map of the system for someone probing it. The detail belongs in the logs, where the team can see it and an attacker cannot.
- Tell the user what they can do next: try again, check the input, or contact support. A dead end with no next move is a second failure.

## Every failure path tested

- Every failure path is tested: the missing record, the failed payment, the timeout, the invalid input. The happy path alone is not coverage.
- Why: the failure paths are where real users land when things go wrong. An untested failure path fails in production, in front of the user it was supposed to protect.
- Never swallow an error silently. If a failure is deliberately ignored, say so in a comment and log it, so the next reader knows it was a choice.
