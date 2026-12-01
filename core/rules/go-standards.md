# Go standards

These rules apply to every Go file in the project. They sit under the coding standards — nothing here overrides them — and they add the Go-specific shape of writing code that stays correct when it is read again in six months.

## gofmt is the law

- Every Go file is formatted with `gofmt` (or `gofmt -s` where the project uses it), and CI fails on an unformatted file.
- Why: Go's formatting is not a style choice, it is the language's own convention. A file that ignores it stands out in every review, and the diff noise it creates hides the real change.
- Never hand-format a file `gofmt` would change. Run the formatter, commit the result, and move on.

## Standard library first

- Reach for the standard library before any third-party package, and for a third-party package before writing your own version of a solved problem.
- Why: the standard library is maintained with the language, documented the same way, and understood by every Go reader. A dependency is a commitment the project carries — its updates, its bugs, its abandoned maintainers — so it needs a reason, written down when it is added.
- If the standard library genuinely does not cover the job, pick the smallest, best-maintained package that does, and say why in the commit.

## Errors are values

- Every error is checked where it is returned. Wrap it with context — what was being attempted, with which input — and return it; never swallow it, and never log it and carry on as if the operation succeeded.
- Why: an error that is swallowed is a failure the caller cannot see, retry, or report. A wrapped error tells the reader exactly where the failure happened and what was being tried, which is the difference between a five-minute fix and a day of guessing.
- A function that returns an error and a value returns a zero value alongside the error, never a half-filled result the caller might use by mistake.

## No unused parameters

- A function takes only the parameters it uses. If a signature demands a parameter the body does not need — an interface method, a callback — name it with an underscore prefix so the reader can tell at a glance it is deliberately unused.
- Why: an unused parameter is a lie about what the function needs. It makes the next reader work out whether the value matters, and it makes every call site pass a value for nothing.
- Do not keep a parameter "for later". Add it when later arrives.

## go vet and the race detector in tests

- `go vet` runs in CI and must pass, and tests run with the race detector enabled (`go test -race`).
- Why: `go vet` catches the mistakes the compiler allows — the wrong format argument, the suspicious lock copy, the unreachable code. The race detector catches the data race that passes a thousand test runs and fails in production at 3 a.m. under load.
- A vet failure or a race report is fixed in the code, not worked around by restructuring the test to avoid the race.

## go.mod discipline

- The module path matches the repository, the Go version in `go.mod` is the version the project actually builds with, and dependencies are pinned to the versions in `go.mod` and `go.sum`. Upgrades are deliberate, one at a time, with the tests re-run.
- Why: a module path that does not match the repo breaks every import for the next person, and an unpinned dependency picks up a new version on the next fresh build. The lockfile is the only source of truth for what was tested.
- Never edit `go.sum` by hand. Change the requirement, run `go mod tidy`, and commit both files together.

## Small functions, plain names

- Keep functions small and named after what they do. If you cannot describe a function in one plain sentence, it is doing too much — split it.
- Why: a small function with a plain name is read once and understood. A long function with a clever name has to be read twice: once to work out what it does, and once to work out why.
- Prefer early returns over deep nesting. A function that returns early for the error case keeps the happy path at one level of indentation, where it can be read top to bottom.
