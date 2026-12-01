<!--
When to use: every time the security-review skill reviews a change — copy this report and fill it in as the review runs.
When not to use: for a change with no user input, no auth, no data, and no dependency change (say so in one line instead).
-->

# Security review: <change>

## Scope

- Change: <what is being reviewed — diff or PR link>.
- Surfaces touched: <routes, inputs, auth, data, dependencies — each one named, none assumed safe>.

## Checks

| Check | Result | Note |
| --- | --- | --- |
| Auth on every route that needs it | pass / fail | <which routes were checked> |
| Input validated before use | pass / fail | <where validation lives> |
| No secrets, tokens, or passwords in the change | pass / fail | <never repeat a secret here — say the file and line only> |
| No user input in queries, shell, or rendered pages without escaping | pass / fail | <how each sink was checked> |
| Dependencies: no known-vulnerable version added | pass / fail | <what was checked, and the result> |
| Error messages leak no internals | pass / fail | <an example of a safe message> |

## Findings

- Blocking: <each blocking finding with a file and a line, and the concrete fix — or "none">.
- Major: <each major finding, or "none">.
- Minor: <each minor finding, or "none">.

## Verdict

- APPROVED / BLOCKED — <one sentence giving the reason; BLOCKED means the same thing as NEEDS CHANGES in the shared review vocabulary — the change does not merge until the blocking findings are fixed>.
- Re-review needed after fixes: yes / no.
