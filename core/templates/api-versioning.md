<!--
When to use: when one API is public or shared and its contract must change over time without breaking existing callers.
When not to use: for an internal-only API with one caller that deploys in lockstep — version it only when a second caller appears.
-->

# API versioning: <API>

This spec defines how one API, `<API>`, versions — URL versus header, the deprecation window, and the breaking-change rule.

## Versioning scheme

- Versions are carried by `<URL path, e.g. /api/v<n>/... | a header, e.g. X-API-Version: <n>>`; pick one, never both.
- Current version: `v<n>`; supported versions: `<list>`; the default when no version is given is `<default-behaviour>`.
- A request with an unknown version returns `<status, e.g. 400>` with code `<CODE>` and the list of supported versions.
- Version numbers are integers that only increase; there is no `v1.2`, no date-based version, no "latest" version string.

## What counts as breaking

- Breaking: removing or renaming a field or endpoint, changing a field's type, tightening a validation rule, changing a default.
- Not breaking: adding a new field, adding a new optional parameter, adding a new endpoint, loosening a validation rule.
- A breaking change is never shipped inside an existing version; it ships in a new version only.
- When in doubt, treat the change as breaking — a caller broken by surprise costs more than a version bump.

## Deprecation window

- A version is deprecated by announcing it in `<channel, e.g. the changelog and a Sunset header>` on `<date>`; it keeps working for `<duration, e.g. 6 months>` after that.
- Deprecated responses carry the header `<header, e.g. Sunset: <date>>` and, where the client can read it, a `Deprecation: true` marker.
- After the window ends, the old version returns `<status, e.g. 410 Gone>` with a message naming the current version.
- The deprecation schedule is recorded in `<where>`; a version is never removed early because its traffic "looks small".

## Supporting two versions

- Both versions run from `<one codebase with versioned handlers | separate handlers per version>`; the shared logic lives in `<shared-place>`.
- The new version's handler is written first, the old one stays untouched, and the two are tested independently.
- Data is stored version-free; version differences are translation at the edge, never separate tables per version.
- A bug fix lands in every supported version it affects, not only the newest one.

## Client guidance

- Clients pin a version explicitly; the docs tell them to, and the default (if any) is documented as temporary.
- The changelog entry for a new version lists every breaking change, the old behaviour, and the new behaviour, with an example.
- A migration guide exists at `<location>` for each breaking version, with before-and-after requests.

## Tests to write

- The same operation on the old and new versions returns each version's documented shape.
- A deprecated version still works and carries the Sunset header; an removed version returns `410`.
- An unknown version returns the documented error, and a breaking change never appears in the old version's tests.
