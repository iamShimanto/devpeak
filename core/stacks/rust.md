# Rust

When to use Rust, how this studio uses it, and the mistakes to avoid. This is the stack doc the Rust lead and the Rust specialists work from — the conventions live here, the step-by-step work lives in the skills.

## When to use it

Use Rust when the service must be small, fast, and cheap to operate, where the service ships as one binary, or where concurrency is the core of the feature. A Rust service fits HTTP APIs, workers, and command-line tools. It is the choice when the feature's core is fetching many things at once, fanning work out to a pool, or streaming results as they arrive.

Do not reach for it when the team does not know Rust and the deadline does not leave room to learn it properly, or when the feature needs a large framework ecosystem the project already relies on elsewhere. A Rust service written without its idioms — error handling, interfaces, concurrency discipline — is worse than a service in a language the team knows.

The stack this doc assumes is the one the studio standardises on: Rust with the standard library first, PostgreSQL behind the service layer for anything with heavy read/write load, and one binary per service.

## Conventions

### Standard library first

- Reach for the standard library before any third-party package, and for a third-party package before writing your own version of a solved problem.
- A new dependency must earn its place: maintained, small enough to justify, and doing one job well — with the reason written down when it is added.

### Module layout

- One package per feature, with handlers, services, and storage kept apart. A handler never queries the database directly; the service holds the business rules and the storage layer is the only place that talks to the database.
- One module does one job, and its public surface says what that job is.

### Ownership and concurrency

- Every piece of shared data has a stated owner. Channels carry data between tasks; shared mutable state has a stated owner, guarded by one lock or passed by channel.
- If the borrow checker fights the design, restructure the design. Fighting the checker is slower than fixing the shape.
- Every task has a stated owner and a stated end. Cancellation flows through the task's cancellation token.

### Errors

- One error type for the service, with context at every boundary. Never swallow an error, and never return a bare error with no context.
- Production code never unwraps a value that can fail at runtime.

### Unsafe

- Unsafe code exists only where the safe language genuinely cannot do the job. It lives in the smallest module that needs it, fenced off, and reviewed like a security change.

### Testing

- Tests are written in the same change as the code. Concurrency is tested with the tools that catch races, never with a sleep that hopes the race shows up.
- The full procedure for one service is in the [rust-services skill](../skills/rust-services/SKILL.md).

## Deployment notes

- The service ships as one binary, built from the toolchain pinned in the manifest. The build is reproducible: same module, same toolchain, same binary.
- The service exposes a health endpoint that answers quickly without authentication and leaks no internal detail; the deploy check and the load balancer ask it, not a business endpoint.
- The service shuts down gracefully: it catches the termination signal, stops accepting new requests, waits for in-flight requests to finish within a stated timeout, then exits.
- Workers run as a separate process from the HTTP server, so a slow job never blocks a request and a deploy can restart one without the other.
- Logs are structured, with a request id on every line that belongs to a request. Never log a secret, a password, or a full token.

## Common pitfalls

- **A framework added by habit.** A web framework the service does not need is a dependency it carries forever for a job the standard library already does.
- **Tasks with no owner.** A task that never ends is a leak, and leaks are found by the outage, not by the review.
- **Shared state with no guard.** Data written from two tasks without a lock is a crash waiting for load.
- **Errors swallowed or bare.** An error returned with no context tells the caller nothing about what was being attempted.
- **Skipping the race tools.** Tests that pass without them prove nothing about concurrency.
- **Unwrap in production code.** An unwrap is a panic waiting for the one input nobody tested.
