---
name: mobile-testing
description: Test the app the way it will be used — unit tests for logic, widget tests for screens, and device checks for the things only a device shows; use it when a mobile feature must be proven.
invoked-by: both
cost: medium
---

## Purpose

A mobile app fails in places a web app never reaches: a screen that breaks when the font is enlarged, a list that stutters on a slow phone, a form that loses its draft on a phone call. Mobile-testing proves the app where it will actually be used — logic in unit tests, screens in widget tests, and the device-only failures on a real device or emulator.

The test pyramid is the discipline: most tests are cheap unit tests, fewer are widget tests, and the fewest are device tests — because a device test is slow and a unit test is fast, and the app needs both kinds, in that proportion.

## Inputs

- The feature to prove, and what it must do in each state.
- The screens the feature touches, and the states each one can be in.
- The device checks: font scaling, rotation, low memory, and a phone call mid-form.
- The test runner the project uses.

## Steps

1. Cover the logic first with unit tests from the mobile-test-plan template: the pure functions, the state changes, and the offline queue.
2. Cover each screen with a widget test: content, empty, error, and loading states, with the interactions the user can actually do.
3. Run the device checks on an emulator or a real device: font enlarged, screen rotated, a phone call during a long form, and a slow network.
4. Test the offline path the same way: write offline, reconnect, and watch the queue drain — the offline-sync skill names the cases.
5. Run the whole suite in CI, so a test that only passes on one machine is caught before it is trusted.
6. Record the result with the golden command: what passed, what failed, and what still needs a device.

## Outputs

- Unit tests for the logic, widget tests for the screens, device checks recorded.
- The offline path proven: write, reconnect, drain.
- A suite that runs in CI, with the result recorded.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The emulator is enough, a real device is a luxury." | The emulator is enough for layout; the phone call, the slow network, and the low-memory kill only happen on a device, and they happen to users. |
| "Widget tests are slow, unit tests are enough." | Unit tests prove the logic; only a widget test proves the screen shows it — and the screen is what the user sees. |
| "The offline path can be tested later." | The offline path tested later is the offline path that fails first; it is tested with the feature, not after it. |

## Red flags

- Only unit tests, and no widget test for any screen.
- No device check for font scaling, rotation, or interruption.
- The offline path untested.
- A suite that passes on one machine and fails in CI.
- A test result that was never recorded.

## Golden run

- **Input:** A loans list screen with an offline queue: the logic, the screen in four states, and the offline drain.
- **Expected output:** Unit tests for the logic and the queue, widget tests for all four screen states, and device checks for font scaling and interruption — all green in CI.
- **Pass criteria:** The logic, the screens, and the offline path are all proven, and the suite passes in CI.
- **Cost:** medium — unit tests, widget tests, device checks, and the CI run.
- **Context:** ~974 tokens to load the full skill; ~46 tokens descriptions-first.

## Done means

- [ ] Unit tests cover the logic and the offline queue.
- [ ] Widget tests cover every screen state.
- [ ] Device checks cover font scaling, rotation, and interruption.
- [ ] The offline path is proven: write, reconnect, drain.
- [ ] The suite runs in CI and passes.
- [ ] The result is recorded with the golden command.
- [ ] The plan came from the mobile-test-plan template.
