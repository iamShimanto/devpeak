<!--
When to use: before any version moves, to list what the upgrade must handle.
When not to use: when no version is moving; as the upgrade plan itself (this report feeds upgrade-scan, it is not the plan).
-->

# Changelog scan: <Library or tool>

Range: <version in use> → <target version>
Checked: <YYYY-MM-DD>
Source: <changelog or release notes URL>

## Breaking changes

| Version | Change | Touches this project |
| ------- | ------ | -------------------- |
| <version> | <what changed> | <yes — where / no — not applicable> |

## Deprecations

| Version | Deprecated | Removal version |
| ------- | ---------- | --------------- |
| <version> | <what is deprecated> | <version, or "not stated"> |

## Behaviour changes

- <Change that could change a test result> — <version>

## Migration notes

- <Note, as the project itself publishes it> — source: <URL>
- <Third-party note, marked as third-party> — source: <URL>

## Not applicable

- <Breaking change that does not touch this project, named so the check is visible>
