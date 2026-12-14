# Preserve consumer changes across an upgrade

- Status: resolved

## Problem

Copying a new distribution over an installation can silently replace a
consumer's gate or templates. A clean install cannot reveal such a loss.

## Goal

Demonstrate a manual upgrade from a real earlier revision while preserving
the consumer's work and verification policy.

## Acceptance criteria

- Start from the recorded revision, compare it with both the consumer and
  candidate, and distinguish local edits from upstream changes.
- Preserve the consumer's gate, customized template and authored documents
  byte for byte. Verify that both customizations still affect behavior.
- Record the new baseline and demonstrate the newly available landing command.
- Check this repository's installed snapshot against its recorded revision
  and account for any differences.

## Verification

Install the distribution at `bdec203` in a temporary repository. Add a
required issue section and an independent gate condition. Upgrade to the
V1 candidate using the upstream diff. Compare file hashes, exercise both
failure paths and then land a passing candidate.

## Constraints

Do not build an installer or upgrade framework. Surface conflicting edits
for human review rather than silently choosing one side.

## References

- [Installation metadata](../../metadata.yaml)
- [Project-owned gate](../../scripts/gate.py)
- Project owner discussion on versioned snapshots and upgrade ownership.

## Resolution

Rehearsed the upgrade from `bdec203` to the distribution at `f8d5177`.
The upstream diff added `scripts/land.py` and `scripts/.gitignore` and changed
`scripts/checks.py`. None overlapped the consumer's edits. Applied just those
changes and updated the revision in `metadata.yaml`.

The gate, issue template, project brief, issue, batch and board were identical
before and after the upgrade. Removing the consumer's required Evidence section
failed validation. Restoring it and omitting 19 from the prime table failed the
gate. The corrected result landed, and the original installation commit was an
ancestor of the delivered revision.

Hillclimb's own [pinned revision](../../metadata.yaml), `37e42a5`, has the
same 15 distributed files as `f8d5177`. Fourteen installed files match exactly.
The only difference is the [project gate](../../scripts/gate.py), which adds
our development checks. No snapshot update was needed.
