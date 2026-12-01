# PHP/Laravel

When to use PHP and Laravel, how this studio uses them, and the mistakes to avoid. This is the stack doc the PHP/Laravel lead and the PHP/Laravel specialists work from — the conventions live here, the step-by-step work lives in the skills.

## When to use it

Use Laravel when the service needs its batteries: routing, the ORM with migrations, built-in auth, queues, and a mature ecosystem for content-shaped and business-shaped work. Use plain PHP where Laravel's batteries do not fit — a small service, a thin shell, or a codebase the team already maintains in plain PHP. Pick one per service, and pick it on the service's shape, with the reason written down.

Do not reach for Laravel for a service whose whole job is a thin shell over a database with little logic of its own, or for a team that does not know the framework and has no room to learn it properly. A Laravel service written without its idioms is worse than a service in a language the team knows.

The stack this doc assumes is the one the studio standardises on: PHP with Laravel, PostgreSQL behind the service layer for anything with heavy read/write load, and queues for background work.

## Conventions

### Layout

- One service per boundary: routes, controllers, services, and the data layer kept apart. A route handles HTTP, a controller validates and delegates, a service holds the business rules, and the data layer talks to the database.
- Controllers are thin. A controller that holds business rules is a rule nobody can reuse or test.
- Follow the framework's own layout conventions rather than inventing a new one per service.

### Models and queries

- Eloquent models own their relations, and lists eager-load. A list view that fires one query per row is an N+1, and it is caught in tests, not in production.
- Migrations move forward only, and are tested on a copy of the database before they run anywhere real. Never edit a migration that has already run.

### Background work

- Work that does not need to finish before the user gets an answer goes in a queue job, with a retry policy and a visible failure. The full procedure is in the [laravel-queues skill](../skills/laravel-queues/SKILL.md).
- A job that fails silently is unfinished. Every failed job lands where the team watches it.

### Configuration and errors

- Settings come from the environment, never from a file committed to the repo. No secret, token, or password is ever written in code, in a committed file, or in a log.
- Every service returns the project's agreed error shape — a stable machine-readable code, a short human-readable message, and the failed field for validation errors. No stack traces in a response a caller can see.

### Testing

- Every feature ships with its tests in the same change. Feature tests call routes against the test database; list views carry a query-count test.
- The full procedure for one feature is in the [laravel-setup skill](../skills/laravel-setup/SKILL.md).

## Deployment notes

- Package the service as a container or as a pinned install on the host — whichever the project uses — and deploy the same artefact that passed the tests, not a fresh build on the server.
- Run migrations as a separate, deliberate step in the deploy, before the new code starts serving traffic. A migration that fails must stop the deploy, not be skipped.
- Restart the queue workers with the deploy, so they run the new code. A worker running yesterday's code against today's queue is a bug with a delay.
- Run the service behind a process manager that restarts it when it exits, and expose a health endpoint the deploy can check.
- Log to the platform's log store, not to files on the host that nobody rotates.

## Common pitfalls

- **N+1 queries:** a list view without eager loading fires one query per row. It works with ten rows in development and falls over with ten thousand in production.
- **Edited migrations:** never edit a migration that has already been applied. Write a new one.
- **Background work in the request:** a slow request is a user-facing bug — background work goes in a queue job.
- **Unpinned dependencies:** an unpinned install picks up a new major version on the next fresh install.
- **Secrets in code:** a secret committed to the repo is a secret that has to be rotated.
- **Controllers holding business rules:** a rule in a controller cannot be reused or tested without HTTP.
