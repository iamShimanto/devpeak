<!--
When to use: before every deploy and whenever a variable is added or changed — copy it, check every required value against the target, and file the green audit with the release.
When not to use: as a one-time check; the audit runs before every deploy, and again after any fix.
-->

# Environment audit — <service> — <target> — <YYYY-MM-DD>

## Required values

| Value | Shape | Set on target | What breaks without it |
| --- | --- | --- | --- |
| <NAME> | <URL / key / number / flag> | set / missing / wrong shape | <start fails / feature fails> |
| <NAME> | <URL / key / number / flag> | set / missing / wrong shape | <start fails / feature fails> |

## Missing or wrong

| Value | State | Owner | Date to fix |
| --- | --- | --- | --- |
| <NAME> | missing / wrong shape | <name> | <date> |

## Secret check

- [ ] No committed environment file in the repository.
- [ ] No real value in any example file — placeholders only.
- [ ] No secret in the image, the config files, or the workflow files.
- [ ] Every secret arrives through the environment or the secret store.

## Result

- **Audit:** green / red
- **Re-run after fixes:** <date and result>

