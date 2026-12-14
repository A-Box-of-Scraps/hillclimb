# Help a project install and upgrade Hillclimb

- Status: open

## Problem

The repository contains a distribution and a pinned installation. Copying the wrong one imports our working documents.
Replacing a customized installation can discard a project's own checks.

## Goal

Enable a reader to install a snapshot, identify what they own and upgrade without losing local work.

## Acceptance criteria

- The installation guide uses a basic copy and a first validation. No installer or agent skill is required.
- The repository reference distinguishes `docs/`, `hillclimb/` and `.hillclimb/`. Explain how to identify the installed
  revision.
- The upgrade guide preserves local policy, templates and authored documents and surfaces overlapping edits for review.

## Verification

Use a disposable project. Install, customize a gate and a template, upgrade and check that both customizations still
affect behavior. Compare the authored files before and after.

## References

- [Earlier upgrade trial](0016-preserve-consumer-changes-across-an-upgrade.md)
- Project owner discussion on human documentation, installation and upgrades.
