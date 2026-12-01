<!--
When to use: when a project needs a public page that tells security researchers exactly how to report a vulnerability and what to expect.
When not to use: do not use it for a general security review of a change (use security-review.md), or for the code of conduct (use code-of-conduct.md).
-->

# Security Policy — <Project name>

How to report a security vulnerability in <project name>, what is in scope, and how fast we respond.

## How to report a vulnerability

- <Report privately: the address or form, e.g. <security contact email> — never open a public issue for a vulnerability.>
- <What to include: the affected version, the steps to reproduce, the impact, and any proof of concept.>
- <Encryption: how to encrypt the report, if the project offers a key — otherwise say plainly that plain email is accepted.>

## What is in scope

| In scope | Out of scope |
| -------- | ------------ |
| <e.g. the project's own code and hosted service.> | <e.g. third-party services, social engineering, physical attacks.> |
| <e.g. authentication, authorisation, and data handling.> | <e.g. reports that need a victim to click a link without a real impact.> |

## What we ask of researchers

- <Do not access, modify, or delete other people's data.>
- <Do not disrupt the service: no denial-of-service testing, no spam, no brute force.>
- <Give us time to fix the issue before disclosing it publicly.>
- <Do not use the vulnerability for anything other than proving it exists.>

## Response timeline

| Stage | Target time |
| ----- | ----------- |
| Acknowledgement | Within <e.g. 2 business days> |
| Initial assessment | Within <e.g. 5 business days> |
| Fix or mitigation | <e.g. within 30 days for high severity, 90 days for low> |
| Public disclosure | <e.g. after the fix ships, or 90 days — whichever comes first> |

## Severity

<How severity is judged: e.g. CVSS, or the project's own scale — critical, high, medium, low — with one line for each level.>

## Supported versions

| Version | Supported |
| ------- | --------- |
| `<latest>` | Yes — security fixes only |
| `<previous>` | <Yes / No, and until when> |
| `<older>` | No |

## Safe harbour

<One or two sentences: good-faith research done within these rules will not lead to legal action or an account ban.>
