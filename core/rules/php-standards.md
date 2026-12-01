# PHP standards

These rules apply to every PHP file in the project. They sit under the coding standards — nothing here overrides them — and they add the PHP-specific shape of writing code that stays correct when it is read again in six months.

## Strict types, always

- Every PHP file starts with `declare(strict_types=1);`, and every function carries parameter and return types.
- Why: strict types turn a silent wrong-type bug into a loud error at the boundary, where it can be fixed — instead of a wrong value travelling three layers before anyone notices.
- Never rely on loose coercion to make a call work. Fix the caller, not the type.

## One formatter, one linter

- Every PHP file is formatted with the project's formatter and passes the linter, and CI fails on a file that does not.
- Why: formatting is not a style choice, it is the convention that keeps diffs readable. A file that ignores it hides the real change in formatting noise.
- Never hand-format a file the formatter would change. Run the formatter, commit the result, and move on.

## Composer discipline

- Dependencies are declared in `composer.json`, pinned in `composer.lock`, and installed with the lockfile. Upgrades are deliberate, one at a time, with the tests re-run.
- Why: an unpinned dependency picks up a new version on the next fresh install, and the service that passed the tests yesterday fails today. The lockfile is the only source of truth for what was tested.
- Never edit `composer.lock` by hand. Change the requirement, run the update, and commit both files together.

## Errors are values, not surprises

- Every error is handled where it happens, with context — what was being attempted, with which input — and returned or thrown in the project's shared error shape. Never swallow an error, and never log it and carry on as if the operation succeeded.
- Why: an error that is swallowed is a failure the caller cannot see, retry, or report. An error with context tells the reader exactly where the failure happened, which is the difference between a five-minute fix and a day of guessing.
- A function that fails returns a failure the caller can act on, never a half-filled result the caller might use by mistake.

## No raw queries in controllers

- Controllers never query the database directly, and models never hold business rules. A controller validates, calls a service, and returns; a service holds the rules; the data layer talks to the database.
- Why: a controller that queries the database is a controller nobody can test without the database, and a rule hidden in a controller is a rule nobody can reuse.
- If a query needs the framework's query builder, it lives in the repository or the model scope that owns it — never inline in a controller.

## Validate at the boundary

- Every input is validated where it enters — the route, the form, the command — and every failure returns the project's shared error shape with the failed field named.
- Why: validation at the boundary keeps bad data out of the service layer entirely. A service that must defend itself against unvalidated input is a service doing two jobs.
- Never trust input because it came from the project's own frontend. The frontend is a caller like any other.

## No secrets in code

- Configuration comes from the environment, validated at startup. No secret, token, or password is ever written in code, in a committed file, or in a log.
- Why: a secret committed to the repo is a secret that has to be rotated. Keep secrets in the environment and out of every file that gets committed.
- A missing or invalid configuration value fails fast at startup with a clear message — never deep inside a request, found by a user.
