---
name: mobile-screen
description: Build one mobile screen the standard way — layout, state, data fetching, and a test — in the project's mobile stack; use it when the spec calls for a screen in the app.
invoked-by: both
cost: medium
---

## Purpose

A mobile screen is a small surface with hard limits: a narrow viewport, a thumb for input, and a user who leaves after two seconds of confusion. Mobile-screen builds one screen from the mobile-screen template — layout first, then state, then data — so the screen is usable before it is finished, not after.

The screen is built in the stack the project chose, React Native or Flutter, and it is never built in both. A screen that works on one stack and is copied to the other by hand is two screens to maintain, and this skill keeps it to one.

## Inputs

- The spec section for the screen, with what it shows and what it does.
- The project's mobile stack: React Native or Flutter.
- The navigation map, so the screen knows where it sits and where it can go.
- The data the screen needs, and where that data comes from.

## Steps

1. Read the spec section and the navigation map; name the screen's route, its entry points, and its exit points before writing anything.
2. Lay the screen out from the mobile-screen template: header, content, primary action, and the states it can be in — loading, content, empty, error.
3. Wire state with the mobile-state skill: what is local, what comes from the server, and what survives a restart.
4. Wire data fetching with the mobile-api-client skill: one call per screen, a loading state while it runs, and an error state when it fails.
5. Add the navigation the map promises — back behaviour, deep-link entry, and the next screen — and check each one by hand.
6. Cover the screen with a test from the mobile-testing skill: the content state, the empty state, and the error state, and watch the test pass.

## Outputs

- A screen in the project's mobile stack, built from the template.
- Navigation that matches the map, in both directions.
- A test covering the content, empty, and error states, passing.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The screen works, the empty state can wait." | A screen with no empty state shows a blank page to a new user; the empty state is part of the screen, not a polish task. |
| "We can build it for both stacks now, it is only one screen." | Two stacks means two screens to maintain and two sets of bugs; the project chose one stack, and the screen is built in that one. |
| "The error state is an edge case." | A failed fetch is the most common state on a phone — bad signal, no signal, a slow server. A screen without an error state is a screen that breaks in the user's hand. |

## Red flags

- The screen is built in both stacks, or in neither — copied by hand.
- No loading, empty, or error state — the screen only handles the happy path.
- Navigation that only works forward, or a back button that leaves the app.
- Data fetched without a loading state, so the screen flashes empty first.
- No test, or a test that only covers the content state.

## Golden run

- **Input:** A loans list screen in a React Native app: the spec, the navigation map, and an endpoint that returns the user's loans.
- **Expected output:** A loans screen with loading, content, empty, and error states; navigation to the loan detail and back; a test covering all three states.
- **Pass criteria:** The screen renders in all four states, navigation works both ways, and the test passes.
- **Cost:** medium — layout, state, data, navigation, and a test for one screen.
- **Context:** ~1029 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] The screen is built in the project's chosen stack, not both.
- [ ] Loading, content, empty, and error states all exist.
- [ ] Navigation matches the map, forward and back.
- [ ] Data comes through the mobile API client, one call per screen.
- [ ] A test covers the content, empty, and error states, and it passes.
- [ ] The screen came from the mobile-screen template, and any change to the template is named.
