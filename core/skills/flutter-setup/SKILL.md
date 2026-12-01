---
name: flutter-setup
description: Build one Flutter screen the standard way — widgets, state, navigation, and data fetching — with a test; use it when the spec calls for a screen in Flutter.
invoked-by: model
cost: medium
---

## Purpose

A Flutter screen is a widget tree, a state shape, and a data flow — and if any of those is missing, the screen is half built. This skill builds exactly one screen per run: its widgets, its state, its navigation, and its data fetching, with a test that proves it behaves. If the spec lists three screens, run it three times.

The rule that shapes everything is that widgets render state and never fetch it: logic lives in a controller or a service, and a widget that calls the network is a widget nobody can test. Build to that rule, and the screen stays testable.

## Inputs

- The approved spec section for this screen: what it shows, what the user can do, and what data it needs.
- The data the screen needs, and which API provides it.
- The project's existing widgets, navigation, and conventions, so the new screen fits the app instead of inventing its own.
- The state management decision for the app, if the lead has already made it.

## Steps

1. Read the spec section for the screen. Note what it shows, what the user can do, what data it needs, and what happens when the data fails or the connection drops. If the purpose or the data source is unclear, stop and raise it — do not invent a screen shape.
2. Decide the widget split: which parts are separate widgets, what state passes between them, and what each widget owns. Put shared UI in a shared widget, not copied into every screen.
3. Decide the state shape, in writing, before building: what drives each widget, where the state lives, and what the screen shows with no connection. Record the decision so a later reader can tell whether offline behaviour is by design or by accident.
4. Build the widgets so they render state and nothing else. Logic lives in a controller or a service the widget calls; a widget that fetches its own data is a widget nobody can test.
5. Fetch the data through the service layer, with loading, empty, error, and offline states the user can see. A screen without an offline state shows a blank screen exactly when the user most needs information.
6. Build the lists lazily and the forms keyboard-aware and validated on both layers: the client for feedback, the server for truth.
7. Write the test for the screen, as the flutter-testing-specialist defines 'tested': a widget test for the screen, the success case, the empty case, the loading, error, and offline states seen working, and the navigation.
8. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test. Check the screen on a real device, not only in the simulator.
9. Hand the screen to code-review with the spec section, the state decision, and the test results attached. Do not merge, and do not start the next screen, until the review verdict is in.

## Outputs

- One complete screen: its widgets, state, navigation, and data fetching.
- A written state and offline decision for the screen, with the reason.
- A test covering the screen's states and navigation, handed to code-review with the test results attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The widget can fetch its own data, it is faster | A widget that fetches its own data is a widget nobody can test |
| The screen works in the simulator, that is enough | Performance on a simulator is not performance — the screen must be checked on a real device |
| Offline can be added later | Later rarely comes, and a screen without an offline state shows a blank screen when the connection drops |
| The whole tree can rebuild on every keystroke | A widget tree that rebuilds on every keystroke is a performance bug |

## Red flags

- A widget fetches its own data.
- A screen has no loading, empty, error, or offline state, or they were never seen working.
- A list renders every row at once instead of building lazily.
- A form validates on the client only.
- The screen was checked in the simulator only, never on a real device.
- Two state management approaches are used in one app.

## Golden run

- **Brief/input:** the spec asks for a screen that lists items, filters them by a search box, and shows an empty state when nothing matches — with the list data fetched from the service layer and an offline state when the connection drops.
- **Expected output shape:** small widgets rendering state, a controller holding the logic, a written state and offline decision, loading, empty, and offline states seen working, and a widget test covering success, empty, loading, error, and offline.
- **Pass criteria:** the screen renders, loading, empty, and offline states have been seen working, the state decision is written down with its reason, and all tests pass.
- **Cost:** medium — one focused run, local only, no external calls.
- **Context:** ~1433 tokens to load the full skill; ~39 tokens descriptions-first.

## Done means

- [ ] The screen matches the spec: the right content, the right data, the right actions.
- [ ] The state and offline decisions are written down with the reason.
- [ ] Widgets render state; logic lives in controllers or services.
- [ ] Lists build lazily.
- [ ] The screen's test covers the success, empty, loading, error, and offline states, and all tests pass.
- [ ] The screen was checked on a real device, not only in the simulator.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass; spec gaps were raised, not hidden.
- [ ] The screen has been handed to code-review and not merged before its verdict.
