# Release standards

A release is a promise to users: this version works, and here is what changed. Releases are prepared deliberately, never rushed out the door.

## Changelog entry per release

- Every release has a changelog entry, written in plain language: what changed, what is new, what is fixed, and anything that breaks existing use.
- Why: users decide whether to upgrade from the changelog. An empty changelog tells them the team does not know what it shipped.
- The changelog is written before the release goes out, not reconstructed afterwards from memory. Memory forgets the breaking change; the changelog must not.

## Semantic versioning

- Versions follow semantic versioning: a major bump for breaking changes, a minor bump for new features, a patch bump for fixes. No exceptions, no "this one is small so it doesn't count".
- Why: users and tools read the version number to decide whether an upgrade is safe. A version that lies about breaking changes breaks trust and breaks builds.
- A breaking change is named in the changelog and in the release notes, with what to change to adapt.

## Rollback plan before deploy

- Every release has a rollback plan written before it deploys: how to get back to the previous version, and how long that takes.
- Why: a release that cannot be undone is a gamble. The rollback plan is decided calmly beforehand, not invented during an outage.
- No release goes out with a red shield scan. If the security or quality scan is red, the release waits until it is green — or the risk is written down, named, and accepted by a human.
- Why: a red scan ignored once becomes a red scan ignored always. The release gate only works if it sometimes says no.

## Release gate

- The release gate is `python3 scripts/peak_shield.py`, run by the `/release` command and by CI on every tag. A red Shield result blocks the tag: no version ships while the scan is red.
- Why: the studio does not ship what it would flag in a user's project. A gate that can be skipped quietly is not a gate.
- An exception is possible, and only in writing: what, why, for how long, who approved it — granted by the security-director, with an expiry. An exception with no expiry is not an exception, it is a hole.
- Why: exceptions are how a gate stays honest about the real world without becoming a rubber stamp.
