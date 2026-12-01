# Coding standards

These rules apply to every change, in every part of the codebase. They are the default — if a rule does not fit a specific case, say so in the change note and get the exception agreed, rather than quietly ignoring it.

## Naming

- Name things after what they are or do, in plain words: `chargeCustomer`, not `doThing2`; `unpaidInvoices`, not `data`.
- Why: a reader should understand the code without running it. Good names are the cheapest documentation there is.
- Use the project's agreed casing per language and stick to it — do not mix styles in one file.

## Small, readable functions

- One function, one job. If you cannot describe what it does in a single plain sentence, split it.
- Why: small functions are easier to test, easier to review, and easier to replace when the requirement changes.
- Prefer early returns over deep nesting. Four levels of indentation is a sign the function wants to be two functions.

## Module boundaries

- Route calls service, service calls repository, repository talks to the database. A route never queries the database directly.
- Why: the day the storage changes, or the same rule is needed from a second entry point, only one layer has to move — not every route that reached past it.
- A module owns its own feature. Do not reach into another module's internals; use its public surface.

## Code that reads human-written

- Write code the way a careful colleague would: natural names, ordinary structure, comments only where the why is not obvious from the code.
- Why: code is read far more often than it is written. Clever-looking code that nobody can follow costs the team every time it is touched.
- No generic filler: no placeholder comments that restate the code, no dead code left in "just in case", no functions that exist only to look complete.

## Versions and built-ins

- Use the latest stable version of each framework, library, and tool, and follow its current official docs.
- Why: old versions quietly collect known bugs and security holes, and advice written for them goes stale.
- Use the framework's built-ins first — its image and link handling, its metadata, its routing — before adding a library that does the same job.
- Why: built-ins are maintained with the framework, match its behaviour, and are one less dependency to keep current.

## Errors and edge cases

- Handle the empty, missing, and failed cases, not only the happy path. A function that assumes its input is always well-formed will be called with bad input.
- Why: most production bugs live in the case nobody wrote down.
