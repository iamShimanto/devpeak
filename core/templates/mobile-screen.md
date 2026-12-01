<!--
When to use: for one mobile screen — copy it, fill in the placeholders, and prove the screen in all four states.
When not to use: for a screen that is not built from a spec section; for a web page, use the component template instead.
-->

# <Screen name> — <app>

## Route

- Route name: `<route>`
- Entry points: <where the user comes from>
- Exit points: <where the user can go next>

## Layout

- Header: <title and actions>
- Content: <what the screen shows>
- Primary action: <the one action that matters>

## States

- Loading: <what the user sees while data loads>
- Content: <what the user sees when data arrives>
- Empty: <what a new user sees, and the first action offered>
- Error: <the message, and the retry>

## State

- Screen-local: <what only this screen holds>
- Server truth: <what comes from the server, and when it refreshes>
- Persisted: <what must survive a restart>

## Data

- Call: <endpoint, one call per screen>
- On failure: <the error state, not a blank screen>

## Test

- Content state: <what the test checks>
- Empty state: <what the test checks>
- Error state: <what the test checks>
