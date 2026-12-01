# Mobile

DevPeak's Mobile family is the cross-platform workflow for building
a mobile app: screens, navigation, state, forms, the API client,
offline sync, push, store listing, release, and the tests and
accessibility and performance checks that prove it. It is 16 skills,
in `core/skills/`, plus 12 templates in `core/templates/`.

## The crew

There is no separate mobile-engineer agent. The mobile crew is the
stack specialists from Phase 3 — `react-native-specialist` and
`flutter-specialist` (with their framework, testing, and deploy
specialists) — and the family wires to them. The stack deep-dives
stay in their stacks: `react-native-setup` and `flutter-setup` build
a screen the stack's way; the Mobile family adds the workflow
around it. A mobile-engineer agent must not exist — the validator
refuses it — so the family never gains a second owner.

## The workflow

One screen, in order:

1. `/mobile` — or the mobile-screen skill directly. The screen is
   built from the mobile-screen template: layout, then state, then
   data. Every screen has four states — loading, content, empty,
   error — and the empty state offers the first action. A screen
   that only handles the happy path is not finished.
2. `mobile-nav` — the navigation map names every screen, every
   route, the back behaviour for every flow, and the deep-link
   entries. A screen that navigates somewhere the map does not name
   will break when the map changes.
3. `mobile-state` — what lives where: screen-local, app-wide,
   server truth, persisted. One owner, one writer, no copies. The
   server is the truth; the phone is a cache.
4. `mobile-api-client` — one client for the whole app: auth attached
   once, retries for reads only, a timeout that fails fast, and an
   offline queue for writes. No screen talks to the network by hand.
5. `mobile-testing` — unit tests for the logic, widget tests for the
   screens in all four states, and device checks (font enlarged,
   rotation, a phone call mid-form, slow network) on an emulator or
   a real device.

## Offline first

`offline-sync` is the heart of the mobile story: the app keeps
working without a connection. Writes go into a queue the user can
see, the queue drains in order — once per write — on reconnect, and
a failed write stays queued with its error instead of being dropped.
The conflict rule is decided per record type before any conflict
happens (last write wins, server wins, or the user chooses) and is
written in the offline-sync plan. The proof run for Phase 10 shows
the queue draining in order, a failed write staying queued and
retrying cleanly, and a last-write-wins conflict resolved and
recorded — 10/10 tests with Node.

## Push, links, store, release

- `push-setup` — permission is asked at the moment the user
  understands why, never on first launch. Tokens are stored against
  the user and refreshed. Every notification opens the screen it is
  about. A refusal is recorded and respected.
- `mobile-notifications` — the reminders the app schedules itself:
  local reminders with an id that can be cancelled, a badge that
  counts unread things, grouped threads, and quiet hours. This is
  not push-setup — push arrives from the server, these are scheduled
  on the device — and a reminder is never sent by both.
- `deep-links` — every link lands on the right screen with validated
  parameters, or on a named fallback. A bad link never crashes. The
  missing-app case opens the store page.
- `store-listing` — screenshots of the real app, copy that says what
  the app does, and privacy answers that match the privacy audit.
- `app-release` — version named, gates green, staged rollout
  (5%, 25%, 100%) advancing only on green signals, a stop number
  set before the first stage, and a rollback version named and
  rehearsed.

## Quality on the phone

- `mobile-accessibility` — labels a screen reader can read,
  contrast against the numbers, text that survives enlargement,
  errors that do not rely on colour alone. Checked with VoiceOver
  or TalkBack on, not by looking at the screen.
- `mobile-performance` — a budget with numbers (startup, scroll,
  memory), measured on the slowest supported device, enforced as a
  release gate.
- `mobile-theming` — the theme from tokens, dark mode as a second
  palette of the same tokens, fixes landing in the theme so they
  reach every screen.
- `mobile-error-states` — every failure mode designed: plain
  message, retry the user can reach, crash reported to the team.

## Commands

- `/mobile` — build one screen in the project's mobile stack.
- `/team-mobile` — run the mobile crew for one screen: navigation
  and offline included.

## Honest limits

The mobile skills are written and statically validated (153/153
skills, 110/110 commands in the eval harness), and the screen logic
is executed with Node in the Phase 10 proof — but there is no React
Native or Flutter toolchain on this machine, and no mobile device
runtime here. A `.tsx` screen file is written, not executed or
typechecked, and the proof says so. A real device run — on a phone
or an emulator, with the device checks — still needs a machine that
has one.
