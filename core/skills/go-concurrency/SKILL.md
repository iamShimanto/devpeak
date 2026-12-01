---
name: go-concurrency
description: Add concurrency to one Go feature the safe way — goroutines, channels, context cancellation, errgroup, worker pools, and the race detector; use it when a feature must do work in parallel or handle many things at once.
invoked-by: model
cost: medium
---

## Purpose

Concurrency in Go is easy to start and easy to get wrong: a goroutine that never ends, shared state written from two places, a cancellation nobody listens for, or a pool that grows without a limit. This skill adds concurrency to exactly one feature per run — one bounded piece of parallel work, with a stated owner for every goroutine, a stated owner for every piece of shared state, and cancellation that flows through context. One feature per run; if the spec lists two concurrent features, run it twice.

The rule is simple: no shared mutable state without a stated owner. State owned by one goroutine is passed by channel; state owned by many is guarded by one mutex and named as such; state with no owner does not exist. Every run ends with the race detector, because a race the detector catches in a test is a bug that never reaches production.

## Inputs

- The approved spec for the feature: what runs in parallel, what the result must be, and what "done" means.
- The existing code the feature lives in, and the data it reads and writes.
- The feature's limits: how many things may run at once, and how long the work may take.
- The project's go.mod: the module path and the Go version the code targets.

## Steps

1. Read the spec for the feature. Note what runs in parallel, what the combined result must be, and the limits — how many at once, how long it may take. If the limits are missing, stop and raise them — unbounded concurrency is a failure waiting for load.
2. Name the owner of every goroutine the feature will start, and the owner of every piece of shared state. Write both down. If a piece of state has no owner, redesign it before writing code — do not start the goroutines and hope the state sorts itself out.
3. Pick the smallest pattern that fits: a channel for work passed between goroutines, an errgroup (from golang.org/x/sync, with a limit set by SetLimit) when several tasks must all succeed or the first error cancels the rest, a worker pool with a fixed size when the work is a queue of many small jobs. Use the standard library first, and the errgroup package only for that fan-out shape; do not build a custom scheduler.
4. Wire cancellation through context: the feature takes a context, passes it to every goroutine and every blocking call, and stops its work when the context is cancelled. A goroutine that ignores cancellation is a leak.
5. Bound the work: the worker pool has a fixed size, the channel has a stated capacity or is unbuffered by choice, and no loop starts a goroutine per item without a limit. Write the bounds down next to the owner list.
6. Keep shared state behind its owner: state owned by one goroutine is passed by channel; state shared across goroutines is guarded by one mutex, named with the data it guards, and held for the shortest time possible. Never share a map, a slice, or a counter across goroutines without the guard written down.
7. Write the tests: the feature produces the right result, it cancels cleanly when the context is cancelled, it stops within its time limit, and it behaves the same under repeated runs. Keep Go version discipline: go.mod pins the latest stable toolchain, and the code is built and tested with it.
8. Run the tests with the race detector on, then run the project's vet and lint checks. A race-detector failure is a bug in the code, not a flaky test — fix the sharing, not the test.
9. Run the feature under its stated load once — the number of parallel items the spec expects — and check that goroutines end, memory settles, and no goroutine is left running after the feature finishes.
10. Hand the feature to code-review with the owner list, the bounds, the cancellation path, and the race-detector results attached. Do not merge, and do not add the next concurrent feature, until the review verdict is in.

## Outputs

- One feature with bounded concurrency: goroutines, channels, and cancellation wired through context.
- A written owner list: every goroutine and every piece of shared state has a named owner.
- Written bounds: pool size, channel capacity, and time limit.
- A clean cancellation path: the feature stops when its context is cancelled.
- Passing tests, including a cancellation test and a repeated-run test, with the race detector on.
- Passing vet and lint checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The work is small, it does not need a bound | Small work under real load is many small goroutines with no limit, and that is how a service runs out of memory |
| The race detector is slow, run it later | A race found later is a race found in production; the detector is the cheapest place to catch it |
| This map is only written once, it needs no guard | "Only written once" is a promise the next change breaks, and the break is a crash, not a test failure |
| Cancellation can be added if someone asks for it | A goroutine that never hears "stop" is a leak, and leaks are found by the outage, not by the review |

## Red flags

- A goroutine is started with no named owner and no stated end.
- Shared mutable state exists with no owner written down.
- A loop starts one goroutine per item with no limit.
- A blocking call does not take the feature's context.
- A shared map or slice is written from more than one goroutine without a guard.
- The tests were run without the race detector.

## Golden run

- **Brief/input:** the spec asks for a feature that fetches the details of up to 20 items in parallel, with at most 5 fetches at once, cancelling the rest when any fetch fails or the caller's context is cancelled.
- **Expected output shape:** an errgroup with SetLimit(5), a context passed to every fetch, results collected through a channel, a written owner list and bounds, and tests covering a full success, a single fetch failure cancelling the rest, and a caller cancellation.
- **Pass criteria:** every test passes with the race detector on, vet and lint pass, no goroutine is left running after the feature finishes, and a cancelled run returns promptly with the context error.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1830 tokens to load the full skill; ~54 tokens descriptions-first.

## Done means

- [ ] Every goroutine has a named owner and a stated end.
- [ ] Every piece of shared mutable state has a stated owner, guarded by one mutex or passed by channel.
- [ ] The work is bounded: pool size, channel capacity, and time limit are written down.
- [ ] Cancellation flows through context to every goroutine and blocking call.
- [ ] No loop starts an unbounded number of goroutines.
- [ ] Tests cover success, failure cancelling the rest, and caller cancellation, and all pass.
- [ ] Tests pass with the race detector on; vet and lint pass.
- [ ] A load run shows goroutines end and memory settles after the feature finishes.
- [ ] No test was weakened to make it pass; concurrency gaps were raised, not hidden.
- [ ] The feature has been handed to code-review and not merged before its verdict.
