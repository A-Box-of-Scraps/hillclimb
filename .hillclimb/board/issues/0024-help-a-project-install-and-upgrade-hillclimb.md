# Help a project install and upgrade Hillclimb

- Status: resolved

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

## Resolution

Followed the [installation](../../../docs/how-to/install-hillclimb.md) and
[upgrade](../../../docs/how-to/upgrade-hillclimb.md) commands in a disposable repository using a local source clone. The
comparison showed a deliberate edit to `scripts/checks.py` on both sides before patching. After setting that test edit
aside, the upgrade from `5aed993` to `d53df76` preserved seven files byte for byte: gate, batch template, renderer,
brief, issue, batch and board. The gate still rejected a truncated speech and the template still rejected the old
status. The final worktree was clean.
