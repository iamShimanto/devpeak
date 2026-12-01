# Frontend code

These rules apply to every page, component, and client-side file in the project. They sit alongside the coding standards: the same naming, small-function, and readability rules apply here, and these rules add the ones that only make sense on the frontend.

## Server Components first

- Render on the server by default. A component becomes a client component only when it needs interactivity the server cannot do — a form, a toggle, a live update.
- Why: server rendering keeps the page fast, keeps data fetching close to the data, and keeps client JavaScript small. A page that is a client component for the sake of one widget pays the cost on every visit.
- When one interactive widget forces a client boundary, split that widget out and keep the rest of the page on the server.

## Built-ins before raw tags

- Use the framework's built-in image component for every image and its built-in link component for every in-app link. Never a raw image tag or a raw anchor for navigation inside the app.
- Why: the built-ins exist for performance, layout stability, and correct prefetching. A raw tag opts out of all three for no gain, and the difference shows up as layout shift and slow navigation.
- The same rule covers metadata, fonts, and scripts: use the framework's own handling before reaching for a hand-rolled alternative or a new dependency.

## No secrets in client code

- Client code must never contain a secret, token, password, or key. Anything the browser can read is public, by definition.
- Why: client bundles ship to every visitor. A key hidden in client code is a key handed out, and rotating it after the fact does not un-publish it.
- Anything that needs a secret happens on the server — in a route handler or a server action — and the client only ever sees the result.

## Accessible by default

- Every image carries meaningful alternative text; decorative images carry empty alternative text so assistive technology skips them.
- Why: alternative text is the page for someone who cannot see the image. Missing text is missing content, not a cosmetic gap.
- Every form field has a label, every error appears next to the field that failed, and submitting shows a visible busy state.
- The page must be fully usable by keyboard alone: every control reachable by tab, focus visible, and focus landing somewhere sensible after each action.

## Small components, one job

- One component, one job — the same rule as functions, applied to markup. If a component renders two unrelated things, split it.
- Why: small components are easier to reuse, easier to test, and easier to replace when the design changes.
- Prefer the project's existing components and layout before adding a new one. A page that looks different from the rest of the app is a bug, even if it works.
- Keep data fetching out of presentational components: a component receives its data as props and renders it. Fetching belongs in the page or the service layer.

## Loading, error, and empty states

- Every page that loads data has a loading state, an error state, and an empty state — and each one has been seen working, not just written.
- Why: data is slow, data fails, and lists are empty. A page without these states shows a blank screen exactly when the user most needs information.
- A form that fails silently is a bug, not a missing polish item. Say what went wrong and what the user can do next.
