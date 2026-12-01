<!--
When to use: every time the build-component skill builds a reusable component — copy this scaffold and replace <Component> with the real name.
When not to use: for a page (use the build-page skill instead); for a form (use the form template instead); for a component that is only ever used once on one page — inline it there instead.
-->

# Component scaffold: <Component>

This is a scaffold, not working code. Replace every `<Component>` placeholder with the component's real name, fill in each TODO, and delete the guidance notes as you go. The build-component skill walks through these parts in order.

> Note: if the project runs `.ts` directly under Node's type stripping, use only erasable TypeScript — no parameter properties, enums, or namespaces. Node rejects those at load time even though `tsc` accepts them.

## Layout

```
components/<Component>/
  <Component>.tsx   # the component — props in, UI out, one job
  <Component>.test.tsx  # tests — typical props, empty or missing content, each state
  README.md         # usage note — what it does, its props, and an example
```

## Props — <Component>.tsx

```tsx
// TODO: define the props for <Component>.
// - List every prop with its type.
// - Mark which props are required and which are optional, with defaults.
// - Props are the whole interface: no hidden behaviour, no global state
//   the caller cannot see, no side effects on render.
// - Keep the prop list small. If it keeps growing, the component is
//   doing more than one job — split it.
```

## Component — <Component>.tsx

```tsx
// TODO: the component itself.
// - One job, stated in one sentence at the top.
// - Server Component by default; client component only if it genuinely
//   needs interactivity, browser APIs, or local state — and say why.
// - Handle each state that applies: normal, loading, empty, error, disabled.
// - Long, short, and missing content must all render gracefully.
// - Use the framework's built-in image component for images and the
//   built-in link component for navigation — never a raw image tag or
//   anchor for in-app navigation.
// - Every interactive element must be keyboard-reachable with visible focus.
// - Style with the project's existing system. Do not invent a new colour,
//   spacing, or font size inside the component.
```

## Test — <Component>.test.tsx

```tsx
// TODO: one test per case, plus:
// - one test rendering with typical props,
// - one test with empty or missing content,
// - one test for each state the component has (loading, empty, error, disabled),
// - no test that only checks the happy path with perfect mock data.
```

## Usage note — README.md

```md
<!-- TODO: a short usage note for <Component>. -->
<!-- - What it does, in one sentence. -->
<!-- - Its props, with required versus optional and the defaults. -->
<!-- - A minimal example showing how a page imports and uses it. -->
<!-- - Which states it has, and when each one appears. -->
```

## Done means

- [ ] The component does exactly one job.
- [ ] Props are clear, minimal, and documented.
- [ ] Loading, empty, error, and disabled states exist where they apply.
- [ ] The component renders at mobile, tablet, and desktop widths.
- [ ] Every interactive element is keyboard-reachable.
- [ ] Tests cover the typical case, the empty or missing case, and every state.
- [ ] Lint and type checks pass, and the component has been handed to code-review.
