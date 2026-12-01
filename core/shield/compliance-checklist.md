# Compliance checklist — what a security review checks

The review (`python3 scripts/peak_security.py review --example <name>`)
runs these ten checks over one example. Each check is PASS, FAIL,
or N/A with a reason. Nothing is assumed met: a check passes only
on evidence the script can see.

| ID | Check | What it proves | How the script checks it |
| --- | --- | --- | --- |
| C1 | shield-clean | The example carries no hidden instruction, unsafe tool request, over-broad permission, unsafe default, silent network call, or secret. | `peak_shield.py --project` over the example, plus the full `studio-check.py` over its files: 0 BLOCK, 0 WARN. |
| C2 | env-documented | Every environment key the example reads is documented in `.env.example` with a placeholder value, so nobody has to guess — or commit a real one. | Every `process.env.X` / `os.environ` read in the example's code is looked up in `.env.example`. |
| C3 | threat-model-complete | The example's threats are written down, and every threat has a mitigation or an accepted risk naming an owner. | `THREAT-MODEL.md` is parsed: Assets, Actors, Entry points non-empty; every row of the Threats table has a mitigation or an accepted risk with an owner. |
| C4 | data-handling-documented | Personal data handling is stated, not implied: what is held, how long, how it is deleted. | `README.md` has a `## Data` section of at least two lines that says how the data is deleted. |
| C5 | auth-enforced | Protected routes refuse unauthenticated requests and accept a valid login. | Scripted pentest: GET each protected route without a token (want 401/403), then with a token (want 200). N/A when the example has no protected routes. |
| C6 | ownership-enforced | A user cannot read another user's resource; the owner can. | Scripted pentest: create a resource as one user, read it as another (want 403), read it as the owner (want 200). N/A when the example has no per-user resources. |
| C7 | input-safe | Injection-style input neither crashes the server nor comes back unescaped. | Scripted pentest: each probe is sent as its method (GET or POST, with a body where the manifest names one) — want a status under 500, the server still answering health afterwards, and the payload not echoed unescaped. N/A when the example takes no input. |
| C8 | headers-and-cookies | Responses carry the security headers, and any session cookie is HttpOnly. | Scripted pentest: the required headers are present on a response; every `Set-Cookie` seen at login carries HttpOnly. N/A when the example has no server. |
| C9 | signing-verified | The shipped content is the reviewed content: no skill or example file changed, went missing, or appeared unreviewed. | `peak_security.py verify` re-hashes every skill file and every example file against `core/shield/SIGNATURES.json`. Studio-level — run by `review-all`, not by a single-example review. |
| C10 | dependencies-audited | Nothing unreviewed installs: the example has no dependencies, or every dependency is pinned to an exact version. | `package.json` has no `dependencies` or `devDependencies`, or every version matches `N.N.N` exactly. |

## What the checklist does not cover

- **A live external penetration test.** The pentest here is scripted
  checks against a local server, from the example's own
  `PENTEST-TARGETS.json`. It proves the controls exist and behave;
  it does not prove no other hole exists. The `pentest-prep` skill
  covers booking a real external test.
- **Known-vulnerable versions.** The examples carry no dependencies,
  so there is nothing to audit for vulnerabilities. A real project
  with dependencies runs `dependency-audit` before every release.
- **Compliance with a named regulation.** The checklist proves the
  studio's own baselines (privacy, security, env discipline). A
  project that must meet a named regulation (GDPR, HIPAA, PCI DSS)
  records that as a gap for the `compliance-engineer` to own — the
  checklist never claims a regulation is met.

## When a check is N/A

N/A means the example has no such surface — a static page has no
protected routes (C5), no per-user resources (C6), and no server
(C8). N/A is not a pass and not a fail: it is recorded with its
reason, and the review still passes when every other check passes.
A check is never N/A because the evidence was hard to get.
