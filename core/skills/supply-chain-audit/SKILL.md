---
name: supply-chain-audit
description: Audit the supply chain: lockfiles, package sources, provenance, and build integrity; use it when the build changes and before every release.
invoked-by: both
cost: high
---

## Purpose

A supply-chain audit reads everything a build pulls in before the project's own code runs: the lockfile, the package sources, the provenance of each package, and the build steps that fetch things. A build that fetches from an unverified address, or installs a version nobody pinned, is a build an attacker can steer. The audit proves the build installs exactly what was reviewed — nothing more, nothing added at build time.

## Inputs

- The lockfile and the manifests it must match.
- The package sources: registries, mirrors, and any direct addresses.
- The build steps: what the build fetches, and when.
- The pinning policy for tools and toolchains.

## Steps

1. Verify the lockfile matches the manifests. Drift means the last review no longer describes what installs.
2. Check every package source: registry only, or a named mirror. A direct address the team did not name is a finding.
3. Check provenance where it exists: signatures, attestations, and the publisher of each package.
4. Check the build steps: nothing fetched at build time without a pin; nothing downloaded and run in one motion.
5. Check the toolchains: pinned versions for the tools that build, test, and release.
6. Write each finding with its source, its risk, and its fix.

## Outputs

- A lockfile verdict: matches, or drifted with the diff.
- A source list: every address the build touches, named and justified.
- Findings with fixes, per source and per step.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The registry is trustworthy." | Trust in the registry does not cover a package nobody pinned, or a step that fetches elsewhere. |
| "The build has always worked." | A build that works is not a build that is verified; the audit checks what it installs, not whether it runs. |
| "Pinning everything is slow." | Pinning is what makes the reviewed build the shipped build; unpinned is unreviewed. |

## Red flags

- A lockfile missing, or drifted from the manifests.
- An install from an unverified address.
- A package with no provenance and no review.
- A build step fetching at build time with no pin.
- A toolchain with no pinned version.

## Golden run

- **Input:** a project whose lockfile drifted from its manifest, plus a build step fetching an installer from an address nobody named.
- **Expected output:** both flagged: drift named with the diff, the unnamed address flagged with its fix (pin it or remove it); provenance checked for the rest.
- **Pass criteria:** lockfile verified, every source named and justified, every build fetch pinned, findings have fixes.
- **Cost:** high — one full build read, source by source.
- **Context:** ~800 tokens to load the full skill; ~35 tokens descriptions-first.

## Done means

- [ ] Lockfile verified against the manifests.
- [ ] Every package source named and justified.
- [ ] Provenance checked where it exists.
- [ ] Every build fetch pinned.
- [ ] Toolchains pinned.
- [ ] Findings written with source, risk, and fix.
