# Rust standards

These rules apply to every Rust file in the project. They sit under the coding standards — nothing here overrides them — and they add the Rust-specific shape of writing code that stays correct when it is read again in six months.

## Format and lint are the law

- Every Rust file is formatted with `cargo fmt`, and `cargo clippy` passes with no warnings, and CI fails on a file that does not.
- Why: the formatter is not a style choice, it is the language's own convention. A warning the team ignores is a warning that will one day be the outage.
- Never hand-format a file the formatter would change, and never silence a lint without a written reason next to it.

## Ownership is decided, not discovered

- Every piece of shared data has a stated owner. Channels carry data between tasks; shared mutable state has a stated owner, guarded by one lock or passed by channel. No shared mutable state without a stated owner.
- Why: the borrow checker is a design tool, not an obstacle. If it fights the design, the design is usually wrong, and restructuring it is faster than fighting it.
- If a design cannot state who owns a value, the design is not finished yet.

## Errors are values with context

- Every error is handled where it happens, with context — what was being attempted, with which input — using the service's single error type. Never swallow an error, and never return a bare error with no context.
- Why: a bare error tells the caller nothing about what was being attempted, and an error swallowed tells nobody anything.
- A function that returns an error and a value returns a sensible default alongside the error, never a half-filled result the caller might use by mistake.

## No unwrap in production code

- Production code never calls `unwrap` or `expect` on a value that can fail at runtime. Tests may unwrap where the failure would mean the test itself is wrong — and the test says so.
- Why: an unwrap is a panic waiting for the one input nobody tested. A panic in a service is an outage; a panic in a tool is a corrupted run.
- Where a value genuinely cannot fail, say why in a comment next to it — the next reader must be able to tell the difference between a safe unwrap and a lazy one.

## Unsafe is fenced and reviewed

- Unsafe code exists only where the safe language genuinely cannot do the job. It lives in the smallest module that needs it, it is fenced off from the rest of the code, and it is reviewed like a security change — because it is one.
- Why: unsafe opts out of the guarantees the rest of the code relies on. A fence keeps the risk in one place, and a review keeps it honest.
- Unsafe is never the first answer. If a safe design exists, the safe design wins, even if it is longer.

## Dependencies are pinned and few

- Dependencies are declared in `Cargo.toml`, pinned in `Cargo.lock`, and installed with the lockfile. A new dependency must earn its place: maintained, small enough to justify, and doing one job well. Upgrades are deliberate, one at a time, with the tests re-run.
- Why: a dependency is a commitment the project carries — its updates, its bugs, its abandoned maintainers — so it needs a reason, written down when it is added.
- Never edit `Cargo.lock` by hand. Change the requirement, run the build, and commit both files together.

## Tests run with the race detector's discipline

- Tests are written in the same change as the code, and concurrency is tested with the tools that catch races — never with a sleep that hopes the race shows up.
- Why: a sleep that passes today is a race that fails in production at 3 a.m. under load. The tools catch the race; hope does not.
- A test failure is fixed in the code, not worked around by restructuring the test to avoid the race.
