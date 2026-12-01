# Python

Python is the stack for services where its ecosystem wins: data-heavy work, machine learning, scripting-shaped services, and teams that already write Python well. It is not the default for every service — a service whose whole job is a CRUD API with a web frontend may be simpler in the project's Node stack. Choose Python for a reason, and write the reason down when you choose it.

## When to use Python

- The service does data work Python is built for: analysis, transformation, reporting, or machine learning.
- The service wraps a Python library that has no good equivalent elsewhere.
- The team owning the service writes Python as its first language.
- The service is a worker or a pipeline step rather than a user-facing API, and Python's tooling fits the job better.

Do not choose Python because it is familiar to one person on a team that otherwise writes another stack. A service the whole team cannot maintain is a service with a single point of failure.

## FastAPI vs Django

Pick one framework per service, and pick it on the service's shape:

- **FastAPI** when the service is API-first: it exposes HTTP endpoints, needs async I/O, and wants typed request and response schemas. FastAPI with Pydantic gives you validation, serialisation, and OpenAPI docs from the same models. Use the [fastapi-setup skill](../skills/fastapi-setup/SKILL.md) to set a service up the standard way.
- **Django** when the service needs the batteries: the admin for inspecting and fixing real data, the ORM with migrations, built-in auth, and a mature ecosystem for content-shaped work. Use the [django-orm skill](../skills/django-orm/SKILL.md) to build a feature with the ORM the standard way.

Never mix both frameworks in one service. If a service genuinely needs both shapes, it is two services, and the split should be written down.

## Conventions

- **Environment:** every service runs in its own isolated environment. Use `uv` as the package manager where the project has adopted it, otherwise a virtual environment (`python -m venv`) with `pip`. Never install project dependencies into the system Python.
- **Dependency pinning:** dependencies are pinned in a lockfile, and a fresh install must reproduce the exact versions that passed the tests. Upgrades are deliberate, one at a time, with the tests re-run.
- **Type hints:** every public function carries type hints, and a type checker runs in CI. Untyped public code is unfinished code.
- **Layout:** one package per service, with routers or views, schemas or serializers, services, and data access kept apart. A route or view handles HTTP, a service holds the business rules, and the data layer talks to the database. Follow the framework's own layout conventions rather than inventing a new one per service.
- **Configuration:** settings come from the environment, never from a file committed to the repo. No secret, token, or password is ever written in code, in a committed file, or in a log.
- **Error shape:** every service returns the project's agreed error shape — a stable machine-readable code, a short human-readable message, and the failed field for validation errors. No stack traces in a response a caller can see.
- **Logging:** structured logs, one line per event, with a request or job identifier so a single request can be followed. Log the error, never the secret.
- **Testing:** every feature ships with its tests in the same change. FastAPI endpoints are tested with the test client; Django features are tested with Django's test framework against the test database. A list view gets a query-count test so an N+1 cannot slip back in quietly.
- **Formatting and linting:** one formatter and one linter for the whole project, run in CI, with no per-file exceptions unless the reason is written down next to the exception.

## Deployment notes

- Package the service as a container or as a pinned install on the host — whichever the project uses — and deploy the same artefact that passed the tests, not a fresh build on the server.
- Run the service behind a process manager or container runtime that restarts it when it exits, and expose a `GET /health` endpoint the deploy can check.
- Apply database migrations as a separate, deliberate step in the deploy, before the new code starts serving traffic. A migration that fails must stop the deploy, not be skipped.
- Keep one long-lived worker process per CPU-bound job, and scale API workers by the traffic they actually see. An async FastAPI service still blocks if its endpoints call blocking code — check for that before scaling the instance count.
- Log to the platform's log store, not to files on the host that nobody rotates.

## Pitfalls

- **Blocking calls in async endpoints:** an async FastAPI endpoint that calls a blocking database driver or HTTP client blocks the whole server. Use the async driver or run the blocking call in a threadpool.
- **N+1 queries:** a Django list view without `select_related` or `prefetch_related` fires one query per row. It works with ten rows in development and falls over with ten thousand in production. Test the query count.
- **Edited migrations:** never edit a migration that has already been applied. Write a new one. An edited migration makes two databases disagree about their own history.
- **System Python:** installing into the system Python works until the host upgrades it, and then the service breaks for a reason nobody can see. Always use an isolated environment.
- **Unpinned dependencies:** an unpinned install picks up a new major version on the next fresh install, and the service that passed the tests yesterday fails today. Pin everything.
- **Secrets in code:** a secret committed to the repo is a secret that has to be rotated. Keep secrets in the environment and out of every file that gets committed.
- **The global interpreter lock:** Python threads do not run CPU-bound work in parallel. A CPU-heavy job belongs in a separate process or a worker pool, not in a request handler.
