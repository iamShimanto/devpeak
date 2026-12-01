<!--
When to use: once, per project, to fix how the API and the releases are versioned — the rules, the deprecation windows, and what counts as a breaking change.
When not to use: do not write a new one per release; this is the standing policy every release follows. If the policy changes, update this file and note the date.
-->

# Versioning policy — <Project>

<One or two sentences: what this policy covers — the API, the releases, or both — and who owns it.>

## Release versioning

- Scheme: <e.g. Semantic Versioning — MAJOR.MINOR.PATCH>
- MAJOR: <breaking changes only>
- MINOR: <new features, backward compatible>
- PATCH: <bug fixes only>
- Pre-release: <e.g. -alpha, -beta, -rc.N — never shipped to production>

## API versioning

- Versioned by: <e.g. URL path /v1/, /v2/>
- New version when: <e.g. a field is removed or renamed, or a behaviour changes>
- Old version support: <e.g. supported for <N> months after the new version ships>

## Deprecation windows

| Change | Notice | Sunset |
| ------ | ------ | ------ |
| <e.g. removing a field> | <e.g. 90 days> | <e.g. the next MAJOR> |
| <e.g. removing an endpoint> | <e.g. 90 days> | <e.g. the next MAJOR> |

## What counts as a breaking change

- <Breaking 1 — e.g. removing or renaming a field or endpoint>
- <Breaking 2 — e.g. changing a field's type or meaning>
- <Breaking 3 — e.g. tightening validation so previously valid requests fail>

## What is never a breaking change

- <Non-breaking 1 — e.g. adding a new optional field>
- <Non-breaking 2 — e.g. adding a new endpoint>

## How a breaking change ships

<The process: announced in the changelog <N> days ahead, the deprecation header or notice clients see, the migration guide, and the owner who signs it off.>
