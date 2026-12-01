---
name: react-native-setup
description: Build one React Native screen the standard way — screen, navigation, state, and data fetching — with a test; use it when the spec calls for a screen in React Native.
invoked-by: model
cost: medium
---

## Purpose

A React Native screen is a screen, a navigation entry, a state shape, and a data flow — and if any of those is missing, the screen is half built. This skill builds exactly one screen per run: its component, its navigation, its state, and its data fetching, with a test that proves it behaves. If the spec lists three screens, run it three times.

Where this skill overlaps with build-page, it does not repeat it: build-page owns the page shape, and this skill owns the mobile shape around it — navigation, lists, offline behaviour, and the states a phone user actually sees. One run may call on both, but each owns its own part.

## Inputs

- The approved spec section for this screen: what it shows, what the user can do, and what data it needs.
- The data the screen needs, and which API provides it.
- The project's existing screens, navigation, and conventions, so the new screen fits the app instead of inventing its own.
- The offline decision for the screen, if the lead has already made it.

## Steps

1. Read the spec section for the screen. Note what it shows, what the user can do, what data it needs, and what happens when the data fails or the connection drops. If the purpose or the data source is unclear, stop and raise it — do not invent a screen shape.
2. Decide the navigation: where the screen sits in the flow, how the user reaches it, and the deep link that opens it. A screen with no link is a screen support cannot send a user to.
3. Decide the state shape, in writing, before building: what is local, what is shared, what is fetched — and what the screen shows with no connection. Record the decision so a later reader can tell whether offline behaviour is by design or by accident.
4. Build the screen as small components with plain props. Lists virtualise and paginate; a list that renders every row at once is a performance bug that only shows up with real data.
5. Fetch the data through the service layer, with loading, empty, error, and offline states the user can see. A screen without an offline state shows a blank screen exactly when the user most needs information.
6. Build the form, if the screen has one, keyboard-aware and validated on both layers: the client for feedback, the server for truth.
7. Write the test for the screen, as the react-native-testing-specialist defines 'tested': the success case, the empty case, the loading, error, and offline states seen working, and the navigation. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping.
8. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test. Check the screen on a real device, not only in the simulator.
9. Hand the screen to code-review with the spec section, the state decision, and the test results attached. Do not merge, and do not start the next screen, until the review verdict is in.

## Outputs

- One complete screen: its components, navigation, state, and data fetching.
- A written state and offline decision for the screen, with the reason.
- A test covering the screen's states and navigation, handed to code-review with the test results attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The screen works in the simulator, that is enough | Performance on a simulator is not performance — the screen must be checked on a real device |
| Offline can be added later | Later rarely comes, and a screen without an offline state shows a blank screen when the connection drops |
| The list is small, it does not need to virtualise | It is small with ten rows in development and falls over with ten thousand in production |
| Client-side validation is enough | A client-only check is not a check — the server validates for truth |

## Red flags

- A screen has no loading, empty, error, or offline state, or they were never seen working.
- A list renders every row at once.
- A screen has no deep link.
- A form validates on the client only.
- The screen was checked in the simulator only, never on a real device.
- Data is fetched in a loop instead of through the service layer.

## Golden run

- **Brief/input:** the spec asks for a screen that lists items, filters them by a search box, and shows an empty state when nothing matches — with the list data fetched from the service layer and an offline state when the connection drops.
- **Expected output shape:** small components with plain props, a virtualised list, a written state and offline decision, loading, empty, and offline states seen working, a deep link, and a test covering success, empty, loading, error, and offline.
- **Pass criteria:** the screen renders, loading, empty, and offline states have been seen working, the state decision is written down with its reason, the deep link opens the screen, and all tests pass.
- **Cost:** medium — one focused run, local only, no external calls.
- **Context:** ~1532 tokens to load the full skill; ~41 tokens descriptions-first.

## Done means

- [ ] The screen matches the spec: the right content, the right data, the right actions.
- [ ] The state and offline decisions are written down with the reason.
- [ ] Lists virtualise and paginate.
- [ ] The screen's test covers the success, empty, loading, error, and offline states, and all tests pass.
- [ ] The deep link opens the screen.
- [ ] The screen was checked on a real device, not only in the simulator.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass; spec gaps were raised, not hidden.
- [ ] The screen has been handed to code-review and not merged before its verdict.
