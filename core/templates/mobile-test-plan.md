<!--
When to use: for testing a mobile feature — copy it, list the unit, widget, and device checks, and run the suite in CI.
When not to use: for a change with no user-facing behaviour; a behaviour change always gets a plan.
-->

# Mobile test plan — <feature>

## Unit tests

| Logic | Cases |
| --- | --- |
| <pure function / state change / queue> | <cases> |

## Widget tests

| Screen | States |
| --- | --- |
| <screen> | <content / empty / error / loading> |

## Device checks

- [ ] Font enlarged to the largest size.
- [ ] Screen rotated.
- [ ] A phone call during a long form.
- [ ] Slow network.

## Offline

- [ ] Write offline, reconnect, watch the queue drain.

## Performance budget

- Startup: <seconds>
- List scroll: <fps>
- Memory ceiling: <MB>

## CI

- [ ] The suite runs in CI and passes.
- [ ] The result is recorded with the golden command.
