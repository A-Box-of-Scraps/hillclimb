# Mark temporary migration instructions for removal after release

- Date: 2026-12-15
- Decided by: Titouan Réthoré

## Context

Hillclimb's docs and skills describe the current workflow. Upgrades sometimes need one-time instructions.

## Decision

Keep temporary migration instructions in the upgrade guide only. Put `<!-- remove-after: vX.Y.Z -->` above the section
heading. Once that version is published, remove the marker and section from `main`.

## Rationale

The release tag preserves the instructions for later upgrades without cluttering the current docs.

## Consequences

After publishing v0.2.0, remove “Migrate scripts with inline dependencies” from the
[upgrade guide](../../docs/how-to/upgrade-hillclimb.md).

## References

- [Issue 29: Standalone uv project](../board/issues/0029-migrate-the-hillclimb-distribution-to-a-standalone-uv-project.md)
