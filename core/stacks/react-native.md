# React Native

When to use React Native, how this studio uses it, and the mistakes to avoid. This is the stack doc the React Native lead and the React Native specialists work from — the conventions live here, the step-by-step work lives in the skills.

## When to use it

Use React Native when the product is a mobile app that must ship on both platforms from one codebase, and where the team's React skill transfers directly. It fits apps whose screens are lists, forms, and flows over an API — the shape of most of the work this studio builds.

Do not reach for it for an app whose core is heavy native work — intensive graphics, custom hardware, or platform-specific behaviour that would live mostly in native modules. In that case the shared code is a thin shell over two native apps, and the framework is weight without benefit.

The stack this doc assumes is the one the studio standardises on: React Native with TypeScript, an API behind it, and a service layer for anything with heavy read/write load.

## Conventions

### Shared versus platform

- What is shared stays shared. What is genuinely different per platform is split cleanly and named — never hidden inside a shared file where nobody can find it.
- Decide shared versus platform in writing before building, for every feature that differs per platform.

### Screens

- Screens are small and named after what they show. A screen that does three jobs is three screens hiding in one file.
- Every screen gets a loading state, an empty state, and an error state — and an offline state where the spec asks for one.
- Every screen the user can reach by navigation can also be reached by a deep link.

### Lists and forms

- Lists virtualise and paginate. A list that renders every row at once is a performance bug that only shows up with real data.
- Forms are keyboard-aware, validated on both layers — the client for feedback, the server for truth — with errors next to the field that failed.

### Data and offline

- Data is fetched through the service layer, never by querying the database from a screen.
- Decide offline behaviour in writing before building: what works with no connection, what waits, and what syncs when the connection returns.

### Native modules

- A native module exists only where the framework genuinely cannot do the job, and it lives behind a small, tested boundary with a fallback when the module is unavailable.

## Testing approach

- Test what the user sees, not the implementation. A test that asserts on internal state breaks on every refactor and catches nothing.
- Every screen gets its states tested: loaded, empty, loading, error, and offline where the spec asks for it.
- Check on a real device, not only in the simulator. Performance on a simulator is not performance.
- The full procedure is in the [react-native-setup skill](../skills/react-native-setup/SKILL.md).

## Deployment notes

- Version and build number move on every release. A release with yesterday's number is a release nobody can tell apart from yesterday's.
- Over-the-air updates never change native code or permissions. What needs the store goes through the store.
- Never submit a build that was not checked on a real device. A simulator check is not a device check.
- A release is not done until it has been checked on a real device: the app installs, opens, logs in, and the screens that changed behave.

## Common pitfalls

- Rendering every row of a list at once.
- Skipping the offline state, and shipping a screen that goes blank when the connection drops.
- Hiding a platform difference inside a shared file.
- Adding a native module the framework already covers.
- Validating on the client only.
- Testing in the simulator only, never on a real device.
- Putting secrets in the app bundle. Tokens come from the login flow, never from code.
