# Security baseline

Security here is a floor, not a feature. These rules hold for every change, including the small ones and the rushed ones — especially the rushed ones.

## Secrets

- Secrets never go in code, in comments, in config files that get committed, or in chat logs pasted into the repo. Real secrets live in environment variables, set outside the repository.
- Why: anything committed is copied to every clone, every backup, and every future contributor's laptop. You cannot un-commit a secret reliably.
- Every project ships an `.env.example` listing each variable the app needs, with a clearly fake placeholder value — never a real one.
- Why: the example file is how a new developer knows what to set, without anyone having to send a secret over chat.
- If a real secret is ever committed by mistake, treat it as exposed: rotate it, remove it from history as far as practical, and say so plainly. Quietly deleting the line is not enough.

## Input and output

- Validate all input at the boundary, on the server, even if the client already validated it.
- Why: the client is not under your control. Anyone can send a request that skips your form entirely.
- Error messages sent to a caller say what went wrong in plain terms, never how the system works inside — no stack traces, no database errors, no file paths.
- Why: detailed errors are a map of the system for someone probing it. The detail belongs in the logs, where the team can see it and an attacker cannot.
- Use typed errors inside the code: known failure cases are named values, not string matching on a message.
- Why: a typed error can be handled deliberately; a string can change with a reword and silently break the handling.

## Auth on every route that needs it

- Every route that needs a signed-in user, or a particular role, checks that before doing anything else — including reading data.
- Why: a missing check on one route undoes the checks on all the others. The check belongs at the top of the handler, not buried after the work.
- Never trust an identifier that came from the caller to mean "this person is allowed". Check the permission against the session, every time.

## Dependencies

- Keep dependencies current, and know what you depend on. Review what a new dependency brings with it before adding it.
- Why: most real-world breaches come through a library nobody remembers adding, not through code the team wrote.
- Remove a dependency when nothing uses it any more. Dead dependencies still get scanned, still get flagged, and still get exploited.
