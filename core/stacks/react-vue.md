# React/Vue

When to use React or Vue, how this studio uses them, and the mistakes to avoid. This is the stack doc the React/Vue lead and the React/Vue specialists work from — the conventions live here, the step-by-step work lives in the skills.

## When to use it

Use React or Vue when the product is a web application whose frontend is a single-page app talking to an API, or a set of interactive screens where the framework's component model earns its keep. React fits teams and codebases that already write React, and where the ecosystem — the testing tools, the component libraries, the hiring pool — matters. Vue fits teams that want the Composition API's explicit reactivity and single-file components, and where the app's shape maps cleanly onto Vue's model.

Do not reach for either for a purely static marketing site with no server data, or for a product whose pages are server-rendered and need little interactivity — in both cases the framework is weight without benefit. And do not build the same feature in both frameworks: one framework per feature, decided by the lead, written down.

The stack this doc assumes is the one the studio standardises on: React or Vue with TypeScript, Node, and a service layer behind the API for anything with heavy read/write load.

## Conventions

### One framework per feature

- The lead decides React or Vue per feature, on the feature's shape and the team's skill — with the reason written down. A feature built in both frameworks by accident is a feature the team maintains twice.
- Shared components are framework-specific: a React component is not reused in Vue, and a Vue component is not reused in React. What is shared is the design, the API contract, and the test shape — not the code.

### Components

- Every component is small and named after what it shows, not after where it sits. If you cannot describe a component in one plain sentence, split it.
- Components take plain props in and emit plain events out. A child that mutates its parent's data behind its back is a bug that only shows up in production.
- Shared UI lives in a shared component, not copied into every screen. When a pattern repeats twice, make it shared.

### State

- Decide the state shape in writing before building: what is local, what is shared, what is fetched from the server — and why.
- Server state is fetched and cached; client state stays local. Never mix the two in one store.
- Shared state is a cost, not a default. It holds only what two components genuinely need to share.

### Data fetching

- Data is fetched through the service layer, never by querying the database from a component and never by calling the project's own API route from its own page.
- Independent data is fetched in parallel. Sequential fetches that do not depend on each other are a waterfall.
- Every screen gets a loading state and an error state. A screen that only works when the data arrives instantly is not done.

### Forms and accessibility

- Every form field gets a label, errors appear next to the field that failed, and submitting shows a busy state.
- Every screen is usable by keyboard alone, with focus landing somewhere sensible after each action.
- Accessibility is asserted in tests, not checked by eye.

## Testing approach

- One feature per test run. Test the states, not just the happy path: loaded, empty, loading, and error — each one seen, not just written.
- Test what the user sees, not the implementation. A test that asserts on internal state breaks on every refactor and catches nothing.
- Mock data fetching at the service boundary. Never mock the framework's rendering to make a test pass.
- The full procedure is in the [react-patterns skill](../skills/react-patterns/SKILL.md) for React features and the [vue-patterns skill](../skills/vue-patterns/SKILL.md) for Vue features.

## Deployment notes

- Deploy the built app, not the source tree, and run the production build before shipping — a development build in production is a performance bug and a security risk.
- Environment values come from the deployment environment, never from code. Secrets, tokens, and server-only values never appear in client code or in the repository.
- A deploy is not done until the live site has been checked: the app loads, the screens render, the loading and error states behave, and the data is fresh where it must be fresh. A green build alone proves the build, not the deploy.
- Hashed assets are cached hard; the app shell and any data response are revalidated, never cached blindly.

## Common pitfalls

- Building the same feature in both frameworks by accident.
- Fetching data in an effect or a watcher that runs on every render or every change.
- Mutating props from a child component.
- Memoising everything with no measurement behind it.
- Putting server-only values in client code and wondering why the secret is visible in the browser.
- Skipping the loading and error states to save time, and shipping a screen that goes blank when the data is slow or fails.
- Copying a component into every screen instead of putting it in a shared component, so a fix in one screen never reaches the others.
