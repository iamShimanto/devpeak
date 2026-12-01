# Next.js

When to use Next.js, how this studio uses it, and the mistakes to avoid. This is the stack doc the Next.js lead and the Next.js specialists work from — the conventions live here, the step-by-step work lives in the skills.

## When to use it

Use Next.js when the product is a web application with server-rendered pages, a mix of public and signed-in routes, and data that changes often enough to need revalidation but not so often that a single-page app with a separate API is simpler. It fits dashboards, content sites with logged-in areas, marketplaces, and admin tools — the shape of most of the work this studio builds.

Do not reach for it for a purely static marketing site with no server data, or for a product whose frontend is genuinely a single-page app talking to an API owned by someone else. In both cases the framework is weight without benefit.

The stack this doc assumes is the one the studio standardises on: Next.js with the App Router, React, TypeScript, and Node, with PostgreSQL behind the service layer for anything with heavy read/write load.

## Conventions

### App Router

- Every route lives under `app/`, with folders for routes and route groups for grouping without changing the URL. Shared UI goes in the shared layout, not copied into every page in the group.
- Every route has a `loading` state and an `error` state. A route without them shows a blank screen exactly when the user most needs information.
- Route groups organise the app — the account area, the public pages, the admin area — without adding segments to the URL.

### Server Components first

- Pages and layouts are Server Components by default. A client component exists only where a piece genuinely needs interactivity, a browser API, or local state, and the boundary is pushed down to the smallest interactive leaf — never the whole page.
- Data is fetched in Server Components, through the service layer. A page never queries the database directly, and never calls the project's own API route when it could call the service directly — the API route exists for outside callers.
- Independent data is fetched in parallel. Sequential fetches that do not depend on each other are a waterfall.
- Only plain, serialisable data crosses from a Server Component to a client component. No functions, no class instances, no server-only values.

### Built-ins first

- Images use the image component, never a raw image tag where the image component fits. Every image gets meaningful alternative text; decorative images get empty alternative text.
- Internal navigation uses the link component, never a plain anchor.
- Web fonts use the font component.
- Page metadata uses the Metadata API. Every route gets its own title and description; a route that inherits the site default by accident is unfinished.
- Follow the current official docs for the framework — not what you remember from an older version — and use the latest stable version of the framework and each dependency.

### Streaming and suspense

- Slow parts of a page sit behind suspense boundaries so the shell and the fast parts show first and the slow parts fill in. A page that waits for everything before showing anything has not been finished.
- A loading state matches the page it belongs to; a generic spinner on a page that could show its own skeleton is a missed chance, not a blocker.

### Forms and accessibility

- Every form field gets a label, errors appear next to the field that failed, and submitting shows a busy state.
- Every page is usable by keyboard alone, with focus landing somewhere sensible after each action.
- Accessibility is asserted in tests, not checked by eye.

## Caching and revalidation

Decide caching per route, in writing, before building it. The default is neither "cache everything" nor "cache nothing" — it is a decision with a reason, recorded in the route's notes.

- **Static** for pages whose data rarely changes: public content, marketing pages, help pages. Rebuild or revalidate on a schedule the spec agrees.
- **Dynamic** for pages that must show fresh data on every visit: a signed-in dashboard, a page that depends on the current user, anything with data that changes between visits.
- **Revalidated** for pages that are mostly stable but must refresh on a specific event: revalidate when the underlying data changes — a save, a publish, an admin action — not on a timer that guesses.
- Never cache a page that shows one user's data and serve it to another user. If a route depends on who is asking, it is dynamic.
- When a caching decision turns out wrong — a page is stale, a dashboard is slow — change the decision and write down why, in the same change. Do not quietly flip it.

## Testing approach

- One page or one route handler per test run. Test the states, not just the happy path: loaded, empty, loading, and error — each one seen, not just written.
- Mock data fetching at the service boundary. Never mock the framework's routing, rendering, or caching to make a test pass, and never mock the database into a test that claims to cover the data path.
- Route handlers are tested against their contract: response shape, status code, and every error case, with the project's agreed error shape.
- Accessibility assertions live inside the page tests: labels, alternative text, and keyboard-reachable controls.
- The full procedure is in the [nextjs-testing skill](../skills/nextjs-testing/SKILL.md). The route-building procedure, including the caching decision and the test, is in the [nextjs-app-router skill](../skills/nextjs-app-router/SKILL.md).

## Deployment notes

- Deploy the built application, not the source tree, and run the production build before shipping — a development build in production is a performance bug and a security risk.
- Environment values come from the deployment environment, never from code. Secrets, tokens, and server-only values never appear in client code or in the repository.
- A deploy is not done until the live site has been checked: the routes render, the loading and error states behave, and the data is fresh where it must be fresh. A green build alone proves the build, not the deploy.
- Cache headers and revalidation only work if the deployment serves them — confirm on the live origin that a revalidated route actually refreshes after its trigger.

## Common pitfalls

- Making a whole page a client component for the sake of one interactive widget. Split the widget out and keep the page on the server.
- Fetching data in a client component that a Server Component could have fetched, then adding a loading spinner to hide the waterfall.
- Calling the project's own API route from its own page instead of calling the service directly — a needless round trip that also couples the page to the HTTP layer.
- Caching a signed-in page and serving one user's data to another.
- Using a raw image tag or a plain anchor where the built-in component fits, and losing the performance and layout stability the built-in gives.
- Skipping the loading and error files to save time, and shipping a route that goes blank when the data is slow or fails.
- Copying a layout into every page in a group instead of putting it in the shared layout, so a fix in one page never reaches the others.
- Passing server-only values to a client component and wondering why the secret is visible in the browser.
