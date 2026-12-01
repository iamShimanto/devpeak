<!--
When to use: when cutting one release — the ordered steps, the gates that must pass, and the sign-off that ships it.
When not to use: do not use it for a single deploy of an already-cut release (use deploy-checklist.md), or for the release notes themselves (use release-notes.md).
-->

# Release Checklist — <Version>

The checklist for cutting release <version> of <project name>. Work it in order; a gate that fails stops the release.

## Release info

- **Version:** <e.g. 1.4.0>
- **Release date:** <YYYY-MM-DD>
- **Release owner:** <Name.>
- **Branch:** <Release branch, e.g. release/1.4.0.>
- **What ships:** <One line per feature, fix, or breaking change in this release.>

## Before the cut

- [ ] <All planned changes merged, and the branch is frozen — no new work lands after this point.>
- [ ] <Changelog entry written for this version (see changelog.md).>
- [ ] <Version number bumped in every place it appears.>

## Gates — all must pass

| Gate | Command or check | Result |
| ---- | ---------------- | ------ |
| Tests | `<test command>` | <Pass / Fail> |
| Lint and types | `<lint command>` | <Pass / Fail> |
| Build | `<build command>` | <Pass / Fail> |
| Security scan | <Shield or dependency scan> | <Pass / Fail> |

## Cut the release

1. <Tag the release: the exact command, e.g. `git tag v<version>`.>
2. <Build the release artefact, and record its checksum.>
3. <Publish the artefact to <registry or store>.>
4. <Publish the release notes.>

## Verify the release

- [ ] <Install or download the published artefact fresh, and run its smoke check.>
- [ ] <Confirm the published version number matches the tag.>

## Rollout

- <Rollout plan: who gets it first, in what order, and what signal lets the next stage start.>
- <Rollback trigger: the signal that stops the rollout — see rollback-plan.md.>

## Sign-off

| Role | Name | Signed | Date |
| ---- | ---- | ------ | ---- |
| <e.g. Release owner> | <Name> | <Yes / No> | <Date> |
| <e.g. Quality lead> | <Name> | <Yes / No> | <Date> |

## After the release

- [ ] <Announce the release in <channel>.>
- [ ] <Watch the first <period> of errors and usage for regressions.>
