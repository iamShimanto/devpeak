# Flutter

When to use Flutter, how this studio uses it, and the mistakes to avoid. This is the stack doc the Flutter lead and the Flutter specialists work from — the conventions live here, the step-by-step work lives in the skills.

## When to use it

Use Flutter when the product is a mobile app that must ship on both platforms from one codebase, with a custom interface that should look the same on both, and where the team's Flutter skill is real. It fits apps whose screens are lists, forms, and flows over an API — the shape of most of the work this studio builds.

Do not reach for it for an app whose core is heavy native work, or for a team that does not know the framework and has no room to learn it properly. A Flutter app written without its idioms — widgets that fetch their own data, state scattered across screens — is worse than an app in a framework the team knows.

The stack this doc assumes is the one the studio standardises on: Flutter with Dart, an API behind it, and a service layer for anything with heavy read/write load.

## Conventions

### Widgets render state

- Widgets render state; they do not fetch it. Logic lives in a controller or a service the widget calls. A widget that calls the network is a widget nobody can test.
- Widgets are small and named after what they show. If you cannot describe a widget in one plain sentence, split it.

### State

- One state management approach for the whole app, decided once by the lead, with the reason written down. Two approaches in one app is two apps sharing a name.
- Decide the state shape in writing before building: what drives each widget, where the state lives, and what the screen shows with no connection.

### Lists and forms

- Lists build lazily. A list that renders every row at once is a performance bug that only shows up with real data.
- Forms are keyboard-aware, validated on both layers — the client for feedback, the server for truth — with errors next to the field that failed.

### Navigation

- Every screen the user can reach by navigation can also be reached by a deep link.
- Navigation state is explicit. A flow that depends on the back stack being exactly right is a flow that breaks on the first deep link.

### Platform channels

- A platform channel exists only where the framework genuinely cannot do the job, and it lives behind a small, tested boundary with a fallback when the channel is unavailable.

## Testing approach

- Widget tests pump a widget and assert what the user sees. Integration tests drive a whole flow on a device.
- Golden tests catch layout changes the eye would miss — and a golden image is updated only after a human has looked at the image.
- Every screen gets its states tested: loaded, empty, loading, error, and offline where the spec asks for it.
- Check on a real device, not only in the simulator.
- The full procedure is in the [flutter-setup skill](../skills/flutter-setup/SKILL.md).

## Deployment notes

- Version and build number move on every release.
- Signing keys never live in the repository. A committed key is a key that has to be revoked.
- Never submit a build that was not checked on a real device.
- A release is not done until it has been checked on a real device: the app installs, opens, logs in, and the screens that changed behave.

## Common pitfalls

- Widgets that fetch their own data.
- Rebuilding the whole widget tree on every keystroke.
- Two state management approaches in one app.
- Skipping the offline state.
- Updating a golden image without looking at the image.
- Testing in the simulator only, never on a real device.
- Putting secrets in the app bundle.
