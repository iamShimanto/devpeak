# Python standards

These rules apply to every Python file in the project. They sit under the coding standards — nothing here overrides them — and they add the Python-specific shape of writing code that stays correct when it is read again in six months.

## Type hints on public functions

- Every public function and method carries type hints: parameter types and a return type. Private helpers carry them too unless the type is obvious from the body.
- Why: a hint is a contract a reader can trust without opening the implementation, and it lets the type checker catch the wrong argument before the code runs. Untyped public code is a guess that drifts every time the implementation changes.
- Run a type checker in CI. A hint that is wrong is worse than no hint, so a failing type check is fixed in the code, not silenced.

## One isolated environment per project

- Every project runs in its own isolated environment — a virtual environment, or `uv` where the project has adopted it. Never install project dependencies into the system Python.
- Why: the system Python belongs to the host, and the host upgrades it without asking. A project pinned to the system interpreter breaks for a reason nobody can see, on a day nobody chose.
- The environment is created from the lockfile, and the lockfile is the only source of truth for versions.

## Dependency pinning

- Every dependency is pinned in a lockfile, and a fresh install must reproduce the exact versions that passed the tests. Upgrades are deliberate, one at a time, with the tests re-run.
- Why: an unpinned install picks up a new version on the next fresh install, and the service that passed the tests yesterday fails today for a reason that looks like a code change but is not.
- Never pin by editing the lockfile by hand. Change the requirement, regenerate the lockfile with the project's tool, and commit both.

## No bare except

- Never write a bare `except:` or `except Exception:` with no handling. Catch the specific exception you expect, handle it, and let the rest propagate.
- Why: a bare except swallows the error that would have told you what broke — a keyboard interrupt, a memory error, a bug in your own code — and turns a loud failure into a silent wrong answer.
- If you catch broadly at a boundary, log the full exception and re-raise it or return the project's agreed error shape. Never swallow it and carry on as if nothing happened.

## f-strings and logging discipline

- Use f-strings for building messages and use the logging module for everything a service reports — never `print` in service code. Pass values to the logger as arguments so formatting only happens when the message is actually emitted.
- Why: `print` goes nowhere useful in production, and a log line without a level, a name, or a request identifier cannot be found when something breaks. Structured, levelled logs are how a running service is understood.
- Never log a secret, a password, a full token, or a request body that may contain one. Log the fact that the call happened, not the credentials it carried.

## Tests with the framework test client

- Tests exercise the feature through the framework's own test tools: the FastAPI test client for FastAPI endpoints, Django's test framework against the test database for Django features. A test that only calls an internal helper is not a test of the feature.
- Why: the test client proves the whole path — routing, validation, the service, and the response shape — in the same way a caller will use it. A unit test of a helper proves the helper, and the wiring around it can still be wrong.
- Write the test in the same change as the code. A module ships with its tests, or it does not ship.

## Formatting and linting are enforced, not optional

- One formatter and one linter for the whole project, run in CI, with no per-file exceptions unless the reason is written down next to the exception.
- Why: formatting arguments waste review time, and a linter that can be ignored is a linter that will be ignored exactly where the code is messiest.
- Fix the finding in the code. Do not silence the linter with a comment unless the reason is written down next to the suppression, and a suppression without a reason is a defect.
