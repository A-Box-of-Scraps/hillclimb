# Release the version declared in hillclimb/pyproject.toml

- Status: open

## Problem

The Release workflow asks for a bump or a version override and rewrites the distribution after CI. For example, with
`0.2.0` in the project and `v0.2.0` already tagged, the default bump selects `0.2.1` even though that version was never
reviewed. A prerelease can also have different spellings in the tag and the archive's project metadata.

## Goal

Choose the version before review with `uv version --project hillclimb`. Publish that version without asking the
maintainer to choose it again.

## Acceptance criteria

- The manual Release workflow has no inputs. It still runs CI on main before publishing.
- Read the version from the distribution with uv. Do not infer it from tags or require the semver library.
- Reject an existing release tag or empty release notes before changing the changelog.
- Use the same version for the changelog, tag, archives and GitHub release. Mark Python prereleases such as `1.2.3rc1`
  as prereleases on GitHub.
- The release commit changes only the changelog. Ship the reviewed project and matching lockfile unchanged.

## Verification

Run the release tests in disposable repositories with stable and prerelease versions. Inspect the tag and archive, check
the shipped lock with `uv lock --check`, and exercise duplicate tags and missing notes without publishing. Run the
project gate.

## References

- [Release workflow](../../../.github/workflows/release.yml)
- [Distribution metadata](../../../hillclimb/pyproject.toml)
